"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const SRS = require("../app/srs.js");
const C = require("../app/core.js");
const { MIN, DAY } = SRS;
const at = (y, m, d, h, mi) => new Date(y, m - 1, d, h, mi || 0).getTime();

function mkDeck(nCh, perCh, prefix) {
  const data = { types: { atom: {}, formul: {} }, chapters: [] };
  for (let c = 0; c < nCh; c++) {
    const cards = [];
    for (let i = 0; i < perCh; i++) cards.push({ id: `${prefix || "x"}-${c}-${i}`, t: i % 2 ? "formul" : "atom", q: { tr: "q", en: "q" }, a: { tr: "a", en: "a" } });
    data.chapters.push({ no: c, title: { tr: "B" + c, en: "C" + c }, cards });
  }
  return C.indexDeck(data);
}

test("summary separates due, eligible new, queued after limits and over-limit", () => {
  const deck = mkDeck(3, 10);
  const S = C.normalizeBookState(null, deck);
  S.settings.newPerDay = 5; S.settings.maxReviews = 2;
  const now = at(2026, 12, 12, 10);
  // 4 reviews due today, 1 learning due now, 1 review due next week
  ["x-0-0", "x-0-1", "x-0-2", "x-0-3"].forEach((id) => (S.cards[id] = { type: "review", due: now - DAY, ivl: 3, ease: 2.5, reps: 3, lapses: 0, last: now - 4 * DAY, step: 0 }));
  S.cards["x-1-0"] = { type: "learn", due: now - MIN, ivl: 0, ease: 2.5, reps: 1, lapses: 0, last: now - 2 * MIN, step: 0 };
  S.cards["x-2-0"] = { type: "review", due: now + 7 * DAY, ivl: 10, ease: 2.5, reps: 4, lapses: 0, last: now - 3 * DAY, step: 0 };
  const sm = C.summary(deck, S, now);
  assert.equal(sm.total, 30);
  assert.equal(sm.revDue, 4); assert.equal(sm.queuedRev, 2); assert.equal(sm.revOverLimit, 2);
  assert.equal(sm.learnDue, 1); assert.equal(sm.learnNow, 1);
  assert.equal(sm.newEligible, 24); assert.equal(sm.queuedNew, 5); assert.equal(sm.newOverLimit, 19);
  assert.equal(sm.queued, 1 + 2 + 5);
  assert.equal(sm.nextDue, now + 7 * DAY);
});

test("queue order: learning due now, then reviews, then new; respects scope and limits", () => {
  const deck = mkDeck(2, 4);
  let S = C.normalizeBookState(null, deck);
  const now = at(2026, 12, 12, 10);
  S.cards["x-1-1"] = { type: "review", due: now - DAY, ivl: 2, ease: 2.5, reps: 2, lapses: 0, last: now - 3 * DAY, step: 0 };
  S.cards["x-1-2"] = { type: "learn", due: now - MIN, ivl: 0, ease: 2.5, reps: 1, lapses: 0, last: now - 2 * MIN, step: 0 };
  assert.equal(C.nextCard(deck, S, now, { seed: 7 }).card.id, "x-1-2");
  delete S.cards["x-1-2"];
  assert.equal(C.nextCard(deck, S, now, { seed: 7 }).card.id, "x-1-1");
  S.settings.scope = [0];
  const n = C.nextCard(deck, S, now, { seed: 7 });
  assert.equal(n.kind, "new"); assert.equal(n.card.ch, 0);
  S.settings.newPerDay = 0;
  const e = C.nextCard(deck, S, now, { seed: 7 });
  assert.equal(e.card, null); assert.equal(e.reason, "new-limit");
  assert.equal(C.nextCard(deck, S, now, { seed: 7, extraNew: true }).kind, "new");
  S.settings.scope = [];
  assert.equal(C.nextCard(deck, S, now, {}).reason, "empty-scope");
});

