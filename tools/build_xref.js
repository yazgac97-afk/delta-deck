// Builds app/data/xref.js: for every card, the cards in the OTHER books that treat the same topic.
// Offline and deterministic: a link is kept only when the two
// cards share a specific finance concept from tools/concepts.js (word overlap only breaks ties). Usage: node tools/build_xref.js [--report [seed]]
"use strict";
const fs = require("fs"), path = require("path");
const ROOT = path.join(__dirname, "..");
global.window = {};
const D = path.join(ROOT, "app", "data");
require(path.join(D, "cards.js")); require(path.join(D, "books.js"));
for (const c of ["sot", "ben", "spot", "bou", "edx", "tal", "nefm"]) require(path.join(D, c + ".js"));
const BOOKS = window.DD_BOOKS;

const STOP = new Set(("a an the and or but if then than that this these those is are was were be been being of to in on at by for with from as " +
  "it its into over under about between through during per via vs not no nor so such can could may might must should would will shall do does did " +
  "done have has had having which who whom whose what when where why how all any both each few more most other some same own only very just also " +
  "one two three first second new use used using uses make makes made get gets give gives given take takes see e g i ie eg etc book chapter page " +
  "fig figure table example examples case cases way ways thing things value values term terms point points time times part parts number numbers " +
  "called means mean meaning say says said like well much many even still because while here there their they them we our you your he she his her " +
  "up down out off again further once").split(/\s+/));
const strip = (h) => String(h || "")
  .replace(/<[^>]+>/g, " ")
  .replace(/\\\(|\\\)|\\\[|\\\]/g, " ")
  .replace(/\\(frac|sqrt|left|right|mathrm|text|operatorname|mathbb|cdot|times|quad|,|;|!)/g, " ")
  .replace(/\\([A-Za-z]+)/g, " $1 ")
  .replace(/&[a-z]+;/g, " ");
