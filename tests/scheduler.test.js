// node --test tests/   (run under several TZ values; see package.json "test")
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const SRS = require("../app/srs.js");
const { MIN, DAY } = SRS;

const at = (y, m, d, h, mi) => new Date(y, m - 1, d, h, mi || 0, 0, 0).getTime();

test("learning steps 1 and 10 minutes, Good graduates to 1 day, Easy to 4 days", () => {
  const now = at(2026, 12, 12, 10, 0);
  let s = SRS.answer(SRS.newState(), 3, now, null, "c1");
  assert.equal(s.type, "learn"); assert.equal(s.step, 1); assert.equal(s.due - now, 10 * MIN);
  const again = SRS.answer(SRS.newState(), 1, now, null, "c1");
  assert.equal(again.due - now, 1 * MIN);
  const hard = SRS.answer(SRS.newState(), 2, now, null, "c1");
  assert.equal(hard.due - now, Math.round((1 + 10) / 2) * MIN);
  const grad = SRS.answer(s, 3, now + 10 * MIN, null, "c1");
  assert.equal(grad.type, "review"); assert.equal(grad.ivl, 1);
  assert.equal(grad.due, at(2026, 12, 13, 4, 0));
  const easy = SRS.answer(SRS.newState(), 4, now, null, "c1");
  assert.equal(easy.ivl, 4); assert.equal(easy.due, at(2026, 12, 16, 4, 0));
});

test("lapse goes to relearning after 10 minutes and halves the interval", () => {
  const now = at(2026, 12, 12, 10, 0);
  const rev = { type: "review", step: 0, due: now, ivl: 20, ease: 2.5, reps: 5, lapses: 0, last: now - 20 * DAY };
  const s = SRS.answer(rev, 1, now, null, "c2");
  assert.equal(s.type, "relearn"); assert.equal(s.due - now, 10 * MIN); assert.equal(s.ivl, 10); assert.equal(s.lapses, 1);
  assert.ok(Math.abs(s.ease - 2.3) < 1e-9);
  const back = SRS.answer(s, 3, now + 10 * MIN, null, "c2");
  assert.equal(back.type, "review"); assert.equal(back.ivl, 10);
});

test("study day rolls over at 04:00 local time (03:59 vs 04:00)", () => {
  const a = at(2026, 12, 13, 3, 59), b = at(2026, 12, 13, 4, 0);
  assert.equal(SRS.dayKey(a), "2026-12-12");
  assert.equal(SRS.dayKey(b), "2026-12-13");
  assert.equal(SRS.startOfDay(a), at(2026, 12, 12, 4, 0));
  assert.equal(SRS.endOfDay(a), b);
  // graduating at 03:59 is due at 04:00 (start of next study day), at 04:00 a day later
  const l = { type: "learn", step: 1, due: a, ivl: 0, ease: 2.5, reps: 1, lapses: 0, last: a - 10 * MIN };
  assert.equal(SRS.answer(l, 3, a, null, "x").due, at(2026, 12, 13, 4, 0));
  assert.equal(SRS.answer(Object.assign({}, l, { last: b - 10 * MIN }), 3, b, null, "x").due, at(2026, 12, 14, 4, 0));
});

test("day boundaries stay at 04:00 across a DST change when the zone has one", () => {
  // In zones without DST (e.g. Europe/Istanbul) this is trivially true; in America/New_York the
  // 2027-03-14 change makes a calendar day 23 h long.
  const before = at(2027, 3, 13, 12, 0);
  for (let k = 1; k <= 3; k++) {
    const due = SRS.dueAfterDays(before, k);
    assert.equal(new Date(due).getHours(), 4, "due at 04:00 local after " + k + " days");
  }
});

test("preview equals the saved due date for every grade (deterministic fuzz)", () => {
  const now = at(2026, 12, 12, 9, 30);
  const rev = { type: "review", step: 0, due: now, ivl: 30, ease: 2.5, reps: 7, lapses: 0, last: now - 30 * DAY };
  for (const id of ["a", "b", "pfe-1", "nefm-22-004"]) {
    const pv = SRS.preview(rev, now, null, id);
    for (const g of [1, 2, 3, 4]) assert.equal(SRS.answer(rev, g, now, null, id).due - now, pv[g]);
    assert.deepEqual(SRS.preview(rev, now, null, id), pv, "repeatable");
  }
});