test("new cards follow book order by default (1.8.0); interleaving is deterministic per seed and mixes chapters", () => {
  const deck = mkDeck(5, 6);
  const S = C.normalizeBookState(null, deck);
  const now = at(2026, 12, 12, 10);
  assert.equal(S.settings.interleave, false, "book order is the default");
  assert.equal(C.nextCard(deck, S, now, { seed: 11 }).card.id, "x-0-0");
  // an existing book state from before 1.8.0 moves to book order once; a later choice of interleaving stays
  const old = C.normalizeBookState({ settings: { interleave: true } }, deck);
  assert.equal(old.settings.interleave, false);
  old.settings.interleave = true;
  assert.equal(C.normalizeBookState(old, deck).settings.interleave, true, "the migration runs only once");
  S.settings.interleave = true;
  const a = C.nextCard(deck, S, now, { seed: 11 }).card.id;
  assert.equal(C.nextCard(deck, S, now, { seed: 11 }).card.id, a);
  const firsts = new Set([1, 2, 3, 4, 5, 6, 7, 8].map((s) => C.nextCard(deck, S, now, { seed: s }).card.ch));
  assert.ok(firsts.size > 1, "different seeds start in different chapters");
});
test("a concept session studies only its listed cards; list children follow their parent", () => {
  const deck = mkDeck(3, 4);
  const S = C.normalizeBookState(null, deck);
  const now = at(2026, 12, 12, 10);
  const only = Object.assign({}, S, { settings: Object.assign({}, S.settings, { only: ["x-2-1", "x-1-3"] }) });
  const f = C.inScopeFn(only);
  assert.deepEqual(deck.all.filter(f).map((c) => c.id).sort(), ["x-1-3", "x-2-1"]);
  assert.equal(C.nextCard(deck, only, now, { seed: 3 }).card.id, "x-1-3");
});
test("notebook import keeps every saved entry and adds only new ones", () => {
  const cur = { items: [{ key: "card:pfe:a", html: "A", at: 2 }] };
  const m = C.mergeNotebook(cur, { items: [{ key: "card:pfe:a", html: "other", at: 9 }, { key: "fx:x", html: "F", at: 5 }, { bad: 1 }] });
  assert.deepEqual(m.items.map((x) => x.key), ["fx:x", "card:pfe:a"]);
  assert.equal(m.items[1].html, "A", "an existing entry is never overwritten");
});

test("grade commits once and undo restores the exact previous state, counters and cursor", () => {
  const deck = mkDeck(1, 3);
  let S = C.normalizeBookState(null, deck);
  S.session = { cur: "x-0-0", shown: true, seed: 3 };
  const before = JSON.stringify(S);
  const now = at(2026, 12, 12, 10);
  const { state, undo } = C.applyGrade(S, "x-0-0", 3, now);
  assert.equal(state.log.length, 1); assert.equal(state.days[SRS.dayKey(now)].new, 1);
  assert.equal(JSON.stringify(S), before, "input untouched");
  const back = C.applyUndo(state, undo);
  assert.equal(back.cards["x-0-0"], undefined);
  assert.equal(back.log.length, 0);
  assert.equal(back.days[SRS.dayKey(now)], undefined);
  assert.equal(back.session.cur, "x-0-0"); assert.equal(back.session.shown, false);
});

test("reading, searching and self-test do not change the schedule (no state functions involved)", () => {
  const deck = mkDeck(1, 2);
  const S = C.normalizeBookState(null, deck);
  const snap = JSON.stringify(S.cards);
  C.summary(deck, S, Date.now()); C.nextCard(deck, S, Date.now(), {});
  assert.equal(JSON.stringify(S.cards), snap);
});

test("backup round trip, duplicate import, unavailable ids, invalid records, rollback-safe planning", () => {
  const deck = mkDeck(1, 3, "p"); const deck2 = mkDeck(1, 2, "q");
  const decks = { pfe: deck, sot: deck2 };
  const known = { pfe: new Set(deck.all.map((c) => c.id)), sot: new Set(deck2.all.map((c) => c.id)) };
  const now = at(2026, 12, 12, 10);
  let A = C.normalizeBookState(null, deck);
  A = C.applyGrade(A, "p-0-0", 3, now).state;
  A = C.applyGrade(A, "p-0-1", 4, now + MIN).state;
  const bk = C.makeBackup({ pfe: A }, { lang: "tr", theme: "dark" }, { ai: { cfg: { model: "m" }, threads: {} } }, "1.1.0", now);
  assert.equal(bk.format, "delta-deck-backup"); assert.equal(bk.version, 2);
  assert.ok(!JSON.stringify(bk).includes("sk-ant"), "no key material");
  // import into an empty device
  const p = C.parseBackup(JSON.parse(JSON.stringify(bk)), known, "pfe");
  const plan = C.planImport({}, p, known, decks);
  assert.equal(plan.report.pfe.added, 2); assert.equal(plan.report.pfe.eventsAdded, 2);
  // reimport → nothing duplicated
  const plan2 = C.planImport({ pfe: plan.result.pfe }, p, known, decks);
  assert.equal(plan2.report.pfe.added, 0); assert.equal(plan2.report.pfe.unchanged, 2);
  assert.equal(plan2.report.pfe.eventsDuplicate, 2); assert.equal(plan2.result.pfe.log.length, 2);
  // due time and stage preserved across devices
  assert.deepEqual(plan.result.pfe.cards["p-0-1"], A.cards["p-0-1"]);
  // unavailable + invalid
  const bad = JSON.parse(JSON.stringify(bk));
  bad.books.pfe.cards["p-9-9"] = A.cards["p-0-0"];
  bad.books.pfe.cards["p-0-2"] = { type: "weird" };
  bad.books.pfe.log.push({ t: "x" });
  const plan3 = C.planImport({ pfe: plan.result.pfe }, C.parseBackup(bad, known, "pfe"), known, decks);
  assert.equal(plan3.report.pfe.unavailable, 1); assert.equal(plan3.report.pfe.invalid, 2);
  assert.ok(plan3.result.pfe.orphans["p-9-9"], "unresolved references kept recoverable");
  // newer local review is kept
  const local = C.applyGrade(plan.result.pfe, "p-0-0", 4, now + 2 * DAY).state;
  const plan4 = C.planImport({ pfe: local }, p, known, decks);
  assert.equal(plan4.report.pfe.keptLocal, 1);
  assert.deepEqual(plan4.result.pfe.cards["p-0-0"], local.cards["p-0-0"]);
  // other books untouched
  assert.equal(plan4.result.sot, undefined);
});

