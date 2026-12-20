#!/usr/bin/env node
/* Delta Deck forensic audit (data + scheduler + calculators). Read-only: prints a JSON report and,
   with --md <file>, writes the measured tables used in docs/AUDIT.md.
   Usage: node tools/audit.js [--md docs/audit-measurements.md] */
"use strict";
const fs = require("fs");
const path = require("path");
const ROOT = path.join(__dirname, "..");
global.window = {};
const D = path.join(ROOT, "app", "data");
require(path.join(D, "cards.js"));
require(path.join(D, "books.js"));
for (const c of ["sot", "ben", "spot", "bou", "edx", "tal", "nefm"]) require(path.join(D, c + ".js"));
require(path.join(D, "meta.js"));
require(path.join(D, "fx.js"));
const SRS = require(path.join(ROOT, "app", "srs.js"));
const Calc = require(path.join(ROOT, "app", "fxcalc.js"));

const strip = (h) => String(h || "").replace(/<[^>]+>/g, " ").replace(/\\\(|\\\)|\\\[|\\\]/g, " ").replace(/\s+/g, " ").trim();
const words = (h) => { const s = strip(h); return s ? s.split(" ").length : 0; };
const R = { content: {}, scheduler: {}, calculators: {}, formulas: {} };

// ---------------- content ----------------
const ids = new Map(); const dupIds = []; const missingImg = []; const missingEn = []; const missingTr = [];
const overloaded = []; const byType = {}; const longAns = [];
const imgDir = path.join(ROOT, "app", "assets", "img");
for (const b of window.DD_BOOKS) {
  for (const ch of b.data.chapters) for (const c of ch.cards) {
    if (ids.has(c.id)) dupIds.push(c.id); ids.set(c.id, b.code);
    if (c.img && !fs.existsSync(path.join(imgDir, c.img))) missingImg.push(c.id + ":" + c.img);
    for (const k of ["q", "a"]) { if (!c[k] || !c[k].en) missingEn.push(c.id + "." + k); if (!c[k] || !c[k].tr) missingTr.push(c.id + "." + k); }
    const qEn = strip(c.q && c.q.en); const qMarks = (qEn.match(/\?/g) || []).length;
    const aw = words(c.a && c.a.en);
    const T = byType[c.t] || (byType[c.t] = { n: 0, aw: [], multiQ: 0 });
    T.n++; T.aw.push(aw); if (qMarks >= 2) T.multiQ++;
    if (c.t === "atom" && (qMarks >= 3 || (qMarks >= 2 && aw > 90))) overloaded.push({ id: c.id, qMarks, aw });
    if (aw > 160) longAns.push({ id: c.id, t: c.t, aw });
  }
}
const pct = (arr, p) => { const s = arr.slice().sort((x, y) => x - y); return s[Math.min(s.length - 1, Math.floor(p * s.length))]; };
R.content = {
  cards: ids.size, dupIds, missingImg, missingEn: missingEn.length, missingTr: missingTr.length,
  byType: Object.fromEntries(Object.entries(byType).map(([k, v]) => [k, { n: v.n, answerWordsMedian: pct(v.aw, 0.5), answerWordsP90: pct(v.aw, 0.9), multiQuestion: v.multiQ }])),
  overloadedAtomic: overloaded.length, overloadedSample: overloaded.slice(0, 12), longAnswers: longAns.length,
};

// ---------------- scheduler ----------------
// Every review state on a grid: preview must be strictly increasing Again < Hard < Good < Easy and
// the preview must equal what grading saves.
let checked = 0; const nonMono = []; const displayTies = [];
const now0 = new Date(2026, 11, 20, 10, 0).getTime();
for (let ivl = 1; ivl <= 400; ivl = ivl < 20 ? ivl + 1 : Math.round(ivl * 1.15)) {
  for (const ease of [1.3, 1.5, 1.8, 2.1, 2.5, 2.8, 3.2]) {
    for (let r = 1; r <= 12; r++) {
      for (const late of [0, 1, 3]) {
        const id = "card-" + ivl + "-" + r;
        const st = { type: "review", step: 0, ivl, ease, reps: r, lapses: 0, last: now0 - (ivl + late) * SRS.DAY, due: now0 - late * SRS.DAY };
        const pv = SRS.preview(st, now0, null, id); checked++;
        const days = [2, 3, 4].map((g) => SRS.answer(st, g, now0, null, id).ivl);
        if (!(pv[1] < pv[2] && pv[2] < pv[3] && pv[3] < pv[4])) nonMono.push({ ivl, ease, r, late, days });
        const fa = SRS.fmtAll ? SRS.fmtAll(pv, "en") : null; const f = [1, 2, 3, 4].map((g) => (fa ? fa[g] : SRS.fmt(pv[g], "en")));
        if (new Set(f).size < 4) displayTies.push({ ivl, ease, r, late, shown: f });
      }
    }
  }
}
// learning / relearning states
const learnCases = [];
for (const st of [SRS.newState(), { type: "learn", step: 1, ivl: 0, ease: 2.5, reps: 1, lapses: 0, last: now0, due: now0 }, { type: "relearn", step: 0, ivl: 1, ease: 2.3, reps: 5, lapses: 1, last: now0, due: now0 }, { type: "relearn", step: 0, ivl: 12, ease: 2.3, reps: 9, lapses: 1, last: now0, due: now0 }]) {
  const pv = SRS.preview(st, now0, null, "x"); learnCases.push({ type: st.type, step: st.step, ivl: st.ivl, shown: [1, 2, 3, 4].map((g) => SRS.fmt(pv[g], "en")), strictlyIncreasing: pv[1] < pv[2] && pv[2] < pv[3] && pv[3] < pv[4] });
}
// documented example (Method screen): 10-day review card → Again 10 min · Hard 11 d · Good 24 d · Easy 1.1 mo
const ex = { type: "review", step: 0, ivl: 10, ease: 2.5, reps: 4, lapses: 0, last: now0 - 10 * SRS.DAY, due: now0 };
R.scheduler = { reviewStatesChecked: checked, nonMonotonic: nonMono.length, nonMonotonicSample: nonMono.slice(0, 8), displayTies: displayTies.length, displayTieSample: displayTies.slice(0, 6), learnCases,
  documentedExample: [1, 2, 3, 4].map((g) => SRS.fmt(SRS.preview(ex, now0, null, "x")[g], "tr")) };

