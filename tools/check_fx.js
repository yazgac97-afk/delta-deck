#!/usr/bin/env node
// Checks the Dirty Formulas catalog: KaTeX renders every formula and inline math, calculator specs parse
// and evaluate to finite numbers, card links exist. Prints calculator outputs with defaults (--calc).
"use strict";
const path = require("path");
const katex = require(path.join(__dirname, "..", "app", "node_modules", "katex"));
const FXCalc = require(path.join(__dirname, "..", "app", "fxcalc.js"));
const D = path.join(__dirname, "..", "app", "data");
global.window = {};
require(path.join(D, "fx.js"));
require(path.join(D, "cards.js")); require(path.join(D, "books.js"));
["sot", "ben", "spot", "edx", "bou", "tal", "nefm"].forEach((c) => require(path.join(D, c + ".js")));
const ids = new Set(); window.DD_BOOKS.forEach((b) => b.data.chapters.forEach((ch) => ch.cards.forEach((c) => ids.add(c.id))));
const FX = window.DD_FX;
const errs = []; let n = 0;
const tex = (s, where, display) => { n++; try { katex.renderToString(s, { throwOnError: true, displayMode: !!display, strict: "ignore" }); } catch (e) { errs.push(`${where}: ${e.message.slice(0, 160)}`); } };
const inline = (txt, where) => { const re = /\\\(([\s\S]+?)\\\)/g; let m; while ((m = re.exec(txt))) tex(m[1], where); if (/\$/.test(txt.replace(/\\\$/g, ""))) errs.push(`${where}: stray $`); };
const showCalc = process.argv.includes("--calc");
const only = process.argv.find((a) => a.startsWith("--book="));
FX.items.forEach((it) => {
  if (only && it.b !== only.slice(7)) return;
  tex(it.f, it.id + ".f", true); if (it.fx) tex(it.fx, it.id + ".fx", true);
  it.v.forEach((v, i) => { tex(v[0], `${it.id}.v${i}`); inline(v[1], `${it.id}.v${i}.en`); inline(v[2], `${it.id}.v${i}.tr`); });
  ["n", "w", "u", "i", "h", "e", "r", "x"].forEach((k) => { if (it[k]) { inline(it[k].en, `${it.id}.${k}.en`); inline(it[k].tr, `${it.id}.${k}.tr`); } });
  it.cards.forEach((c) => { if (!ids.has(c)) errs.push(`${it.id}: unknown card ${c}`); });
  (it.also || []).forEach((a) => a.cards.forEach((c) => { if (!ids.has(c)) errs.push(`${it.id}: unknown also-card ${c}`); }));
  if (it.calc) {
    try {
      const sp = FXCalc.parseSpec(it.calc);
      const out = FXCalc.run(sp, {});
      out.forEach((o) => { if (!isFinite(o.value)) errs.push(`${it.id}: calc output "${o.en}" not finite`); });
      if (showCalc) console.log(`${it.id}: ` + sp.inputs.map((i) => `${i.id}=${i.def}`).join(", ") + " → " + out.map((o) => `${o.en} = ${+o.value.toPrecision(6)}`).join(" | "));
      if (it.cmp) {
        const c = it.cmp; const inp = sp.inputs.find((i) => i.id === c.x);
        if (!inp) errs.push(`${it.id}: cmp input ${c.x} not in calc`);
        else if (!(c.lo < c.hi)) errs.push(`${it.id}: cmp range`);
        else if (!out[c.d - 1] || !out[c.e - 1] || c.d === c.e) errs.push(`${it.id}: cmp output index`);
        else for (let k = 0; k <= 40; k++) { const v = {}; v[c.x] = c.lo + (c.hi - c.lo) * k / 40; const o = FXCalc.run(sp, v); if (!isFinite(o[c.d - 1].value) || !isFinite(o[c.e - 1].value)) { errs.push(`${it.id}: cmp not finite at ${c.x}=${v[c.x]}`); break; } }
        if (showCalc && inp) { const o1 = FXCalc.run(sp, { [c.x]: c.lo }), o2 = FXCalc.run(sp, { [c.x]: c.hi }); console.log(`  cmp ${it.id}: ${c.x}=${c.lo}: ${o1[c.d - 1].value.toFixed(4)} vs ${o1[c.e - 1].value.toFixed(4)} | ${c.x}=${c.hi}: ${o2[c.d - 1].value.toFixed(4)} vs ${o2[c.e - 1].value.toFixed(4)}`); }
      }
    } catch (e) { errs.push(`${it.id}: calc ${e.message}`); }
  }
});
// Domain property test (audit A-06): random inputs drawn around the defaults, kept inside each input's domain
// and the calculator's cross-input requirements, must give finite outputs — except outputs that declare why
// they can be undefined (out-notes in _domains.fx). Fixed seed, so a failure is reproducible.
let seed = 20261220; const rnd = () => { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x7fffffff; };
const unbig = (d) => Object.assign({}, d, { lo: d.lo <= -1e308 ? -Infinity : d.lo, hi: d.hi >= 1e308 ? Infinity : d.hi });
let propN = 0;
FX.items.filter((x) => x.calc).forEach((it) => {
  if (!it.dom) { errs.push(`${it.id}: no input domains`); return; }
  const sp = FXCalc.parseSpec(it.calc); const dom = { in: {}, req: it.dom.req, out: it.dom.out };
  Object.entries(it.dom.in).forEach(([k, d]) => (dom.in[k] = unbig(d)));
  // the boundary itself must be rejected or accepted exactly as declared
  sp.inputs.forEach((i) => { const d = dom.in[i.id]; if (isFinite(d.lo) && !d.loIn && FXCalc.validate(sp, dom, { [i.id]: d.lo }).ok) errs.push(`${it.id}.${i.id}: open lower bound accepted`); });
  for (let n = 0; n < 400; n++) {
    const v = {};
    sp.inputs.forEach((i) => { const d = dom.in[i.id]; let x = i.def;
      for (let t = 0; t < 40; t++) { const base = i.def === 0 ? 1 : Math.abs(i.def); let y = rnd() < 0.8 ? i.def + (rnd() * 2 - 1) * base * 1.5 : i.def * (0.25 + 3.75 * rnd()); if (d.int) y = Math.round(y); if (FXCalc.inDomain(y, d)) { x = y; break; } }
      v[i.id] = x; });
    if (!FXCalc.validate(sp, dom, v).ok) continue;
    propN++;
    FXCalc.run(sp, v).forEach((o, k) => { if (!isFinite(o.value) && !(dom.out && dom.out[k + 1])) errs.push(`${it.id}: in-domain inputs ${JSON.stringify(v)} give non-finite "${o.en}"`); });
  }
});
console.log(`domain property test: ${propN} in-domain input vectors`);
Object.entries(FX.guides).forEach(([k, g]) => { inline(g.en, "guide " + k); inline(g.tr, "guide " + k + ".tr"); });
console.log(`${FX.items.length} formulas, ${n} math segments checked, ${FX.items.filter((i) => i.calc).length} calculators`);
if (errs.length) { console.error(errs.join("\n")); process.exit(1); }