test("1.0.0 export (single book raw state) is recognised and routed to the matching book", () => {
  const deck = mkDeck(1, 3, "p"); const deck2 = mkDeck(1, 2, "q");
  const known = { pfe: new Set(deck.all.map((c) => c.id)), sot: new Set(deck2.all.map((c) => c.id)) };
  const legacy = { settings: { lang: "en", theme: "dark", newPerDay: 15, maxReviews: 200, interleave: true, scope: [0], types: ["atom"] },
    cards: { "q-0-1": { type: "review", step: 0, due: 1, ivl: 3, ease: 2.5, reps: 3, lapses: 0, last: 1 } }, log: [{ t: 5, id: "q-0-1", g: 3, k: "learn", ivl: 1 }], days: {}, learnPos: {} };
  const p = C.parseBackup(legacy, known, "pfe");
  assert.equal(p.legacy, true); assert.ok(p.books.sot);
  const plan = C.planImport({}, p, known, { pfe: deck, sot: deck2 });
  assert.equal(plan.report.sot.added, 1);
  assert.equal(plan.result.sot.settings.newPerDay, 15, "existing saved settings kept");
  assert.throws(() => C.parseBackup({ hello: 1 }, known, "pfe"));
  assert.throws(() => C.parseBackup({ format: "delta-deck-backup", version: 99, books: {} }, known, "pfe"));
});

test("normalizeBookState keeps 1.0.0 data and default of 20 new cards", () => {
  const deck = mkDeck(2, 2);
  const fresh = C.normalizeBookState(null, deck);
  assert.equal(fresh.settings.newPerDay, 20);
  const old = { settings: { newPerDay: 35, scope: [0], types: ["atom"], knownCh: [0], knownT: ["atom"] }, cards: { "x-0-0": { type: "review", due: 9, ivl: 4, ease: 2.5, reps: 2, lapses: 0, last: 3, step: 0 } }, log: [{ t: 1, id: "x-0-0", g: 3, k: "new", ivl: 0 }], days: { "2026-01-01": { new: 1, rev: 0 } }, learnPos: { ch: 0, i: 1 } };
  const n = C.normalizeBookState(JSON.parse(JSON.stringify(old)), deck);
  assert.equal(n.settings.newPerDay, 35);
  assert.deepEqual(n.settings.scope, [0, 1], "new chapter joins scope automatically");
  assert.deepEqual(n.cards, old.cards); assert.equal(n.log[0].e, "1|x-0-0|3");
});

test("Dirty Formulas user data: backup round trip and merge", () => {
  const books = {};
  const b = C.makeBackup(books, { lang: "tr" }, { fx: { fav: { a: 5 }, notes: { a: { md: "mine", at: 10 } } } }, "1.3.0", Date.UTC(2026, 11, 13));
  assert.deepEqual(b.fx, { fav: { a: 5 }, notes: { a: { md: "mine", at: 10 } } });
  const empty = C.makeBackup(books, { lang: "tr" }, { fx: { fav: {}, notes: {} } }, "1.3.0", 0);
  assert.equal(empty.fx, undefined);
  const parsed = C.parseBackup(JSON.parse(JSON.stringify(Object.assign(b, { books: {} }))), {}, "pfe");
  assert.ok(parsed.fx);
  const cur = { fav: { b: 1 }, notes: { a: { md: "newer local", at: 20 }, c: { md: "keep", at: 1 } } };
  const inc = { fav: { a: 5, zz: 1 }, notes: { a: { md: "older", at: 10 }, d: { md: "new", at: 3 }, zz: { md: "x", at: 9 } } };
  const m = C.mergeFxUser(cur, inc, (id) => id !== "zz");
  assert.deepEqual(Object.keys(m.fav).sort(), ["a", "b"]);
  assert.equal(m.notes.a.md, "newer local");
  assert.equal(m.notes.c.md, "keep");
  assert.equal(m.notes.d.md, "new");
  assert.equal(m.notes.zz, undefined);
  const m2 = C.mergeFxUser(cur, { notes: { a: { md: "even newer", at: 30 } } });
  assert.equal(m2.notes.a.md, "even newer");
});
