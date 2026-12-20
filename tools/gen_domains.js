#!/usr/bin/env node
/* One-off helper (kept for transparency): proposes an input domain for every calculator input from its
   label, writing tools/fx_src/_domains.fx. The generated file is then reviewed and edited by hand;
   build_fx.js reads it and refuses to build if any calculator input has no domain.
   Usage: node tools/gen_domains.js > tools/fx_src/_domains.fx   (only for inputs not yet listed) */
"use strict";
const fs = require("fs"), path = require("path");
global.window = {};
require(path.join(__dirname, "..", "app", "data", "fx.js"));
const C = require(path.join(__dirname, "..", "app", "fxcalc.js"));
const existing = new Set();
const file = path.join(__dirname, "fx_src", "_domains.fx");
if (fs.existsSync(file)) fs.readFileSync(file, "utf8").split("\n").forEach((l) => { const m = l.match(/^([\w-]+\.\w+)\s/); if (m) existing.add(m[1]); });

function propose(id, lab, def) {
  const L = lab.toLowerCase();
  const has = (...w) => w.some((x) => L.includes(x));
  if (has("correlation", "korelasyon") || /^rho\d?$/.test(id)) return ["[-1, 1]", ""];
  if (has("recovery")) return ["[0, 100)", "%"];
  if (has("probability", "prob.", "win rate", "hit rate")) return [L.includes("%") ? "[0, 100]" : "[0, 1]", L.includes("%") ? "%" : ""];
  if (has("vol", "σ", "sigma") && !has("volume", "vol of vol", "vol-of-vol", "skew", "change", "shift", "points per", "slope")) return ["(0, 1000]", L.includes("%") || L.includes("pt") ? "%" : ""];
  if (has("vol of vol", "vol-of-vol")) return ["[0, 1000]", "%"];
  if (has("days")) return ["[0, 36500]", "d"];
  if (has("years", "year", "expiry", "maturity", "(y)", "horizon", "time to")) return ["(0, 100]", "y"];
  if (has("number of", "count", "members", "contracts", "paths", "steps", "trials", "periods", "observations", "(integer)", "n ") || /^(n|N_?\w*|k|m)$/.test(id) && Number.isInteger(def) && def < 10000 && def >= 1)
    return ["[1, 100000] int", ""];
  if (has("spot", "strike", "price", "forward") && !has("rate", "%", "points", "change", "spread")) return ["(0, 1e12]", ""];
  if (has("notional", "nominal", "capital", "wealth", "amount", "vega")) return ["[0, 1e15]", ""];
  if (has("rate", "yield", "faiz", "coupon", "dividend", "carry", "repo", "inflation") && L.includes("%")) return ["[-99, 1000]", "%"];
  if (has("(bp)", " bp")) return ["[-1e5, 1e5]", "bp"];
  if (has("weight", "fraction", "share of")) return ["[0, 1]", ""];
  if (has("discount factor", "df ")) return ["(0, 1.5]", ""];
  if (def > 0 && !L.includes("change") && !L.includes("move")) return ["(-1e15, 1e15)", ""];
  return ["(-1e15, 1e15)", ""];
}
const out = [];
for (const it of window.DD_FX.items.filter((x) => x.calc)) {
  const sp = C.parseSpec(it.calc);
  sp.inputs.forEach((i) => {
    const key = it.id + "." + i.id; if (existing.has(key)) return;
    const [dom, unit] = propose(i.id, i.en, i.def);
    out.push(`${key.padEnd(28)} ${dom.padEnd(20)} ${unit ? "unit=" + unit + " " : ""}# ${i.en} (default ${i.def})`);
  });
}
process.stdout.write(out.join("\n") + "\n");
