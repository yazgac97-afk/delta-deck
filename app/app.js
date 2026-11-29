(function () {
  "use strict";
  // ---------- books ----------
  // Every book registers itself in window.DD_BOOKS (data/books.js + data/<code>.js).
  // One book is active at a time; each keeps its own progress under its own storage key.
  const BOOKS = (window.DD_BOOKS || []).filter((b) => b && b.data && b.data.chapters && b.data.chapters.length);
  const GLOBAL_KEY = "dd_global";
  let G = {};
  try { G = JSON.parse(localStorage.getItem(GLOBAL_KEY) || "{}") || {}; } catch (e) { G = {}; }
  const saveG = () => { try { localStorage.setItem(GLOBAL_KEY, JSON.stringify(G)); } catch (e) {} };
  const BOOK = BOOKS.find((b) => b.code === G.book) || BOOKS[0];
  const DATA = BOOK.data;
  const SRS = window.SRS;
  const STORE_KEY = BOOK.store;

  // ---------- i18n ----------
  const T = {
    en: {
      subtitle: "Principles of Financial Engineering · 2nd ed.",
      nav_home: "Today", nav_study: "Study", nav_learn: "Read", nav_search: "Search", nav_stats: "Stats",
      nav_method: "Method", nav_settings: "Settings", theme: "Light / dark",
      today: "Today", due_learn: "Learning", due_review: "Reviews due", new_avail: "New today",
      study_now: "Study now", nothing_due: "Nothing due right now.", come_back: "Next card is due in",
      study_ahead: "Study new cards anyway", scope: "Chapters in the session", all: "All", none: "None",
      types: "Card types", chapter: "Chapter", show_answer: "Show answer", again: "Again", hard: "Hard",
      good: "Good", easy: "Easy", deep: "Deep dive", d_intu: "Intuition", d_simple: "Simplified", d_real: "Real world", d_use: "What it's for", d_sym: "Symbols", d_steps: "Step by step", d_hook: "Make it stick", note: "Note", source: "Source", undo: "Undo", tr_only: "English text pending — showing Turkish",
      session_done: "Session complete. Well done.", cards_left: "left", new_lbl: "new", learn_lbl: "learning", rev_lbl: "review",
      prev: "Previous", next: "Next", reveal: "Reveal answer", hide: "Hide answer", self_test: "Self-test mode",
      search_ph: "Search questions, answers and notes (both languages)…", results: "results", open: "Open",
      total: "Total", mature: "Mature (≥21d)", young: "Young", retention: "Retention (30d, reviews)",
      forecast: "Due in the next 7 days", reviews_14: "Reviews, last 14 days", per_chapter: "By chapter",
      new_per_day: "New cards per day", max_reviews: "Maximum reviews per day", interleave: "Interleave new cards across chapters (Nielsen: one big deck)",
      export: "Export progress", import: "Import progress", reset: "Reset all progress", reset_confirm: "Click again to confirm reset",
      saved: "Saved", imported: "Progress imported", reset_done: "Progress reset", cards: "cards",
      keys: "Keys: Space = show answer · 1–4 = grade · Ctrl+Z = undo",
      card_of: "Card", of: "of", pages: "pp.", streak: "Day streak", studied_today: "Studied today",
      waiting: "Learning cards will come back shortly.",
    },
    tr: {
      subtitle: "Principles of Financial Engineering · 2. baskı",
      nav_home: "Bugün", nav_study: "Çalış", nav_learn: "Oku", nav_search: "Ara", nav_stats: "İstatistik",
      nav_method: "Yöntem", nav_settings: "Ayarlar", theme: "Açık / koyu",
      today: "Bugün", due_learn: "Öğreniliyor", due_review: "Tekrar zamanı gelen", new_avail: "Bugünkü yeni",
      study_now: "Çalışmaya başla", nothing_due: "Şu an zamanı gelen kart yok.", come_back: "Sıradaki kart",
      study_ahead: "Yine de yeni kart çalış", scope: "Oturumdaki bölümler", all: "Hepsi", none: "Hiçbiri",
      types: "Kart türleri", chapter: "Bölüm", show_answer: "Cevabı göster", again: "Tekrar", hard: "Zor",
      good: "İyi", easy: "Kolay", deep: "Derinlemesine", d_intu: "Sezgi", d_simple: "Basit versiyon", d_real: "Gerçek dünya", d_use: "Ne işe yarar", d_sym: "Semboller", d_steps: "Adım adım", d_hook: "Akılda kalsın", note: "Not", source: "Kaynak", undo: "Geri al", tr_only: "",
      session_done: "Oturum bitti. Eline sağlık.", cards_left: "kaldı", new_lbl: "yeni", learn_lbl: "öğreniliyor", rev_lbl: "tekrar",
      prev: "Önceki", next: "Sonraki", reveal: "Cevabı aç", hide: "Cevabı gizle", self_test: "Kendini test et modu",
      search_ph: "Soru, cevap ve notlarda ara (iki dilde)…", results: "sonuç", open: "Aç",
      total: "Toplam", mature: "Oturmuş (≥21g)", young: "Yeni öğrenilen", retention: "Hatırlama oranı (30g, tekrarlar)",
      forecast: "Önümüzdeki 7 gün", reviews_14: "Son 14 gün tekrar sayısı", per_chapter: "Bölüm bazında",
      new_per_day: "Günlük yeni kart", max_reviews: "Günlük en fazla tekrar", interleave: "Yeni kartları bölümler arasında karıştır (Nielsen: tek büyük deste)",
      export: "İlerlemeyi dışa aktar", import: "İlerlemeyi içe aktar", reset: "Tüm ilerlemeyi sıfırla", reset_confirm: "Onaylamak için tekrar tıkla",
      saved: "Kaydedildi", imported: "İlerleme içe aktarıldı", reset_done: "İlerleme sıfırlandı", cards: "kart",
      keys: "Tuşlar: Boşluk = cevap · 1–4 = değerlendir · Ctrl+Z = geri al",
      card_of: "Kart", of: "/", pages: "s.", streak: "Gün serisi", studied_today: "Bugün çalışılan",
      waiting: "Öğrenme kartları birazdan geri gelecek.",
    },
  };

  // ---------- state ----------
  const ALL = [];
  const BY_ID = {};
  DATA.chapters.forEach((ch) => ch.cards.forEach((c, i) => {
    c.ch = ch.no; c.ord = ALL.length; c.idx = i;
    ALL.push(c); BY_ID[c.id] = c;
  }));
  const TYPE_KEYS = Object.keys(DATA.types);
  T.en.subtitle = BOOK.sub.en; T.tr.subtitle = BOOK.sub.tr;

  function defaultStore() {
    return {
      settings: { lang: "en", theme: "dark", newPerDay: 20, maxReviews: 200, interleave: true,
        scope: DATA.chapters.map((c) => c.no), types: TYPE_KEYS.slice() },
      cards: {}, log: [], days: {}, learnPos: {},
    };
  }
  let S = withGlobal(load());

  function load() {
    try {
      const raw = localStorage.getItem(STORE_KEY);
      if (!raw) return defaultStore();
      const s = JSON.parse(raw);
      const d = defaultStore();
      s.settings = Object.assign(d.settings, s.settings || {});
      // chapters/types added in a later version join the study scope automatically
      const allCh = DATA.chapters.map((c) => c.no);
      const knownCh = new Set(s.settings.knownCh || s.settings.scope);
      allCh.forEach((n) => { if (!knownCh.has(n) && !s.settings.scope.includes(n)) s.settings.scope.push(n); });
      s.settings.scope = s.settings.scope.filter((n) => allCh.includes(n));
      s.settings.knownCh = allCh;
      const knownT = new Set(s.settings.knownT || s.settings.types);
      TYPE_KEYS.forEach((k) => { if (!knownT.has(k) && !s.settings.types.includes(k)) s.settings.types.push(k); });
      s.settings.knownT = TYPE_KEYS.slice();
      ["cards", "days", "learnPos"].forEach((k) => (s[k] = s[k] || {}));
      s.log = s.log || [];
      if (G.lang) s.settings.lang = G.lang;
      if (G.theme) s.settings.theme = G.theme;
      return s;
    } catch (e) { return defaultStore(); }
  }
  function withGlobal(s) { if (G.lang) s.settings.lang = G.lang; if (G.theme) s.settings.theme = G.theme; return s; }
  function save() {
    try { localStorage.setItem(STORE_KEY, JSON.stringify(S)); } catch (e) { toast("Storage error: " + e.message); }
  }

  const L = () => S.settings.lang;
  const t = (k) => (T[L()][k] !== undefined ? T[L()][k] : T.en[k] || k);
  const loc = (obj) => {
    if (!obj) return "";
    const v = obj[L()];
    return v === null || v === undefined ? obj.tr || obj.en || "" : v;
  };
  const isFallback = (c) => L() === "en" && (c.q.en === null || c.q.en === undefined);
  const dayKey = (ts) => { const d = new Date(SRS.startOfDay(ts)); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); };
  const today = () => { const k = dayKey(Date.now()); if (!S.days[k]) S.days[k] = { new: 0, rev: 0 }; return S.days[k]; };
  const st = (id) => S.cards[id] || null;
  const chTitle = (no) => { const ch = DATA.chapters.find((c) => c.no === no); return ch ? loc(ch.title) : ""; };
  const chLabel = (no) => {
    const ch = DATA.chapters.find((c) => c.no === no);
    if (ch && ch.label) return loc(ch.label);
    return no === 99 ? (L() === "tr" ? "Kitap geneli" : "Whole book") : (L() === "tr" ? "Bölüm " : "Chapter ") + no;
  };

  // ---------- helpers ----------
  const $ = (sel, root) => (root || document).querySelector(sel);
  function el(tag, attrs, html) {
    const e = document.createElement(tag);
    if (attrs) Object.entries(attrs).forEach(([k, v]) => {
      if (k === "class") e.className = v; else if (k.startsWith("on")) e.addEventListener(k.slice(2), v); else e.setAttribute(k, v);
    });
    if (html !== undefined) e.innerHTML = html;
    return e;
  }
  function math(node) {
    if (window.renderMathInElement) {
      window.renderMathInElement(node, {
        delimiters: [{ left: "\\[", right: "\\]", display: true }, { left: "\\(", right: "\\)", display: false }],
        throwOnError: false, strict: "ignore",
      });
    }
  }
  const AI = window.NeftciAI;
  let toastTimer;
  function toast(msg) {
    const tEl = $("#toast"); tEl.textContent = msg; tEl.classList.remove("hidden");
    clearTimeout(toastTimer); toastTimer = setTimeout(() => tEl.classList.add("hidden"), 2200);
  }
  function inScope(c) { return S.settings.scope.includes(c.ch) && S.settings.types.includes(c.t); }

  // ---------- queue ----------
  function counts(filterFn) {
    const now = Date.now();
    const eod = SRS.startOfDay(now) + SRS.DAY;
    let learn = 0, rev = 0, neu = 0;
    ALL.forEach((c) => {
      if (filterFn && !filterFn(c)) return;
      const s = st(c.id);
      if (!s || s.type === "new") neu++;
      else if (s.type === "learn" || s.type === "relearn") { if (s.due <= eod) learn++; }
      else if (s.due <= eod) rev++;
    });
    return { learn, rev, neu };
  }
  function newLeftToday() { return Math.max(0, S.settings.newPerDay - today().new); }
  function revLeftToday() { return Math.max(0, S.settings.maxReviews - today().rev); }

  let sessionSeed = Math.random();
  function shuffleKey(id) {
    let h = 2166136261 ^ Math.floor(sessionSeed * 1e9);
    for (let i = 0; i < id.length; i++) { h ^= id.charCodeAt(i); h = Math.imul(h, 16777619); }
    return h >>> 0;
  }

  function nextCard(extraNew) {
    const now = Date.now();
    const eod = SRS.startOfDay(now) + SRS.DAY;
    const pool = ALL.filter(inScope);
    const learnDue = pool.filter((c) => { const s = st(c.id); return s && (s.type === "learn" || s.type === "relearn") && s.due <= now; })
      .sort((a, b) => st(a.id).due - st(b.id).due);
    if (learnDue.length) return { card: learnDue[0], kind: "learn" };
    if (revLeftToday() > 0) {
      const revDue = pool.filter((c) => { const s = st(c.id); return s && s.type === "review" && s.due <= eod; })
        .sort((a, b) => st(a.id).due - st(b.id).due);
      if (revDue.length) return { card: revDue[0], kind: "review" };
    }
    if (newLeftToday() > 0 || extraNew) {
      let fresh = pool.filter((c) => { const s = st(c.id); return !s || s.type === "new"; });
      if (fresh.length) {
        if (S.settings.interleave) fresh.sort((a, b) => shuffleKey(a.id) - shuffleKey(b.id));
        else fresh.sort((a, b) => a.ord - b.ord);
        return { card: fresh[0], kind: "new" };
      }
    }
    const later = pool.filter((c) => { const s = st(c.id); return s && (s.type === "learn" || s.type === "relearn") && s.due <= eod; })
      .sort((a, b) => st(a.id).due - st(b.id).due);
    if (later.length) return { card: null, waitUntil: st(later[0].id).due };
    return { card: null };
  }

  // ---------- views ----------
  let view = "home";
  let undoStack = [];
  let studyState = null;

  function setView(v) {
    view = v;
    document.querySelectorAll(".nav-btn").forEach((b) => b.classList.toggle("active", b.dataset.view === v));
    render();
  }

  function render() {
    document.querySelectorAll("[data-i18n]").forEach((n) => (n.textContent = t(n.dataset.i18n)));
    document.querySelectorAll(".lang-btn").forEach((b) => b.classList.toggle("active", b.dataset.lang === L()));
    document.documentElement.dataset.theme = S.settings.theme;
    document.documentElement.lang = L();
    const main = $("#main");
    main.innerHTML = "";
    ({ home: viewHome, study: viewStudy, learn: viewLearn, search: viewSearch, stats: viewStats, method: viewMethod, settings: viewSettings })[view](main);
  }

  function statPill(label, value, cls) {
    return `<div class="pill ${cls || ""}"><div class="pill-v">${value}</div><div class="pill-l">${label}</div></div>`;
  }

  function streak() {
    let n = 0; let d = Date.now();
    for (;;) { const k = dayKey(d); const x = S.days[k]; if (x && x.new + x.rev > 0) { n++; d -= SRS.DAY; } else break; }
    return n;
  }

  function viewHome(main) {
    const c = counts(inScope);
    const td = today();
    const box = el("section", { class: "panel" });
    box.innerHTML = `<h1>${t("today")}</h1>
      <div class="pills">${statPill(t("due_learn"), c.learn, "learn")}${statPill(t("due_review"), Math.min(c.rev, revLeftToday()), "rev")}
      ${statPill(t("new_avail"), Math.min(c.neu, newLeftToday()), "new")}${statPill(t("studied_today"), td.new + td.rev)}${statPill(t("streak"), streak())}</div>`;
    const go = el("button", { class: "primary big", onclick: () => setView("study") }, t("study_now"));
    box.appendChild(go);
    main.appendChild(box);

    const scope = el("section", { class: "panel" });
    scope.innerHTML = `<div class="row-between"><h2>${t("scope")}</h2><div><button class="ghost small" id="scAll">${t("all")}</button> <button class="ghost small" id="scNone">${t("none")}</button></div></div>`;
    const list = el("div", { class: "chapter-list" });
    DATA.chapters.forEach((ch) => {
      const cc = counts((x) => x.ch === ch.no && S.settings.types.includes(x.t));
      const total = ch.cards.length;
      const seen = ch.cards.filter((x) => st(x.id) && st(x.id).type !== "new").length;
      const row = el("label", { class: "chapter-row" });
      row.innerHTML = `<input type="checkbox" ${S.settings.scope.includes(ch.no) ? "checked" : ""}>
        <span class="ch-no">${ch.no === 99 ? "★" : (ch.short || ch.no)}</span>
        <span class="ch-title">${loc(ch.title)}<span class="ch-pages">${ch.pages ? t("pages") + " " + ch.pages : ""}</span></span>
        <span class="ch-counts"><b class="c-new">${cc.neu}</b> <b class="c-learn">${cc.learn}</b> <b class="c-rev">${cc.rev}</b></span>
        <span class="bar"><span style="width:${(100 * seen / total).toFixed(0)}%"></span></span>`;
      row.querySelector("input").addEventListener("change", (e) => {
        const set = new Set(S.settings.scope);
        e.target.checked ? set.add(ch.no) : set.delete(ch.no);
        S.settings.scope = DATA.chapters.map((x) => x.no).filter((n) => set.has(n));
        save(); render();
      });
      list.appendChild(row);
    });
    scope.appendChild(list);
    scope.appendChild(el("div", { class: "legend" }, `<b class="c-new">■</b> ${t("new_lbl")} &nbsp; <b class="c-learn">■</b> ${t("learn_lbl")} &nbsp; <b class="c-rev">■</b> ${t("rev_lbl")}`));
    main.appendChild(scope);
    $("#scAll").onclick = () => { S.settings.scope = DATA.chapters.map((x) => x.no); save(); render(); };
    $("#scNone").onclick = () => { S.settings.scope = []; save(); render(); };

    const types = el("section", { class: "panel" });
    types.innerHTML = `<h2>${t("types")}</h2>`;
    const chips = el("div", { class: "chips" });
    TYPE_KEYS.forEach((k) => {
      const on = S.settings.types.includes(k);
      const b = el("button", { class: "chip" + (on ? " on" : ""), style: `--c:${DATA.types[k].color}` }, DATA.types[k][L()]);
      b.onclick = () => {
        const set = new Set(S.settings.types); on ? set.delete(k) : set.add(k);
        S.settings.types = TYPE_KEYS.filter((x) => set.has(x)); save(); render();
      };
      chips.appendChild(b);
    });
    types.appendChild(chips);
    main.appendChild(types);
  }

  function cardHeader(c) {
    const ty = DATA.types[c.t];
    return `<div class="card-head"><span class="badge" style="background:${ty.color}">${ty[L()]}</span>
      <span class="ch-tag">${chLabel(c.ch)} · ${chTitle(c.ch)}</span>
      ${isFallback(c) ? `<span class="fallback">${t("tr_only")}</span>` : ""}</div>`;
  }
  const DEEP_KEYS = ["intu", "simple", "real", "use", "sym", "steps", "hook"];
  function deepBlock(c) {
    if (!c.d) return "";
    const d = c.d[L()] || c.d.tr || c.d.en; if (!d) return "";
    const parts = DEEP_KEYS.filter((k) => d[k] && d[k].length).map((k) => {
      let body;
      if (k === "sym") body = `<ul class="sym">${d.sym.map((x) => `<li><span class="sym-s">\\(${x[0]}\\)</span><span class="sym-m">${x[1]}</span></li>`).join("")}</ul>`;
      else if (k === "steps") body = `<ol>${d.steps.map((x) => `<li>${x}</li>`).join("")}</ol>`;
      else body = `<p>${d[k]}</p>`;
      return `<div class="deep-sec deep-${k}"><div class="deep-l">${t("d_" + k)}</div>${body}</div>`;
    });
    if (!parts.length) return "";
    const open = S.settings.deepOpen !== false;
    return `<details class="deep" ${open ? "open" : ""}><summary>${t("deep")}</summary>${parts.join("")}</details>`;
  }
  document.addEventListener("toggle", (e) => {
    if (e.target && e.target.classList && e.target.classList.contains("deep")) { S.settings.deepOpen = e.target.open; save(); }
  }, true);
  function answerBlock(c) {
    const ex = loc(c.ex);
    return `<div class="answer">${loc(c.a)}</div>
      ${c.img ? `<img class="diagram" src="assets/img/${c.img}" alt="diagram">` : ""}
      ${deepBlock(c)}
      ${ex ? `<div class="note"><span class="note-l">${t("note")}</span>${ex}</div>` : ""}
      <div class="src">${t("source")}: ${BOOK.cite}, ${loc(c.src)}</div>
      ${AI ? AI.block(c) : ""}`;
  }

  function viewStudy(main) {
    if (!studyState || !studyState.card) {
      const n = nextCard(studyState && studyState.extraNew);
      studyState = { card: n.card, kind: n.kind, shown: false, waitUntil: n.waitUntil, extraNew: studyState && studyState.extraNew };
    }
    const c = counts(inScope);
    const top = el("div", { class: "study-top" },
      `<span class="c-new">${Math.min(c.neu, newLeftToday())}</span> + <span class="c-learn">${c.learn}</span> + <span class="c-rev">${Math.min(c.rev, revLeftToday())}</span> <span class="muted">${t("cards_left")}</span>
       <span class="muted keys">${t("keys")}</span>`);
    main.appendChild(top);

    if (!studyState.card) {
      const p = el("section", { class: "panel center" });
      if (studyState.waitUntil) {
        p.innerHTML = `<h2>${t("waiting")}</h2><p class="muted">${t("come_back")} ${SRS.fmt(studyState.waitUntil - Date.now(), L())}</p>`;
        setTimeout(() => { if (view === "study" && studyState && !studyState.card) { studyState = null; render(); } }, Math.max(1000, studyState.waitUntil - Date.now() + 500));
      } else {
        p.innerHTML = `<h2>${t("session_done")}</h2><p class="muted">${t("nothing_due")}</p>`;
      }
      const ahead = el("button", { class: "ghost", onclick: () => { studyState = { extraNew: true }; render(); } }, t("study_ahead"));
      p.appendChild(ahead);
      if (undoStack.length) p.appendChild(el("button", { class: "ghost", onclick: undo }, t("undo")));
      main.appendChild(p);
      return;
    }

    const card = studyState.card;
    const box = el("section", { class: "panel card" });
    box.innerHTML = cardHeader(card) + `<div class="question">${loc(card.q)}</div>`;
    const ansWrap = el("div", { class: "ans-wrap" });
    box.appendChild(ansWrap);
    main.appendChild(box);
    const bar = el("div", { class: "grade-bar" });
    main.appendChild(bar);

    function showAnswer() {
      studyState.shown = true;
      ansWrap.innerHTML = `<hr>` + answerBlock(card);
      math(ansWrap);
      if (AI) AI.mount(ansWrap);
      bar.innerHTML = "";
      const pv = SRS.preview(st(card.id) || SRS.newState(), Date.now());
      [[1, "again"], [2, "hard"], [3, "good"], [4, "easy"]].forEach(([g, k]) => {
        const b = el("button", { class: "grade g" + g, onclick: () => grade(g) }, `<span class="gi">${SRS.fmt(pv[g], L())}</span><span>${t(k)}</span><span class="gk">${g}</span>`);
        bar.appendChild(b);
      });
    }
    if (studyState.shown) showAnswer();
    else bar.appendChild(el("button", { class: "primary big", onclick: showAnswer }, t("show_answer") + ` <span class="gk">Space</span>`));
    if (undoStack.length) main.appendChild(el("button", { class: "ghost small undo", onclick: undo }, t("undo") + " (Ctrl+Z)"));
    math(box);
    studyState.showAnswer = showAnswer;
  }

  function grade(g) {
    const card = studyState.card;
    const now = Date.now();
    const prev = st(card.id);
    const next = SRS.answer(prev || SRS.newState(), g, now);
    const td = today();
    const wasNew = !prev || prev.type === "new";
    undoStack.push({ id: card.id, prev: prev ? Object.assign({}, prev) : null, wasNew, wasRev: prev && prev.type === "review", day: dayKey(now) });
    if (undoStack.length > 50) undoStack.shift();
    S.cards[card.id] = next;
    if (wasNew) td.new += 1; else if (prev.type === "review") td.rev += 1;
    S.log.push({ t: now, id: card.id, g, k: prev ? prev.type : "new", ivl: next.ivl });
    if (S.log.length > 20000) S.log.splice(0, S.log.length - 20000);
    save();
    studyState = { extraNew: studyState.extraNew };
    render();
  }

  function undo() {
    const u = undoStack.pop();
    if (!u) return;
    if (u.prev) S.cards[u.id] = u.prev; else delete S.cards[u.id];
    const d = S.days[u.day];
    if (d) { if (u.wasNew) d.new = Math.max(0, d.new - 1); else if (u.wasRev) d.rev = Math.max(0, d.rev - 1); }
    for (let i = S.log.length - 1; i >= 0; i--) if (S.log[i].id === u.id) { S.log.splice(i, 1); break; }
    save();
    studyState = { card: BY_ID[u.id], kind: "undo", shown: false };
    setView("study");
  }

  function viewLearn(main) {
    const sel = el("div", { class: "learn-top" });
    const select = el("select", {});
    DATA.chapters.forEach((ch) => {
      const o = el("option", { value: ch.no }, `${chLabel(ch.no)} · ${loc(ch.title)}`);
      select.appendChild(o);
    });
    const cur = S.learnPos.ch !== undefined ? S.learnPos.ch : DATA.chapters[0].no;
    select.value = cur;
    const testLbl = el("label", { class: "toggle" }, `<input type="checkbox" ${S.learnPos.test ? "checked" : ""}> ${t("self_test")}`);
    sel.appendChild(select); sel.appendChild(testLbl);
    main.appendChild(sel);
    const ch = DATA.chapters.find((x) => x.no === Number(cur)) || DATA.chapters[0];
    let i = Math.max(0, Math.min(S.learnPos.i || 0, ch.cards.length - 1));
    S.learnPos.i = i;
    const card = ch.cards[i];
    const box = el("section", { class: "panel card" });
    const hidden = S.learnPos.test && !S.learnPos.revealed;
    box.innerHTML = cardHeader(card) + `<div class="question">${loc(card.q)}</div>` + (hidden ? "" : "<hr>" + answerBlock(card));
    main.appendChild(box);
    const nav = el("div", { class: "learn-nav" });
    nav.appendChild(el("button", { class: "ghost", onclick: () => { S.learnPos.i = Math.max(0, i - 1); S.learnPos.revealed = false; save(); render(); } }, "← " + t("prev")));
    nav.appendChild(el("span", { class: "muted" }, `${t("card_of")} ${i + 1} ${t("of")} ${ch.cards.length}`));
    if (S.learnPos.test) nav.appendChild(el("button", { class: "ghost", onclick: () => { S.learnPos.revealed = !S.learnPos.revealed; save(); render(); } }, hidden ? t("reveal") : t("hide")));
    nav.appendChild(el("button", { class: "primary", onclick: () => { S.learnPos.i = Math.min(ch.cards.length - 1, i + 1); S.learnPos.revealed = false; save(); render(); } }, t("next") + " →"));
    main.appendChild(nav);
    select.onchange = () => { S.learnPos = { ch: Number(select.value), i: 0, test: S.learnPos.test }; save(); render(); };
    testLbl.querySelector("input").onchange = (e) => { S.learnPos.test = e.target.checked; S.learnPos.revealed = false; save(); render(); };
    math(box);
    if (AI) AI.mount(box);
  }

  let lastQuery = "";
  function strip(h) { return (h || "").replace(/<[^>]+>/g, " ").replace(/\\[a-zA-Z]+/g, " "); }
  function viewSearch(main) {
    const inp = el("input", { class: "search", type: "search", placeholder: t("search_ph") });
    inp.value = lastQuery;
    main.appendChild(inp);
    const res = el("div", { class: "results" });
    main.appendChild(res);
    function run() {
      lastQuery = inp.value;
      const q = inp.value.trim().toLocaleLowerCase(L() === "tr" ? "tr" : "en");
      res.innerHTML = "";
      if (q.length < 2) return;
      const hits = ALL.filter((c) => [c.q.tr, c.q.en, c.a.tr, c.a.en, c.ex.tr, c.ex.en, c.src.tr, c.src.en, c.d ? JSON.stringify(c.d) : ""].some((x) => x && strip(x).toLocaleLowerCase().includes(q)));
      res.appendChild(el("div", { class: "muted" }, `${hits.length} ${t("results")}`));
      hits.slice(0, 150).forEach((c) => {
        const r = el("div", { class: "result" }, `<div class="r-head"><span class="badge" style="background:${DATA.types[c.t].color}">${DATA.types[c.t][L()]}</span> <span class="ch-tag">${chLabel(c.ch)} · ${loc(c.src)}</span></div><div class="r-q">${loc(c.q)}</div>`);
        r.onclick = () => { S.learnPos = { ch: c.ch, i: c.idx, test: false }; save(); setView("learn"); };
        res.appendChild(r);
      });
      math(res);
    }
    let timer;
    inp.addEventListener("input", () => { clearTimeout(timer); timer = setTimeout(run, 200); });
    run();
    inp.focus();
  }

  function viewStats(main) {
    const now = Date.now();
    const sod = SRS.startOfDay(now);
    let mature = 0, young = 0, learning = 0, neu = 0;
    ALL.forEach((c) => { const s = st(c.id); if (!s || s.type === "new") neu++; else if (s.type === "review") (s.ivl >= 21 ? mature++ : young++); else learning++; });
    const recent = S.log.filter((x) => x.t > now - 30 * SRS.DAY && x.k === "review");
    const ret = recent.length ? Math.round(100 * recent.filter((x) => x.g > 1).length / recent.length) + "%" : "—";
    const box = el("section", { class: "panel" });
    box.innerHTML = `<h1>${t("nav_stats")}</h1><div class="pills">${statPill(t("total"), ALL.length)}${statPill(t("new_lbl"), neu, "new")}${statPill(t("learn_lbl"), learning, "learn")}${statPill(t("young"), young, "rev")}${statPill(t("mature"), mature)}${statPill(t("retention"), ret)}</div>`;
    main.appendChild(box);

    const fc = [];
    for (let d = 0; d < 7; d++) {
      const lo = sod + d * SRS.DAY, hi = lo + SRS.DAY;
      fc.push(ALL.filter((c) => { const s = st(c.id); return s && s.type !== "new" && (d === 0 ? s.due < hi : s.due >= lo && s.due < hi); }).length);
    }
    const hist = [];
    for (let d = 13; d >= 0; d--) { const k = dayKey(now - d * SRS.DAY); const x = S.days[k]; hist.push(x ? x.new + x.rev : 0); }
    const bars = (arr, labels) => { const mx = Math.max(1, ...arr); return `<div class="bars">${arr.map((v, i) => `<div class="bcol"><div class="bval">${v}</div><div class="b" style="height:${(100 * v / mx).toFixed(0)}%"></div><div class="blab">${labels[i]}</div></div>`).join("")}</div>`; };
    const g = el("section", { class: "panel two" });
    g.innerHTML = `<div><h2>${t("forecast")}</h2>${bars(fc, ["0", "+1", "+2", "+3", "+4", "+5", "+6"])}</div><div><h2>${t("reviews_14")}</h2>${bars(hist, hist.map((_, i) => (i === 13 ? "0" : "−" + (13 - i))))}</div>`;
    main.appendChild(g);

    const tb = el("section", { class: "panel" });
    let rows = "";
    DATA.chapters.forEach((ch) => {
      let n = 0, l = 0, y = 0, m = 0;
      ch.cards.forEach((c) => { const s = st(c.id); if (!s || s.type === "new") n++; else if (s.type === "review") (s.ivl >= 21 ? m++ : y++); else l++; });
      rows += `<tr><td>${chLabel(ch.no)}</td><td>${loc(ch.title)}</td><td>${ch.cards.length}</td><td class="c-new">${n}</td><td class="c-learn">${l}</td><td class="c-rev">${y}</td><td>${m}</td></tr>`;
    });
    tb.innerHTML = `<h2>${t("per_chapter")}</h2><table class="tbl"><thead><tr><th></th><th></th><th>${t("total")}</th><th>${t("new_lbl")}</th><th>${t("learn_lbl")}</th><th>${t("young")}</th><th>${t("mature")}</th></tr></thead><tbody>${rows}</tbody></table>`;
    main.appendChild(tb);
  }

  const METHOD = {
    en: `<h1>Purpose and method</h1>
      <p><b>Goal:</b> learn Neftci's <i>Principles of Financial Engineering</i> (2nd ed.) completely, from the book's own text, so that you can <b>remember</b> the instruments, formulas and logic and <b>use</b> them: decompose any product, price it, hedge it and apply it to Turkish markets. 22 chapters + a whole-book set, every card in English and Turkish, every formula in LaTeX, every card tied to a book page.</p>
      <h2>1. Spaced repetition (Nielsen)</h2>
      <p>Each card has its own due date. A card you recall gets a longer interval (1 day → 4 days → weeks → months); a card you forget comes back in 10 minutes and its interval shrinks. So you spend time only on what you are about to forget. Learning steps: 1 min, 10 min; then 1 day (Good) or 4 days (Easy). The day rolls over at 04:00.</p>
      <h2>2. Atomic cards + forcing questions (Nielsen, <i>Using spaced repetition systems to see through a piece of mathematics</i>)</h2>
      <p>Each chapter is broken into <b>atomic</b> cards (one fact, one step of an argument), then pulled back together with <b>forcing questions</b> that compress a chapter into one equation and one sentence, and <b>variations</b> that make you re-derive a result with a changed input. Recalling is not enough: you should be able to rebuild.</p>
      <h2>3. The four-step routine for every instrument</h2>
      <ol><li><b>Blind diagram</b>: draw the cash-flow diagram on paper before revealing (up arrow = cash in, down = cash out, dashed = unknown at \\(t_0\\)).</li>
      <li><b>Contractual equation</b>: write the instrument as a sum of building blocks (zero coupon, Libor 'zero', FRN, swap, FRA, option, CDS).</li>
      <li><b>Who uses it and why</b>: funding, hedging, tax, regulation, a market view.</li>
      <li><b>Turkey application</b>: a weekly open-ended exercise on BİST/VİOP/TL markets; take contract specs and data from current official sources and note them.</li></ol>
      <h2>4. Interleaving and the whole book</h2>
      <p>Keep all chapters selected: new cards are mixed across the whole book (one big deck), which forces you to recognize <i>which</i> tool a question needs. The ★ <b>Whole book</b> set links chapters: master contractual equations, which measure for which product, every convexity adjustment, where volatility and correlation hide, and the five-step Neftci routine for any new product.</p>
      <h2>Daily routine (15–25 minutes)</h2>
      <ol><li>Read a section in the book, then go through it in <b>Read</b> (optionally in self-test mode).</li>
      <li>Open <b>Today</b> → <b>Study now</b>. Answer out loud or on paper <i>before</i> pressing Space. Grade honestly: <b>1 Again</b> = forgot, <b>2 Hard</b> = with real effort, <b>3 Good</b> = recalled, <b>4 Easy</b> = instant. Ctrl+Z undoes the last grade.</li>
      <li>Don't skip days; 20 new cards a day is a sustainable default (change it in Settings). Do the Turkey application cards once a week, in writing.</li></ol>
      <h2>Card types</h2>
      <ul><li><b>Atomic</b>: one fact or one step.</li><li><b>Blind diagram</b>: draw first, then compare.</li><li><b>Contractual equation</b>: the synthetic as an equation.</li><li><b>Derive the formula</b>: rebuild from first principles.</li><li><b>Who uses it / why</b>: the market context.</li><li><b>Turkey application</b>: apply to TL markets.</li><li><b>Forcing question</b>: a chapter in one equation and one sentence.</li><li><b>Variation</b>: change one input, re-derive.</li></ul>
      <h2>✦ Ask AI</h2><p>Under every answer there is an <b>✦ Ask AI</b> box. (1) Choose what the AI reads: this card, text you selected (select it on the card and press the <b>✦ Ask</b> bubble) or the whole chapter. (2) Press an AI button: Explain more, Intuition, Break down the formula, Worked example, Real world &amp; Turkey, What's it for?, Compare, Main points, TL;DR, Common mistakes, Quiz me, Make it stick. Pick Short / Medium / Long; turn on <b>Combine</b> to get several buttons in one answer. (3) Ask your own question; follow-ups remember the conversation on that card. Each answer has Shorter / Longer / Redo / Copy. Answers are kept on this computer. It runs on your own Claude API key (Settings → AI).</p>
      <h2>Notes on the book</h2><p>Where the book's numbers or equations are inconsistent, the card shows a <b>Note</b> with the check that was run (often a Python recomputation). Market facts on the cards are as of the book's period; verify current values before using them.</p>
      <h2>Your progress</h2><p>Progress is saved on this computer. Use Settings → Export to back it up or move it to another computer.</p>`,
    tr: `<h1>Amaç ve yöntem</h1>
      <p><b>Amaç:</b> Neftci'nin <i>Principles of Financial Engineering</i> (2. baskı) kitabını, kitabın kendi metninden, eksiksiz öğrenmek: enstrümanları, formülleri ve mantığı <b>hatırlamak</b> ve <b>kullanmak</b>, yani her ürünü ayrıştırabilmek, fiyatlayabilmek, hedge edebilmek ve Türkiye piyasalarına uygulayabilmek. 22 bölüm + kitap geneli seti; her kart İngilizce ve Türkçe, her formül LaTeX, her kart bir kitap sayfasına bağlı. Terimler İngilizce kalır.</p>
      <h2>1. Spaced repetition (Nielsen)</h2>
      <p>Her kartın kendi tekrar tarihi var. Hatırladığın kartın aralığı uzar (1 gün → 4 gün → haftalar → aylar); unuttuğun kart 10 dakika sonra geri gelir ve aralığı kısalır. Böylece sadece unutmak üzere olduğun şeye zaman harcarsın. Öğrenme adımları: 1 dk, 10 dk; sonra 1 gün (İyi) ya da 4 gün (Kolay). Gün 04:00'te döner.</p>
      <h2>2. Atomik kartlar + zorlayıcı sorular (Nielsen, <i>Using spaced repetition systems to see through a piece of mathematics</i>)</h2>
      <p>Her bölüm <b>atomik</b> kartlara (tek bilgi, argümanın tek adımı) bölünür; sonra bölümü tek denklem ve tek cümleye indiren <b>zorlayıcı sorular</b> ve girdisi değiştirilmiş sonucu yeniden türettiren <b>varyasyonlar</b>la tekrar birleştirilir. Hatırlamak yetmez: yeniden kurabilmelisin.</p>
      <h2>3. Her enstrüman için dört adımlı rutin</h2>
      <ol><li><b>Kör diyagram</b>: cevabı açmadan önce nakit akışı diyagramını kâğıda çiz (yukarı ok = giriş, aşağı = çıkış, kesikli = \\(t_0\\)'da bilinmeyen).</li>
      <li><b>Kontrat denklemi</b>: enstrümanı yapı taşlarının toplamı olarak yaz (sıfır kupon, Libor 'sıfırı', FRN, swap, FRA, opsiyon, CDS).</li>
      <li><b>Kim kullanır, neden</b>: fonlama, hedge, vergi, düzenleme, piyasa görüşü.</li>
      <li><b>Türkiye uygulaması</b>: BİST/VİOP/TL piyasalarında haftalık açık uçlu alıştırma; kontrat şartlarını ve veriyi güncel resmi kaynaktan al ve not et.</li></ol>
      <h2>4. Karıştırma (interleaving) ve kitap geneli</h2>
      <p>Tüm bölümleri seçili tut: yeni kartlar kitabın tamamından karışık gelir (tek büyük deste); bu, sorunun <i>hangi</i> aracı gerektirdiğini tanımaya zorlar. ★ <b>Kitap geneli</b> seti bölümleri birbirine bağlar: ana kontrat denklemleri, hangi ürün için hangi ölçü, tüm konveksite düzeltmeleri, volatilite ve korelasyonun saklandığı yerler ve her yeni ürün için beş adımlı Neftci rutini.</p>
      <h2>Günlük rutin (15–25 dakika)</h2>
      <ol><li>Kitapta bir bölüm oku, sonra <b>Oku</b> ekranında kart kart geç (istersen kendini test et modunda).</li>
      <li><b>Bugün</b> → <b>Çalışmaya başla</b>. Boşluk tuşuna basmadan <i>önce</i> sesli ya da kâğıda cevapla. Dürüst değerlendir: <b>1 Tekrar</b> = unuttum, <b>2 Zor</b> = zorlanarak, <b>3 İyi</b> = hatırladım, <b>4 Kolay</b> = anında. Ctrl+Z son notu geri alır.</li>
      <li>Gün atlama; günde 20 yeni kart sürdürülebilir bir başlangıç (Ayarlar'dan değişir). Türkiye uygulaması kartlarını haftada bir, yazılı yap.</li></ol>
      <h2>Kart türleri</h2>
      <ul><li><b>Atomik</b>: tek bilgi ya da tek adım.</li><li><b>Kör diyagram</b>: önce çiz, sonra karşılaştır.</li><li><b>Kontrat denklemi</b>: sentetik bir denklem olarak.</li><li><b>Formülü türet</b>: ilk prensiplerden yeniden kur.</li><li><b>Kim / neden kullanır</b>: piyasa bağlamı.</li><li><b>Türkiye uygulaması</b>: TL piyasalarına uygula.</li><li><b>Zorlayıcı soru</b>: bir bölüm tek denklem ve tek cümlede.</li><li><b>Varyasyon</b>: bir girdiyi değiştir, yeniden türet.</li></ul>
      <h2>✦ AI'a sor</h2><p>Her cevabın altında bir <b>✦ AI'a sor</b> kutusu var. (1) AI'ın neyi okuyacağını seç: bu kart, seçtiğin metin (kartta metni seçip çıkan <b>✦ Sor</b> balonuna bas) ya da tüm bölüm. (2) Bir AI tuşuna bas: Daha fazla açıkla, Sezgi, Formülü parçala, Sayısal örnek, Gerçek dünya &amp; Türkiye, Ne işe yarar?, Karşılaştır, Ana noktalar, Kısaca, Sık hatalar, Beni test et, Akılda kalsın. Kısa / Orta / Uzun seç; <b>Birleştir</b>'i açarsan birden çok tuşu tek cevapta alırsın. (3) Kendi sorunu sor; devam soruları o karttaki konuşmayı hatırlar. Her cevapta Kısalt / Uzat / Yeniden / Kopyala var. Cevaplar bu bilgisayarda saklanır. Kendi Claude API anahtarınla çalışır (Ayarlar → AI).</p>
      <h2>Kitapla ilgili notlar</h2><p>Kitaptaki sayılar ya da denklemler tutarsızsa kartta yapılan kontrolü (çoğu zaman Python ile yeniden hesap) gösteren bir <b>Not</b> var. Kartlardaki piyasa bilgileri kitabın dönemine ait; kullanmadan önce güncel değerleri doğrula.</p>
      <h2>İlerlemen</h2><p>İlerleme bu bilgisayarda saklanır. Yedeklemek ya da başka bilgisayara taşımak için Ayarlar → Dışa aktar.</p>`,
  };
  function viewMethod(main) {
    let html = METHOD[L()]
      .replace("Neftci's <i>Principles of Financial Engineering</i> (2nd ed.)", BOOK.mtitle.en)
      .replace("Neftci'nin <i>Principles of Financial Engineering</i> (2. baskı) kitabını", BOOK.mtitle.tr + " kitabını");
    if (BOOK.mnote) html = html.replace("<h2>Daily routine", `<p>${BOOK.mnote.en}</p><h2>Daily routine`).replace("<h2>Günlük rutin", `<p>${BOOK.mnote.tr}</p><h2>Günlük rutin`);
    const box = el("section", { class: "panel prose" }, html);
    main.appendChild(box); math(box);
  }

  function viewSettings(main) {
    const box = el("section", { class: "panel" });
    box.innerHTML = `<h1>${t("nav_settings")}</h1>
      <label class="field"><span>${t("new_per_day")}</span><input id="sNew" type="number" min="0" max="500" value="${S.settings.newPerDay}"></label>
      <label class="field"><span>${t("max_reviews")}</span><input id="sRev" type="number" min="0" max="5000" value="${S.settings.maxReviews}"></label>
      <label class="toggle"><input id="sInt" type="checkbox" ${S.settings.interleave ? "checked" : ""}> ${t("interleave")}</label>
      <div class="btn-row"><button class="ghost" id="sExp">${t("export")}</button>
      <label class="ghost btn-like">${t("import")}<input id="sImp" type="file" accept="application/json" hidden></label>
      <button class="danger" id="sReset">${t("reset")}</button></div>`;
    main.appendChild(box);
    if (AI) { const aiBox = el("section", { class: "panel" }, AI.settingsHTML()); main.appendChild(aiBox); AI.bindSettings(aiBox); }
    $("#sNew").onchange = (e) => { S.settings.newPerDay = Math.max(0, parseInt(e.target.value || "0", 10)); save(); toast(t("saved")); };
    $("#sRev").onchange = (e) => { S.settings.maxReviews = Math.max(0, parseInt(e.target.value || "0", 10)); save(); toast(t("saved")); };
    $("#sInt").onchange = (e) => { S.settings.interleave = e.target.checked; save(); toast(t("saved")); };
    $("#sExp").onclick = () => {
      const blob = new Blob([JSON.stringify(S, null, 1)], { type: "application/json" });
      const a = el("a", { href: URL.createObjectURL(blob), download: `neftci-progress-${dayKey(Date.now())}.json` });
      document.body.appendChild(a); a.click(); a.remove();
    };
    $("#sImp").onchange = (e) => {
      const f = e.target.files[0]; if (!f) return;
      const r = new FileReader();
      r.onload = () => { try { const s = JSON.parse(r.result); if (!s.cards || !s.settings) throw new Error("bad file"); S = s; save(); toast(t("imported")); render(); } catch (err) { toast("Import error: " + err.message); } };
      r.readAsText(f);
    };
    let armed = false;
    $("#sReset").onclick = (e) => {
      if (!armed) { armed = true; e.target.textContent = t("reset_confirm"); return; }
      const keep = S.settings; S = defaultStore(); S.settings = keep; save(); toast(t("reset_done")); render();
    };
  }

  // ---------- events ----------
  document.querySelectorAll(".nav-btn").forEach((b) => b.addEventListener("click", () => { if (b.dataset.view === "study") studyState = studyState && studyState.card ? studyState : null; setView(b.dataset.view); }));
  (function bookSelector() {
    const sel = $("#bookSel"); if (!sel) return;
    sel.innerHTML = BOOKS.map((b) => `<option value="${b.code}" ${b === BOOK ? "selected" : ""}>${b.short}</option>`).join("");
    sel.hidden = BOOKS.length < 2;
    sel.addEventListener("change", () => { G.book = sel.value; saveG(); location.reload(); });
  })();
  document.querySelectorAll(".lang-btn").forEach((b) => b.addEventListener("click", () => { S.settings.lang = b.dataset.lang; G.lang = S.settings.lang; saveG(); save(); render(); }));
  $("#themeBtn").addEventListener("click", () => { S.settings.theme = S.settings.theme === "dark" ? "light" : "dark"; G.theme = S.settings.theme; saveG(); save(); render(); });
  document.addEventListener("keydown", (e) => {
    if (e.target && (e.target.tagName === "INPUT" || e.target.tagName === "SELECT" || e.target.tagName === "TEXTAREA")) return;
    if (e.target && e.target.closest && e.target.closest(".ai") && (e.code === "Space" || e.key === "Enter")) return;
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "z") { e.preventDefault(); undo(); return; }
    if (view === "study" && studyState && studyState.card) {
      if (!studyState.shown && (e.code === "Space" || e.key === "Enter")) { e.preventDefault(); studyState.showAnswer(); return; }
      if (studyState.shown && ["1", "2", "3", "4"].includes(e.key)) { e.preventDefault(); grade(Number(e.key)); return; }
      if (studyState.shown && (e.code === "Space" || e.key === "Enter")) { e.preventDefault(); grade(3); return; }
    }
    if (view === "learn") {
      if (e.key === "ArrowRight") { S.learnPos.i = (S.learnPos.i || 0) + 1; S.learnPos.revealed = false; render(); }
      if (e.key === "ArrowLeft") { S.learnPos.i = Math.max(0, (S.learnPos.i || 0) - 1); S.learnPos.revealed = false; render(); }
      if (e.code === "Space" && S.learnPos.test) { e.preventDefault(); S.learnPos.revealed = !S.learnPos.revealed; render(); }
    }
  });

  const aiReady = AI ? AI.init({ L, t, loc, DATA, BOOK, BY_ID, chTitle, chLabel, math, toast, goSettings: () => setView("settings") }) : null;
  render();
  if (aiReady) aiReady.then(() => { if (view === "study" || view === "learn") render(); });
})();
