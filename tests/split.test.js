"use strict";
// 1.4.0 list-item children: deterministic ids, nothing reset, parent/child exclusivity, real-data counts.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("path");
const SRS = require("../app/srs.js");
const C = require("../app/core.js");
const at = (y, m, d, h) => new Date(y, m - 1, d, h).getTime();

function deckWithList() {
  const list = (p) => `(1) ${p} alpha item. (2) ${p} beta item. (3) ${p} gamma item.`;
  const data = { types: { atom: {} }, chapters: [{ no: 1, title: { tr: "B", en: "C" }, cards: [
    { id: "L-1", t: "atom", q: { en: "Name the three?", tr: "Üçü nedir?" }, a: { en: list("en"), tr: list("tr") } },
    { id: "P-2", t: "atom", q: { en: "Plain?", tr: "Düz?" }, a: { en: "(1) only one. (2) two.", tr: "(1) bir. (2) iki." } },
    { id: "M-3", t: "atom", q: { en: "Mismatch?", tr: "Uyumsuz?" }, a: { en: "(1) a item. (2) b item. (3) c item.", tr: "(1) a madde. (2) b madde." } },
  ] }] };
  return C.indexDeck(data);
}

test("a 3-item list in both languages gets stable children; 2-item and mismatched lists do not", () => {
  const d = deckWithList();
  assert.deepEqual(d.kids.map((k) => k.id), ["L-1~1", "L-1~2", "L-1~3"]);
  assert.equal(d.all.length, 3, "Read/search/totals still see the original three cards");
  assert.equal(d.byId["L-1"].kids, 3);
  assert.ok(!d.byId["P-2"].kids && !d.byId["M-3"].kids);
  const k2 = d.byId["L-1~2"];
  assert.match(k2.q.en, /cloze-gap/); assert.match(k2.q.en, /alpha item/); assert.doesNotMatch(k2.q.en, /beta item/);
  assert.match(k2.a.tr, /tr beta item/);
  assert.deepEqual(d.pool.map((c) => c.id), ["L-1", "L-1~1", "L-1~2", "L-1~3", "P-2", "M-3"], "children follow their parent in book order");
  assert.deepEqual(deckWithList().kids.map((k) => k.q.en), d.kids.map((k) => k.q.en), "deterministic");
});

test("an unstudied parent is replaced by its children; a studied parent keeps its schedule and children stay out", () => {
  const d = deckWithList(); const now = at(2026, 12, 20, 10);
  const S = C.normalizeBookState(null, d);
  const first = C.nextCard(d, S, now, { seed: 1 });
  assert.equal(first.card.id.startsWith("L-1~") || first.card.id === "P-2" || first.card.id === "M-3", true);
  assert.equal(C.summary(d, S, now).total, 5, "3 children + 2 plain cards");
  S.settings.interleave = false;
  assert.equal(C.nextCard(d, S, now, { seed: 1 }).card.id, "L-1~1");
  // studied before 1.4.0: parent stays, children excluded, nothing about the parent changes
  const st = { type: "review", due: now - 1000, ivl: 5, ease: 2.5, reps: 3, lapses: 0, last: now - 5 * SRS.DAY, step: 0 };
  S.cards["L-1"] = Object.assign({}, st);
  assert.equal(C.summary(d, S, now).total, 3);
  assert.equal(C.nextCard(d, S, now, { seed: 1 }).card.id, "L-1");
  assert.deepEqual(S.cards["L-1"], st);
  // switch off: plain parents everywhere
  delete S.cards["L-1"]; S.settings.split = false;
  assert.equal(C.summary(d, S, now).total, 3);
  assert.equal(C.nextCard(d, S, now, { seed: 1 }).card.id, "L-1");
});

test("grading a child stores progress under the child id and backups keep it", () => {
  const d = deckWithList(); const now = at(2026, 12, 20, 10);
  const S = C.normalizeBookState(null, d);
  const { state } = C.applyGrade(S, "L-1~2", 3, now);
  assert.ok(state.cards["L-1~2"] && !state.cards["L-1"]);
  const books = [{ code: "t", deck: d, state }];
  const b = C.makeBackup(books.reduce((o, x) => ((o[x.code] = x.state), o), {}), { lang: "en" }, {}, "1.4.0", now);
  assert.ok(JSON.stringify(b).includes("L-1~2"));
});

test("real data: list children are unique and never collide with card ids", () => {
  global.window = global.window || {};
  const D = path.join(__dirname, "..", "app", "data");
  require(path.join(D, "cards.js")); require(path.join(D, "books.js"));
  for (const c of ["sot", "ben", "spot", "bou", "edx", "tal", "nefm"]) require(path.join(D, c + ".js"));
  let parents = 0, kids = 0; const seen = new Set();
  for (const b of window.DD_BOOKS) {
    const d = C.indexDeck(JSON.parse(JSON.stringify(b.data)));
    d.all.forEach((c) => seen.add(c.id));
    for (const k of d.kids) { assert.ok(!seen.has(k.id), k.id); seen.add(k.id); assert.ok(k.cloze.n >= 3); }
    parents += d.all.filter((c) => c.kids).length; kids += d.kids.length;
  }
  assert.equal(parents, 78); assert.equal(kids, 272);
});

test("migration: a v1.3.0 backup with a studied list card imports unchanged into 1.4.0", () => {
  const d = deckWithList(); const now = at(2026, 12, 20, 10);
  // what 1.3.0 wrote: same backup format v2, list parent studied, no children ids anywhere
  let old = C.normalizeBookState(null, d);
  old = C.applyGrade(old, "L-1", 3, now - 3 * SRS.DAY).state;
  old = C.applyGrade(old, "P-2", 4, now - 3 * SRS.DAY + 60000).state;
  const bk = JSON.parse(JSON.stringify(C.makeBackup({ t: old }, { lang: "tr" }, {}, "1.3.0", now - SRS.DAY)));
  const known = { t: new Set(d.pool.map((c) => c.id)) };
  const plan = C.planImport({}, C.parseBackup(bk, known, "t"), known, { t: d });
  const S = plan.result.t;
  assert.equal(plan.report.t.added, 2); assert.equal(plan.report.t.unavailable, 0);
  assert.deepEqual(S.cards["L-1"], old.cards["L-1"], "parent schedule identical");
  assert.equal(S.log.length, 2);
  // the studied parent keeps being reviewed; its children never appear
  const act = C.activeFn(S);
  assert.ok(act(d.byId["L-1"]) && !d.kids.some((k) => act(k)));
  assert.ok(!Object.keys(S.cards).some((id) => id.includes("~")), "no progress invented for children");
});
