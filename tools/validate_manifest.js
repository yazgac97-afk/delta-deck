#!/usr/bin/env node
// Validates the bundled deck: per-book counts, stable unique IDs, diagram files,
// source references, deep-dive coverage and KaTeX rendering of every math segment.
// Writes docs/validation-report.md and app/data/manifest.json (displayed counts come from it).
// Usage: node tools/validate_manifest.js [--strict]
"use strict";
const fs = require("fs");
const path = require("path");
const ROOT = path.join(__dirname, "..");
const APP = path.join(ROOT, "app");
const strict = process.argv.includes("--strict");

const window = {};
global.window = window;
const html = fs.readFileSync(path.join(APP, "index.html"), "utf8");
const dataFiles = [...html.matchAll(/<script src="(data\/[^"]+\.js)"><\/script>/g)].map((m) => m[1]).filter((f) => !/manifest/.test(f));
for (const f of dataFiles) {
  // eslint-disable-next-line no-eval
  eval(fs.readFileSync(path.join(APP, f), "utf8"));
}
let katex = null;
try { katex = require(path.join(APP, "vendor", "katex", "katex.min.js")); } catch (e) { try { katex = require("katex"); } catch (x) { katex = null; } }

const EXPECTED = { pfe: [840, 23], sot: [353, 16], ben: [172, 10], spot: [83, 13], bou: [248, 22], edx: [53, 7], tal: [268, 31], nefm: [194, 23] };
const errors = [];
const warnings = [];
const books = [];
const seenIds = new Map();
const mathRe = /\\\[([\s\S]+?)\\\]|\\\(([\s\S]+?)\\\)/g;
let mathCount = 0;
const origWarn = console.warn;
const glyphWarn = new Set();
console.warn = (m) => { glyphWarn.add(String(m)); };

function walkStrings(v, fn) {
  if (v == null) return;
  if (typeof v === "string") fn(v);
  else if (Array.isArray(v)) v.forEach((x) => walkStrings(x, fn));
  else if (typeof v === "object") Object.values(v).forEach((x) => walkStrings(x, fn));
}
function checkMath(s, where) {
  if (!katex) return;
  const dec = (x) => x.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&nbsp;/g, " ").replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, "&");
  s = dec(s); // the browser decodes entities before auto-render sees the text
  s.replace(mathRe, (m, disp, inl) => {
    mathCount++;
    try { katex.renderToString(disp || inl, { displayMode: !!disp, throwOnError: true, strict: "ignore" }); }
    catch (e) { errors.push(`KaTeX ${where}: ${String(e.message).slice(0, 140)}`); }
    return m;
  });
  // raw delimiter leftovers (unbalanced)
  const opens = (s.match(/\\\(/g) || []).length, closes = (s.match(/\\\)/g) || []).length;
  if (opens !== closes) errors.push(`Unbalanced \\( \\) in ${where}`);
}

