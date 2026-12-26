/* Delta Deck core: per-book study state, queue building, counts and backup merge.
   Pure functions (no DOM, no storage, injected clock) so they run in the app and in Node tests. */
(function (root, factory) {
  const api = factory(typeof module === "object" && module.exports ? require("./srs.js") : root.SRS);
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.DDCore = api;
})(typeof self !== "undefined" ? self : this, function (SRS) {
  "use strict";
  const BACKUP_FORMAT = "delta-deck-backup";
  const BACKUP_VERSION = 2;
  const TYPES = new Set(["new", "learn", "review", "relearn"]);

  // ---------- deck index ----------
  function indexDeck(data) {
    const all = [];
    const byId = {};
    data.chapters.forEach((ch) => ch.cards.forEach((c, i) => {
      c.ch = ch.no; c.ord = all.length; c.idx = i;
      all.push(c); byId[c.id] = c;
    }));
    // 1.4.0 list cards: an atomic card whose EN and TR answers are the same numbered list of 3+ items
    // gets one child per item ("<id>~k"): the question with that item blanked and the others shown.
    // Children live outside `all` (Read, search and totals are unchanged) and only in `pool`, which the
    // queue uses. The parent keeps its id and any schedule it already has (see inScopeFn).
    const kids = [];
    all.forEach((c) => { const ks = clozeKids(c); if (ks) { c.kids = ks.length; ks.forEach((k) => { kids.push(k); byId[k.id] = k; }); } });
    const pool = all.concat(kids).sort((a, b) => a.ord - b.ord);
    return { all, byId, kids, pool, chapters: data.chapters, types: Object.keys(data.types) };
  }
  function listItems(html) {
    const parts = String(html || "").split(/\((\d)\)\s*/);
    if (parts.length < 7 || parts[0].replace(/<[^>]+>/g, "").trim()) return null; // need text-free lead and 3+ items
    const items = []; for (let i = 1; i < parts.length; i += 2) { if (Number(parts[i]) !== items.length + 1) return null; items.push(parts[i + 1].trim()); }
    return items.length >= 3 && items.every((x) => x.replace(/<[^>]+>/g, "").trim().length > 2) ? items : null;
  }
  function clozeKids(c) {
    if (c.t !== "atom" || !c.a || !c.q) return null;
    const en = listItems(c.a.en), tr = listItems(c.a.tr);
    if (!en || !tr || en.length !== tr.length) return null;
    const n = en.length;
    const make = (lang, items, k) => `${c.q[lang]}<ol class="cloze-list" aria-label="${lang === "tr" ? "Liste" : "List"}">${items.map((x, j) => j === k ? `<li class="cloze-gap" value="${j + 1}"><span class="sr-only">${lang === "tr" ? "boşluk" : "blank"}</span>……</li>` : `<li value="${j + 1}">${x}</li>`).join("")}</ol>`;
    return en.map((_, k) => ({ id: c.id + "~" + (k + 1), t: c.t, ch: c.ch, idx: c.idx, src: c.src, ord: c.ord + (k + 1) / 100, parent: c.id, cloze: { k: k + 1, n },
      q: { en: make("en", en, k), tr: make("tr", tr, k) }, a: { en: `<p><b>(${k + 1})</b> ${en[k]}</p>`, tr: `<p><b>(${k + 1})</b> ${tr[k]}</p>` } }));
  }
  // Which of a parent and its list children are studied: a parent that already has a schedule keeps it
  // and its children stay out; an unstudied parent is replaced by its children. Setting split=false
  // turns the children off everywhere.
  function activeFn(S) {
    const on = !S.settings || S.settings.split !== false;
    return (c) => c.parent ? on && !S.cards[c.parent] : !(on && c.kids && !S.cards[c.id]);
  }

  // ---------- per-book state ----------
  function defaultBookState(deck) {
    return {
      v: 2,
      settings: { newPerDay: 20, maxReviews: 200, interleave: false, scope: deck.chapters.map((c) => c.no), types: deck.types.slice(), deepOpen: true },
      cards: {}, log: [], days: {}, learnPos: {}, readPos: {}, session: null,
    };
  }
  // Upgrades a 1.0.0 per-book object (or a fresh one) in place; keeps every stored value.
  function normalizeBookState(raw, deck) {
    const d = defaultBookState(deck);
    const s = raw && typeof raw === "object" ? raw : {};
    s.settings = Object.assign(d.settings, s.settings || {});
    const allCh = deck.chapters.map((c) => c.no);
    const knownCh = new Set(s.settings.knownCh || s.settings.scope);
    allCh.forEach((n) => { if (!knownCh.has(n) && !s.settings.scope.includes(n)) s.settings.scope.push(n); });
    s.settings.scope = s.settings.scope.filter((n) => allCh.includes(n));
    s.settings.knownCh = allCh;
    // 1.8.0: new cards follow the book's order by default (foundations first); interleaving stays one tick away
    if (!s.settings.ord18) { s.settings.interleave = false; s.settings.ord18 = true; }
    const knownT = new Set(s.settings.knownT || s.settings.types);
    deck.types.forEach((k) => { if (!knownT.has(k) && !s.settings.types.includes(k)) s.settings.types.push(k); });
    s.settings.knownT = deck.types.slice();
    ["cards", "days", "learnPos", "readPos"].forEach((k) => (s[k] = s[k] && typeof s[k] === "object" ? s[k] : {}));
    s.log = Array.isArray(s.log) ? s.log : [];
    s.log.forEach((e) => { if (!e.e) e.e = eventKey(e); });
    if (s.session === undefined) s.session = null;
    s.v = 2;
    return s;
  }
  const eventKey = (e) => `${e.t}|${e.id}|${e.g}`;
  function dayCounts(S, now) { const k = SRS.dayKey(now); return S.days[k] || { new: 0, rev: 0 }; }

  // ---------- scope & counts ----------
  function inScopeFn(S) {
    const act = activeFn(S);
    // 1.8.0: a concept session studies a fixed list of cards (list children follow their parent)
    if (Array.isArray(S.settings.only)) { const on = new Set(S.settings.only); return (c) => (on.has(c.id) || (!!c.parent && on.has(c.parent))) && act(c); }
    const sc = new Set(S.settings.scope), ty = new Set(S.settings.types);
    return (c) => sc.has(c.ch) && ty.has(c.t) && act(c);
  }
  // Same classifier for Today, chapter rows, statistics and the session.
  function cardStatus(S, c, now) {
    const s = S.cards[c.id];
    const cls = SRS.classify(s);
    const eod = SRS.endOfDay(now);
    return { cls, due: cls !== "new" && s.due <= eod, dueNow: cls !== "new" && s.due <= now, state: s };
  }
  function summary(deck, S, now, filter) {
    const f = filter || inScopeFn(S);
    let learnDue = 0, learnNow = 0, revDue = 0, newEligible = 0, total = 0, nextDue = Infinity;
    const eod = SRS.endOfDay(now);
    (deck.pool || deck.all).forEach((c) => {
      if (!f(c)) return;
      total++;
      const s = S.cards[c.id];
      const cls = SRS.classify(s);
      if (cls === "new") newEligible++;
      else if (cls === "learning") { if (s.due <= eod) { learnDue++; if (s.due <= now) learnNow++; } else nextDue = Math.min(nextDue, s.due); }
      else if (s.due <= eod) revDue++;
      else nextDue = Math.min(nextDue, s.due);
    });
    const td = dayCounts(S, now);
    const newLeft = Math.max(0, S.settings.newPerDay - td.new);
    const revLeft = Math.max(0, S.settings.maxReviews - td.rev);
    const queuedNew = Math.min(newEligible, newLeft);
    const queuedRev = Math.min(revDue, revLeft);
    return {
      total, learnDue, learnNow, revDue, newEligible, newLeft, revLeft, queuedNew, queuedRev,
      revOverLimit: revDue - queuedRev, newOverLimit: newEligible - queuedNew,
      queued: learnDue + queuedRev + queuedNew, studiedToday: td.new + td.rev, studiedNew: td.new, studiedRev: td.rev,
      nextDue: isFinite(nextDue) ? nextDue : null,
    };
  }
  function streak(S, now) {
    let n = 0; let d = SRS.startOfDay(now);
    for (let guard = 0; guard < 4000; guard++) {
      const x = S.days[SRS.dayKey(d)];
      if (x && x.new + x.rev > 0) { n++; d = SRS.startOfDay(d - 1); } else break;
    }
    return n;
  }

  // ---------- queue ----------
  function shuffleKey(seed, id) {
    let h = 2166136261 ^ (seed >>> 0);
    for (let i = 0; i < id.length; i++) { h ^= id.charCodeAt(i); h = Math.imul(h, 16777619); }
    return h >>> 0;
  }
  // Picks the next card. opts: {extraNew, seed}. Order: learning due now → reviews due today
  // (within the review limit) → new cards (within the new limit; interleaved or in book order).
  function nextCard(deck, S, now, opts) {
    const o = opts || {};
    const f = inScopeFn(S);
    const eod = SRS.endOfDay(now);
    const pool = (deck.pool || deck.all).filter(f);
    const st = (c) => S.cards[c.id];
    const learnNow = pool.filter((c) => { const s = st(c); return s && (s.type === "learn" || s.type === "relearn") && s.due <= now; })
      .sort((a, b) => st(a).due - st(b).due || a.ord - b.ord);
    if (learnNow.length) return { card: learnNow[0], kind: "learn" };
    const td = dayCounts(S, now);
    if (S.settings.maxReviews - td.rev > 0) {
      const rev = pool.filter((c) => { const s = st(c); return s && s.type === "review" && s.due <= eod; })
        .sort((a, b) => st(a).due - st(b).due || a.ord - b.ord);
      if (rev.length) return { card: rev[0], kind: "review" };
    }
    if (S.settings.newPerDay - td.new > 0 || o.extraNew) {
      const fresh = pool.filter((c) => { const s = st(c); return !s || s.type === "new"; });
      if (fresh.length) {
        const seed = o.seed || 1;
        if (S.settings.interleave) fresh.sort((a, b) => shuffleKey(seed, a.id) - shuffleKey(seed, b.id));
        else fresh.sort((a, b) => a.ord - b.ord);
        return { card: fresh[0], kind: "new" };
      }
    }
    const later = pool.filter((c) => { const s = st(c); return s && (s.type === "learn" || s.type === "relearn") && s.due <= eod; })
      .sort((a, b) => st(a).due - st(b).due);
    if (later.length) return { card: null, waitUntil: st(later[0]).due, reason: "learning-later" };
    const sm = summary(deck, S, now, f);
    if (!pool.length) return { card: null, reason: "empty-scope" };
    if (sm.revOverLimit > 0) return { card: null, reason: "review-limit" };
    if (sm.newEligible > 0 && sm.newLeft === 0) return { card: null, reason: "new-limit", nextDue: sm.nextDue };
    return { card: null, reason: sm.newEligible ? "done" : "all-seen", nextDue: sm.nextDue };
  }

  // ---------- grading (returns a new book state and an undo record) ----------
  function applyGrade(S, cardId, g, now) {
    const prev = S.cards[cardId] || null;
    const next = SRS.answer(prev || SRS.newState(), g, now, null, cardId);
    const key = SRS.dayKey(now);
    const day = Object.assign({ new: 0, rev: 0 }, S.days[key] || {});
    const wasNew = !prev || prev.type === "new";
    const wasRev = !!prev && prev.type === "review";
    if (wasNew) day.new += 1; else if (wasRev) day.rev += 1;
    const ev = { t: now, id: cardId, g, k: prev ? prev.type : "new", ivl: next.ivl };
    ev.e = eventKey(ev);
    const out = Object.assign({}, S, { cards: Object.assign({}, S.cards, { [cardId]: next }), days: Object.assign({}, S.days, { [key]: day }), log: S.log.concat([ev]) });
    if (out.log.length > 50000) out.log = out.log.slice(out.log.length - 50000);
    const undo = { id: cardId, prev: prev ? Object.assign({}, prev) : null, day: key, dayPrev: S.days[key] ? Object.assign({}, S.days[key]) : null, e: ev.e, session: S.session ? JSON.parse(JSON.stringify(S.session)) : null };
    return { state: out, undo, next };
  }
  function applyUndo(S, u) {
    const cards = Object.assign({}, S.cards);
    if (u.prev) cards[u.id] = u.prev; else delete cards[u.id];
    const days = Object.assign({}, S.days);
    if (u.dayPrev) days[u.day] = u.dayPrev; else delete days[u.day];
    const log = S.log.filter((x) => x.e !== u.e);
    return Object.assign({}, S, { cards, days, log, session: u.session ? Object.assign({}, u.session, { cur: u.id, shown: false }) : { cur: u.id, shown: false } });
  }

  // ---------- backup ----------
  function validState(s) {
    return s && typeof s === "object" && TYPES.has(s.type) && typeof s.due === "number" && isFinite(s.due)
      && typeof s.ivl === "number" && typeof s.ease === "number" && s.ease > 0;
  }
  // notebook import: keeps every saved entry and adds the backup's new ones (same entry = same key)
  function mergeNotebook(cur, inc) {
    const items = (cur && Array.isArray(cur.items) ? cur.items : []).slice(); const keys = new Set(items.map((x) => x.key));
    ((inc && inc.items) || []).forEach((x) => { if (x && x.key && x.html !== undefined && !keys.has(x.key)) { items.push(x); keys.add(x.key); } });
    items.sort((a, b) => (b.at || 0) - (a.at || 0));
    return { items };
  }
  function makeBackup(books, global, extra, appVersion, now) {
    const out = { format: BACKUP_FORMAT, version: BACKUP_VERSION, app: appVersion, exported: new Date(now).toISOString(), global: { lang: global.lang, theme: global.theme, book: global.book }, books: {} };
    Object.keys(books).forEach((code) => {
      const S = books[code]; if (!S) return;
      out.books[code] = { cards: S.cards, log: S.log, days: S.days, settings: S.settings, learnPos: S.learnPos, readPos: S.readPos || {}, orphans: S.orphans || undefined };
    });
    if (extra && extra.ai) out.ai = { cfg: extra.ai.cfg, threads: extra.ai.threads }; // never the API key
    if (extra && extra.nb && Array.isArray(extra.nb.items) && extra.nb.items.length) out.nb = { items: extra.nb.items }; // 1.8.0 notebook
    if (extra && extra.fx && (Object.keys(extra.fx.fav || {}).length || Object.keys(extra.fx.notes || {}).length)) out.fx = { fav: extra.fx.fav || {}, notes: extra.fx.notes || {} }; // Dirty Formulas: favourites and personal notes
    return out;
  }
  // known: {code: Set(cardIds)}. Returns {books:{code:{...}}, legacy, note} or throws Error.
  function parseBackup(obj, known, currentBook) {
    if (!obj || typeof obj !== "object") throw new Error("not a JSON object");
    if (obj.format === BACKUP_FORMAT) {
      if (typeof obj.version !== "number" || obj.version > BACKUP_VERSION) throw new Error("unsupported backup version " + obj.version);
      if (!obj.books || typeof obj.books !== "object") throw new Error("no books in backup");
      return { books: obj.books, global: obj.global || {}, ai: obj.ai || null, fx: obj.fx && typeof obj.fx === "object" ? obj.fx : null, nb: obj.nb && Array.isArray(obj.nb.items) ? obj.nb : null, legacy: false };
    }
    // 1.0.0 export = one book's raw state {settings, cards, log, days, learnPos}
    if (obj.cards && obj.settings && typeof obj.cards === "object") {
      const ids = Object.keys(obj.cards);
      let best = currentBook, bestN = -1;
      Object.keys(known).forEach((code) => { const n = ids.filter((i) => known[code].has(i)).length; if (n > bestN) { best = code; bestN = n; } });
      if (!ids.length) best = currentBook;
      return { books: { [best]: obj }, global: {}, ai: null, fx: null, legacy: true };
    }
    throw new Error("unrecognized file (not a Delta Deck backup)");
  }
  // Merges incoming into current without touching other books. Newer review wins per card.
  function planImport(current, parsed, known, decks) {
    const report = {}; const result = {};
    Object.keys(parsed.books).forEach((code) => {
      const inc = parsed.books[code] || {};
      const r = { added: 0, updated: 0, unchanged: 0, keptLocal: 0, unavailable: 0, invalid: 0, eventsAdded: 0, eventsDuplicate: 0, unknownBook: false };
      report[code] = r;
      if (!known[code]) { r.unknownBook = true; r.unavailable = Object.keys(inc.cards || {}).length; return; }
      const base = normalizeBookState(JSON.parse(JSON.stringify(current[code] || {})), decks[code]);
      const orphans = Object.assign({}, base.orphans || {});
      Object.entries(inc.cards || {}).forEach(([id, s]) => {
        if (!validState(s)) { r.invalid++; return; }
        if (!known[code].has(id)) { r.unavailable++; orphans[id] = s; return; }
        const cur = base.cards[id];
        if (!cur || cur.type === "new") { if (s.type === "new") { r.unchanged++; return; } base.cards[id] = s; r.added++; return; }
        if (JSON.stringify(cur) === JSON.stringify(s)) { r.unchanged++; return; }
        if ((s.last || 0) > (cur.last || 0)) { base.cards[id] = s; r.updated++; } else r.keptLocal++;
      });
      if (Object.keys(orphans).length) base.orphans = orphans;
      const seen = new Set(base.log.map((e) => e.e || eventKey(e)));
      (Array.isArray(inc.log) ? inc.log : []).forEach((e) => {
        if (!e || typeof e.t !== "number" || typeof e.id !== "string" || ![1, 2, 3, 4].includes(e.g)) { r.invalid++; return; }
        const k = e.e || eventKey(e);
        if (seen.has(k)) { r.eventsDuplicate++; return; }
        seen.add(k); base.log.push(Object.assign({}, e, { e: k })); r.eventsAdded++;
      });
      base.log.sort((a, b) => a.t - b.t);
      // per-day counters: recomputed for days that received new events, never lowered
      const byDay = {};
      base.log.forEach((e) => { const k = SRS.dayKey(e.t); const d = byDay[k] || (byDay[k] = { new: 0, rev: 0 }); if (e.k === "new") d.new++; else if (e.k === "review") d.rev++; });
      Object.entries(inc.days || {}).forEach(([k, d]) => { if (!d || typeof d.new !== "number") return; const b = base.days[k] || { new: 0, rev: 0 }; base.days[k] = { new: Math.max(b.new, d.new, (byDay[k] || {}).new || 0), rev: Math.max(b.rev, d.rev, (byDay[k] || {}).rev || 0) }; });
      if (!current[code] && inc.settings) base.settings = normalizeBookState({ settings: inc.settings }, decks[code]).settings;
      result[code] = base;
    });
    return { report, result };
  }

  // Dirty Formulas user data: favourites are a union; for a note on the same formula the more recent edit wins
  function mergeFxUser(cur, inc, validId) {
    const ok = (id) => !validId || validId(id);
    const out = { fav: Object.assign({}, (cur && cur.fav) || {}), notes: Object.assign({}, (cur && cur.notes) || {}) };
    Object.entries((inc && inc.fav) || {}).forEach(([id, ts]) => { if (ok(id) && !out.fav[id]) out.fav[id] = Number(ts) || 1; });
    Object.entries((inc && inc.notes) || {}).forEach(([id, n]) => { if (!ok(id) || !n || typeof n.md !== "string") return; const c = out.notes[id]; if (!c || (Number(n.at) || 0) > (Number(c.at) || 0)) out.notes[id] = { md: n.md, at: Number(n.at) || 0 }; });
    return out;
  }
  return { activeFn, clozeKids, mergeFxUser, mergeNotebook, indexDeck, defaultBookState, normalizeBookState, summary, streak, nextCard, applyGrade, applyUndo, cardStatus, inScopeFn, makeBackup, parseBackup, planImport, validState, eventKey, BACKUP_FORMAT, BACKUP_VERSION };
});