test("review intervals grow and respect ease and bounds", () => {
  const now = at(2026, 12, 12, 9, 0);
  const rev = { type: "review", step: 0, due: now, ivl: 10, ease: 2.5, reps: 4, lapses: 0, last: now - 10 * DAY };
  const g2 = SRS.answer(rev, 2, now, null, "k"), g3 = SRS.answer(rev, 3, now, null, "k"), g4 = SRS.answer(rev, 4, now, null, "k");
  assert.ok(g2.ivl >= 11 && g2.ivl <= 13);
  assert.ok(g3.ivl >= 24 && g3.ivl <= 26);
  assert.ok(g4.ivl >= 31 && g4.ivl <= 34);
  assert.ok(g2.ivl < g3.ivl && g3.ivl < g4.ivl);
  assert.ok(Math.abs(g2.ease - 2.35) < 1e-9 && Math.abs(g4.ease - 2.65) < 1e-9);
  const big = SRS.answer(Object.assign({}, rev, { ivl: 3600 }), 4, now, null, "k");
  assert.ok(big.ivl <= SRS.DEFAULTS.maxIvl);
});

test("does not mutate input and rejects bad grades", () => {
  const s = SRS.newState(); const copy = JSON.stringify(s);
  SRS.answer(s, 3, Date.now(), null, "z");
  assert.equal(JSON.stringify(s), copy);
  assert.throws(() => SRS.answer(s, 5, Date.now()));
  assert.throws(() => SRS.answer(s, 3, NaN));
});

test("1.0.0 learning transitions are unchanged", () => {
  // Re-implementation of the 1.0.0 learning branch (no fuzz involved) must match exactly.
  const now = at(2026, 6, 1, 15, 0);
  const cases = [[SRS.newState(), 1], [SRS.newState(), 2], [SRS.newState(), 3], [SRS.newState(), 4]];
  const expect = [now + MIN, now + 6 * MIN, now + 10 * MIN, SRS.startOfDay(now) + 4 * DAY];
  cases.forEach(([s, g], i) => assert.equal(SRS.answer(s, g, now, null, "id").due, expect[i]));
});

test("1.4.0: Again < Hard < Good < Easy for every review state on a grid (audit A-01)", () => {
  const now = at(2026, 12, 20, 10, 0);
  let n = 0;
  for (let ivl = 1; ivl <= 400; ivl = ivl < 20 ? ivl + 1 : Math.round(ivl * 1.15)) {
    for (const ease of [1.3, 1.5, 1.8, 2.1, 2.5, 2.8, 3.2]) {
      for (let reps = 1; reps <= 12; reps++) {
        for (const late of [0, 1, 3]) {
          const id = "card-" + ivl + "-" + reps;
          const st = { type: "review", step: 0, ivl, ease, reps, lapses: 0, last: now - (ivl + late) * DAY, due: now - late * DAY };
          const pv = SRS.preview(st, now, null, id);
          assert.ok(pv[1] < pv[2] && pv[2] < pv[3] && pv[3] < pv[4], JSON.stringify({ ivl, ease, reps, late }));
          const d = [2, 3, 4].map((g) => SRS.answer(st, g, now, null, id).ivl);
          assert.ok(d[0] >= ivl + 1 && d[0] < d[1] && d[1] < d[2]);
          for (const g of [1, 2, 3, 4]) assert.equal(SRS.answer(st, g, now, null, id).due - now, pv[g]);
          n++;
        }
      }
    }
  }
  assert.ok(n > 10000);
});

test("1.4.0: relearning Hard is longer than Again and shorter than Good (audit A-02)", () => {
  const now = at(2026, 12, 20, 10, 0);
  for (const ivl of [1, 5, 12, 60]) {
    const st = { type: "relearn", step: 0, ivl, ease: 2.3, reps: 6, lapses: 1, last: now, due: now };
    const pv = SRS.preview(st, now, null, "r");
    assert.equal(pv[1], 10 * MIN);
    assert.equal(pv[2], 15 * MIN);
    assert.ok(pv[2] < pv[3] && pv[3] < pv[4]);
  }
  // first learning step keeps the 1.0.0 behaviour (average of 1 and 10 min)
  assert.equal(SRS.preview(SRS.newState(), now, null, "n")[2], 6 * MIN);
});