for (const b of window.DD_BOOKS || []) {
  const d = b.data;
  if (!d || !d.chapters) { errors.push(`Book ${b.code}: no data`); continue; }
  const types = {};
  let n = 0, imgs = 0, deep = 0, notes = 0, missingEn = 0;
  const chapters = d.chapters.map((ch) => {
    let chImgs = 0;
    ch.cards.forEach((c) => {
      n++;
      types[c.t] = (types[c.t] || 0) + 1;
      if (!c.id) errors.push(`${b.code} ch${ch.no}: card without id`);
      const key = c.id;
      if (seenIds.has(key)) errors.push(`Duplicate card id ${key} in ${b.code} and ${seenIds.get(key)}`);
      seenIds.set(key, b.code);
      if (!d.types[c.t]) errors.push(`${key}: unknown type ${c.t}`);
      if (!c.q || !(c.q.tr || c.q.en)) errors.push(`${key}: empty question`);
      if (!c.a || !(c.a.tr || c.a.en)) errors.push(`${key}: empty answer`);
      if (c.q && (c.q.en == null || c.a.en == null)) missingEn++;
      if (!c.src || !(c.src.tr || c.src.en)) warnings.push(`${key}: no source page`);
      if (c.img) {
        imgs++; chImgs++;
        if (!fs.existsSync(path.join(APP, "assets", "img", c.img))) errors.push(`${key}: missing image ${c.img}`);
      }
      if (c.d) deep++;
      if (c.ex && (c.ex.tr || c.ex.en)) notes++;
      walkStrings([c.q, c.a, c.ex, c.d], (s) => checkMath(s, key));
    });
    return { no: ch.no, pages: ch.pages || "", title: ch.title, n: ch.cards.length, imgs: chImgs, label: ch.label || null };
  });
  const exp = EXPECTED[b.code];
  if (exp && (exp[0] !== n || exp[1] !== chapters.length)) warnings.push(`${b.code}: expected ${exp[0]} cards / ${exp[1]} sets, found ${n} / ${chapters.length}`);
  books.push({ code: b.code, short: b.short, cite: b.cite, year: b.year, prompt: b.prompt, sub: b.sub, cards: n, sets: chapters.length, diagrams: imgs, deep, notes, missingEn, types, chapters });
}

console.warn = origWarn;
glyphWarn.forEach((m) => warnings.push("KaTeX glyph fallback: " + m));
const tot = books.reduce((a, b) => ({ cards: a.cards + b.cards, sets: a.sets + b.sets, diagrams: a.diagrams + b.diagrams }), { cards: 0, sets: 0, diagrams: 0 });
const manifest = { generated: new Date().toISOString().slice(0, 10), totals: Object.assign({ books: books.length, math: mathCount }, tot), books: books.map((b) => Object.assign({}, b, { chapters: b.chapters.map(({ no, pages, n, imgs }) => ({ no, pages, n, imgs })) })) };
fs.writeFileSync(path.join(APP, "data", "manifest.json"), JSON.stringify(manifest, null, 1));

const L = [];
L.push("# Deck validation report", "", `Generated ${manifest.generated} by \`node tools/validate_manifest.js\`.`, "");
L.push(`Totals: **${books.length} books · ${tot.sets} chapter or book-wide sets · ${tot.cards} cards · ${tot.diagrams} diagrams/graphs** · ${mathCount} math segments checked with KaTeX${katex ? "" : " (KaTeX not found: skipped)"}.`, "");
L.push("Expected from the guide: 8 books, 145 sets, 2,211 cards, 228 diagrams.", "");
L.push("| Book | Cards | Sets | Diagrams | Deep dive | Check notes | EN missing | Expected |", "|---|---:|---:|---:|---:|---:|---:|---|");
books.forEach((b) => {
  const e = EXPECTED[b.code];
  L.push(`| ${b.short} | ${b.cards} | ${b.sets} | ${b.diagrams} | ${b.deep} | ${b.notes} | ${b.missingEn} | ${e ? (e[0] === b.cards && e[1] === b.sets ? "matches" : `expected ${e[0]}/${e[1]}`) : "—"} |`);
});
L.push("", "Chapter numbering kept as in the data: chapter 0 (introductions/prefaces) where present, and the Neftci PFE book-wide set (no. 99).", "");
L.push(`## Errors (${errors.length})`, "", ...(errors.length ? errors.slice(0, 200).map((x) => "- " + x) : ["None."]), "");
L.push(`## Warnings (${warnings.length})`, "", ...(warnings.length ? warnings.slice(0, 200).map((x) => "- " + x) : ["None."]), "");
fs.writeFileSync(path.join(ROOT, "docs", "validation-report.md"), L.join("\n"));
console.log(`books ${books.length} sets ${tot.sets} cards ${tot.cards} diagrams ${tot.diagrams} math ${mathCount} errors ${errors.length} warnings ${warnings.length}`);
if (errors.length) console.log(errors.slice(0, 10).join("\n"));
if (strict && errors.length) process.exit(1);