const stem = (w) => w.replace(/(ies)$/, "y").replace(/(?<=[a-z]{3})(es|s)$/, "").replace(/(?<=[a-z]{4})(ing|ed)$/, "");
function terms(card) {
  const txt = (strip(card.q.en) + " . " + strip(card.a.en)).toLowerCase();
  const words = txt.split(/[^a-z0-9-]+/).filter((w) => w.length > 2 && !STOP.has(w) && !/^\d+$/.test(w)).map(stem);
  const out = new Map();
  const add = (t, w) => out.set(t, (out.get(t) || 0) + w);
  words.forEach((w, i) => { add(w, 1); if (i && words[i - 1] !== w) add(words[i - 1] + " " + w, 1.6); });
  return out;
}
// 1) concepts per card: question counts double, so a concept named in the question is the card's topic
const CONCEPTS = require("./concepts.js").map(([id, en, tr, re]) => ({ id, en, tr, re: new RegExp(re, "g") }));
const norm = (h) => strip(h).toLowerCase().replace(/[-–—]/g, " ").replace(/\s+/g, " ");
const docs = [];
for (const b of BOOKS) for (const ch of b.data.chapters) for (const c of ch.cards) {
  const q = norm(c.q.en), a = norm(c.a.en); const cw = new Map();
  CONCEPTS.forEach((k) => { const nq = (q.match(k.re) || []).length, na = (a.match(k.re) || []).length; if (nq + na) cw.set(k.id, 2 * Math.min(nq, 2) + Math.min(na, 3)); });
  docs.push({ bk: b.code, ch: ch.no, id: c.id, cw, t: terms(c) });
}
const N = docs.length;
const cdf = new Map(); docs.forEach((d) => d.cw.forEach((_, k) => cdf.set(k, (cdf.get(k) || 0) + 1)));
const cidf = new Map(); cdf.forEach((n, k) => cidf.set(k, Math.log(N / n)));
// word vectors only break ties between cards sharing the same concepts
const df = new Map(); docs.forEach((d) => d.t.forEach((_, k) => df.set(k, (df.get(k) || 0) + 1)));
const idf = new Map(); df.forEach((n, k) => { if (n >= 2 && n <= N * 0.15) idf.set(k, Math.log(N / n)); });
docs.forEach((d) => { const v = new Map(); let nrm = 0; d.t.forEach((tf, k) => { const w = idf.get(k); if (!w) return; const x = (1 + Math.log(tf)) * w; v.set(k, x); nrm += x * x; }); nrm = Math.sqrt(nrm) || 1; v.forEach((x, k) => v.set(k, x / nrm)); d.v = v; });
const cos = (a, b) => { let s = 0; const [x, y] = a.v.size < b.v.size ? [a, b] : [b, a]; x.v.forEach((w, k) => { const z = y.v.get(k); if (z) s += w * z; }); return s; };
// 2) candidates share at least one concept, in a different book
const inv = new Map(); docs.forEach((d, i) => d.cw.forEach((_, k) => { if (!inv.has(k)) inv.set(k, []); inv.get(k).push(i); }));
const MAXDF = 200; // concepts on more cards than this are too broad to link on their own
// common concepts add to a link's score but never make a link by themselves
const BROAD = new Set(["dividends", "transaction-costs", "theta", "gamma", "vega", "implied-vol", "correlation", "leverage", "liquidity", "behavioural", "edge-ev", "taylor", "pde-general", "moneyness", "intrinsic-time", "payoff-diag", "black-scholes", "lognormal", "static-rep", "cashflow-eng", "market-making", "jumps", "delta-hedge", "libor-ois", "boundaries"]);
const PER = 4, MIN = 10;
const out = {}; let links = 0;
docs.forEach((d, i) => {
  const acc = new Map();
  d.cw.forEach((wa, k) => { if (cdf.get(k) > MAXDF * 1.6) return; inv.get(k).forEach((j) => { const o = docs[j]; if (o.bk === d.bk) return; const wb = o.cw.get(k); const e = acc.get(j) || { s: 0, ks: [] }; e.s += Math.min(wa, wb) * cidf.get(k); e.ks.push(k); acc.set(j, e); }); });
  const cand = [];
  acc.forEach((e, j) => {
    const strong = e.ks.some((k) => !BROAD.has(k) && cdf.get(k) <= MAXDF && Math.min(d.cw.get(k), docs[j].cw.get(k)) >= 2); // a topic, not a passing word
    if (!strong) return;
    const c = cos(d, docs[j]); const score = e.s + 6 * c;
    if (score >= MIN) cand.push([j, score, e.ks.sort((a, b) => cidf.get(b) - cidf.get(a))]);
  });
  cand.sort((a, b) => b[1] - a[1]);
  const picked = []; const perBk = new Map();
  for (const [j, sc, ks] of cand) { const o = docs[j]; if ((perBk.get(o.bk) || 0) >= 2) continue; perBk.set(o.bk, (perBk.get(o.bk) || 0) + 1); picked.push([o.bk, o.id, Math.round(sc * 10) / 10, ks.slice(0, 3)]); if (picked.length >= PER) break; }
  if (picked.length) { out[d.bk + ":" + d.id] = picked; links += picked.length; }
});
// concept groups follow the "// group" comments in tools/concepts.js
const GROUP_TR = { "forwards, futures, carry": "forward, vadeli, taşıma", rates: "faiz", credit: "kredi", "options basics": "opsiyon temelleri", "pricing models": "fiyatlama modelleri", "greeks and hedging": "greekler ve hedge", volatility: "volatilite", strategies: "stratejiler", "exotics and structured": "egzotik ve yapılandırılmış", "risk and trading practice": "risk ve işlem pratiği" };
const groupOf = {}; { let g = ""; fs.readFileSync(path.join(__dirname, "concepts.js"), "utf8").split("\n").forEach((ln) => { const m = ln.match(/^\s*\/\/ (.+)$/); if (m && GROUP_TR[m[1].trim()] !== undefined) g = m[1].trim(); const e = ln.match(/^\s*\["([a-z0-9-]+)",/); if (e) groupOf[e[1]] = g; }); }
const CMAP = {}; CONCEPTS.forEach((k) => (CMAP[k.id] = [k.en, k.tr, groupOf[k.id] || "", GROUP_TR[groupOf[k.id]] || ""]));
// concept pages: every card that is about a concept (named in its question, or several times in its answer), strongest first
const CCARDS = {};
docs.forEach((d) => d.cw.forEach((w, k) => { if (w >= 2) (CCARDS[k] = CCARDS[k] || []).push([d.bk, d.id, w]); }));
Object.values(CCARDS).forEach((l) => l.sort((a, b) => b[2] - a[2] || (a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0)));
const CC = {}; Object.keys(CCARDS).forEach((k) => { if (new Set(CCARDS[k].map((x) => x[0])).size >= 2) CC[k] = CCARDS[k].map((x) => x[0] + ":" + x[1]); });
const file = path.join(D, "xref.js");
fs.writeFileSync(file, "// generated by tools/build_xref.js — cards in other books on the same topic: [book, cardId, score, sharedConceptIds]\nwindow.DD_XREF = " + JSON.stringify(out) + ";\nwindow.DD_CONCEPTS = " + JSON.stringify(CMAP) + ";\nwindow.DD_CONCEPT_CARDS = " + JSON.stringify(CC) + ";\n");
const withLinks = Object.keys(out).length;
console.log(`xref: ${N} cards, ${withLinks} with links to other books (${Math.round(100 * withLinks / N)}%), ${links} links, ${(fs.statSync(file).size / 1024).toFixed(0)} KB`);
if (process.argv.includes("--report")) {
  const byId = {}; for (const b of BOOKS) for (const ch of b.data.chapters) for (const c of ch.cards) byId[b.code + ":" + c.id] = c;
  const keys = Object.keys(out); let seed = Number(process.argv[process.argv.indexOf("--report") + 1]) || 7; const rnd = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
  for (let k = 0; k < 25; k++) {
    const key = keys[Math.floor(rnd() * keys.length)]; const a = byId[key];
    console.log("\n■ " + key + "  " + strip(a.q.en).replace(/\s+/g, " ").slice(0, 110));
    out[key].forEach(([bk, id, s, sh]) => console.log(`   → ${bk}:${id} (${s}) [${sh.map((k) => CMAP[k][0]).join(", ")}]  ${strip(byId[bk + ":" + id].q.en).replace(/\s+/g, " ").slice(0, 100)}`));
  }
}