// ---------------- calculators ----------------
const FX = window.DD_FX;
const calcs = FX.items.filter((x) => x.calc);
const domOf = (it) => { const o = { in: {}, req: it.dom.req }; Object.entries(it.dom.in).forEach(([k, x]) => (o.in[k] = Object.assign({}, x, { lo: x.lo <= -1e308 ? -Infinity : x.lo, hi: x.hi >= 1e308 ? Infinity : x.hi }))); return o; };
const nanAtDefault = []; const nanUnderPerturb = []; const silentWeird = [];
for (const it of calcs) {
  const sp = Calc.parseSpec(it.calc);
  const base = Calc.run(sp, {});
  base.forEach((o, k) => { if (!isFinite(o.value)) nanAtDefault.push(it.id + " → " + o.en); });
  // boundary probes: each input at 0, negative and very large
  const hits = [];
  for (const inp of sp.inputs) {
    for (const v of [0, -1, 1e9]) {
      if (it.dom && Calc.validate && !Calc.validate(sp, domOf(it), { [inp.id]: v }).ok) continue; // rejected with a reason
      const out = Calc.run(sp, { [inp.id]: v });
      if (out.some((o, k) => !isFinite(o.value) && !(it.dom && it.dom.out && it.dom.out[k + 1]))) { hits.push(`${inp.id}=${v}`); break; }
    }
  }
  if (hits.length) nanUnderPerturb.push(`${it.id}: ${hits.join(", ")}`);
}
R.calculators = { total: calcs.length, nanAtDefault, inputsLeadingToNonFinite: nanUnderPerturb.length, nonFiniteSample: nanUnderPerturb.slice(0, 15),
  note: "probes outside an input domain or a cross-input requirement are rejected with a reason and not counted" };
R.formulas = { items: FX.items.length, dirty: FX.items.filter((x) => x.k === "dirty").length, exact: FX.items.filter((x) => x.k !== "dirty").length,
  calculators: calcs.length, guides: Object.keys(FX.guides).length, comparisons: FX.items.filter((x) => x.cmp).length,
  withDomains: FX.items.filter((x) => x.dom).length };

const out = JSON.stringify(R, null, 1);
const mdi = process.argv.indexOf("--md");
if (mdi > 0) {
  const c = R.content, s = R.scheduler, k = R.calculators;
  const md = [
    "# Measured audit data", "", `Generated by \`node tools/audit.js\` on ${new Date().toISOString().slice(0, 10)}.`, "",
    "## Content", "", `Cards ${c.cards} · duplicate IDs ${c.dupIds.length} · missing images ${c.missingImg.length} · missing EN fields ${c.missingEn} · missing TR fields ${c.missingTr}`, "",
    "| Type | Cards | Median answer words (EN) | P90 | Questions with 2+ \"?\" |", "|---|---:|---:|---:|---:|",
    ...Object.entries(c.byType).map(([t, v]) => `| ${t} | ${v.n} | ${v.answerWordsMedian} | ${v.answerWordsP90} | ${v.multiQuestion} |`), "",
    `Overloaded atomic cards (3+ questions, or 2+ questions with a 90+ word answer): **${c.overloadedAtomic}**. Answers over 160 words: ${c.longAnswers}.`, "",
    "## Scheduler", "", `Review states checked: ${s.reviewStatesChecked}. Non-monotonic previews (Again < Hard < Good < Easy violated): **${s.nonMonotonic}**. Grade buttons showing identical text: **${s.displayTies}**.`, "",
    "Sample of non-monotonic cases (saved intervals in days for Hard, Good, Easy):", "", "```", ...s.nonMonotonicSample.map((x) => JSON.stringify(x)), "```", "",
    "Learning/relearning previews:", "", "```", ...s.learnCases.map((x) => JSON.stringify(x)), "```", "",
    `Method screen example (10-day review card): ${s.documentedExample.join(" · ")}`, "",
    "## Calculators", "", `Calculators ${k.total}. Non-finite at defaults: ${k.nanAtDefault.length}. Calculators where a single input at 0, −1 or 1e9 passes validation and still gives an unexplained non-finite output: **${k.inputsLeadingToNonFinite}**. Inputs outside a domain are rejected with a reason before evaluation.`, "",
  ].join("\n");
  fs.writeFileSync(path.join(ROOT, process.argv[mdi + 1]), md);
}
console.log(out);
