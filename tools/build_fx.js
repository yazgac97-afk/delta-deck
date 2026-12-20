#!/usr/bin/env node
// Builds app/data/fx.js (Dirty Formulas catalog) from tools/fx_src/*.fx.
// Source format (one field per line, blank lines and # comments ignored):
//   @ id | book | chapter | pages | card ids (comma) | asset | purpose | dirty|exact
//   n: English name            n.tr: Turkish name
//   f: main formula (LaTeX)    fx: exact counterpart of a dirty approximation (LaTeX, optional)
//   v: symbol :: English meaning :: Turkish meaning      (repeatable)
//   w/u/i/h/e/r/x (+ .tr): what it shows / what it's for / intuition / how to use (steps split by " | ")
//                          / worked example ("[book] " prefix = the book's own numbers) / real-life example / limits
//   calc: inputs => outputs   (see app/fxcalc.js)
//   also: book | chapter | pages | card ids   — the same formula in another book (repeatable)
//   cmp: input ;; min ;; max ;; dirty output # ;; exact output # ;; note EN | note TR   — dirty vs exact chart (outputs 1-based)
// Guides: tools/fx_src/_guides.fx with "## asset.purpose" headings followed by "en:" and "tr:" lines.
"use strict";
const fs = require("fs");
const path = require("path");
const SRC = path.join(__dirname, "fx_src");
const OUT = path.join(__dirname, "..", "app", "data", "fx.js");
const TAX = JSON.parse(fs.readFileSync(path.join(SRC, "_taxonomy.json"), "utf8"));
const PAIR = ["n", "w", "u", "i", "h", "e", "r", "x"];

function parseItems(file) {
  const items = [];
  let cur = null;
  const lines = fs.readFileSync(file, "utf8").split(/\r?\n/);
  lines.forEach((raw, ln) => {
    const line = raw.trim();
    if (!line || line.startsWith("#")) return;
    const where = `${path.basename(file)}:${ln + 1}`;
    if (line.startsWith("@")) {
      const p = line.slice(1).split("|").map((s) => s.trim());
      if (p.length !== 8) throw new Error(`${where}: header needs 8 fields`);
      cur = { id: p[0], b: p[1], ch: Number(p[2]), pg: p[3], cards: p[4] ? p[4].split(",").map((s) => s.trim()).filter(Boolean) : [], a: p[5], p: p[6], k: p[7], v: [], _where: where };
      items.push(cur);
      return;
    }
    if (!cur) throw new Error(`${where}: field before header`);
    const m = line.match(/^([a-z]+)(\.tr)?:\s?(.*)$/);
    if (!m) throw new Error(`${where}: cannot parse "${line.slice(0, 60)}"`);
    const [, key, tr, val] = m;
    if (key === "v") { const s = val.split("::").map((x) => x.trim()); if (s.length !== 3) throw new Error(`${where}: v needs 3 parts`); cur.v.push(s); return; }
    if (key === "f" || key === "fx" || key === "calc") { cur[key] = val; return; }
    if (key === "cmp") { const s = val.split(";;").map((x) => x.trim()); if (s.length !== 6) throw new Error(`${where}: cmp needs 6 parts`); const nt = s[5].split("|").map((x) => x.trim()); cur.cmp = { x: s[0], lo: Number(s[1]), hi: Number(s[2]), d: Number(s[3]), e: Number(s[4]), note: { en: nt[0], tr: nt[1] || nt[0] } }; return; }
    if (key === "also") { const s = val.split("|").map((x) => x.trim()); if (s.length !== 4) throw new Error(`${where}: also needs book|ch|pages|cards`); (cur.also = cur.also || []).push({ b: s[0], ch: Number(s[1]), pg: s[2], cards: s[3].split(",").map((x) => x.trim()).filter(Boolean) }); return; }
    if (!PAIR.includes(key)) throw new Error(`${where}: unknown key ${key}`);
    cur[key] = cur[key] || {};
    cur[key][tr ? "tr" : "en"] = val;
  });
  return items;
}

function parseGuides(file) {
  const g = {};
  let cur = null;
  if (!fs.existsSync(file)) return g;
  fs.readFileSync(file, "utf8").split(/\r?\n/).forEach((raw) => {
    const line = raw.trim();
    if (!line || line.startsWith("#") && !line.startsWith("##")) return;
    if (line.startsWith("##")) { cur = line.slice(2).trim(); g[cur] = { en: [], tr: [] }; return; }
    const m = line.match(/^(en|tr):\s?(.*)$/);
    if (m && cur) g[cur][m[1]].push(m[2]);
  });
  Object.keys(g).forEach((k) => { g[k].en = g[k].en.join("\n"); g[k].tr = g[k].tr.join("\n"); });
  return g;
}

function main() {
  const files = fs.readdirSync(SRC).filter((f) => f.endsWith(".fx") && !f.startsWith("_")).sort();
  const items = [];
  files.forEach((f) => items.push(...parseItems(path.join(SRC, f))));
  const guides = {};
  fs.readdirSync(SRC).filter((f) => /^_guides.*\.fx$/.test(f)).sort().forEach((f) => { const g = parseGuides(path.join(SRC, f)); Object.keys(g).forEach((k) => { if (guides[k]) throw new Error(`${f}: duplicate guide ${k}`); guides[k] = g[k]; }); });
  const errs = [];
  // overlays: tools/fx_src/deep/*.fx with "@@ id" blocks; each field given replaces the entry's field (deeper text)
  const DEEP = path.join(SRC, "deep");
  if (fs.existsSync(DEEP)) fs.readdirSync(DEEP).filter((f) => f.endsWith(".fx")).sort().forEach((f) => {
    let cur = null;
    fs.readFileSync(path.join(DEEP, f), "utf8").split(/\r?\n/).forEach((raw, ln) => {
      const line = raw.trim(); const where = `deep/${f}:${ln + 1}`;
      if (!line || line.startsWith("#")) return;
      if (line.startsWith("@@")) { const id = line.slice(2).trim(); cur = items.find((x) => x.id === id); if (!cur) errs.push(`${where}: unknown id ${id}`); if (cur) cur._deep = (cur._deep || 0) + 1; return; }
      const m = line.match(/^([a-z]+)(\.tr)?:\s?(.*)$/);
      if (!m || !cur) { errs.push(`${where}: cannot parse`); return; }
      const [, key, tr, val] = m;
      if (!PAIR.includes(key)) { errs.push(`${where}: overlay key ${key} not allowed`); return; }
      cur[key] = Object.assign({}, cur[key] || {}); cur[key][tr ? "tr" : "en"] = val;
    });
  });
  const seen = new Set();
  items.forEach((it) => {
    if (seen.has(it.id)) errs.push(`${it._where}: duplicate id ${it.id}`); seen.add(it.id);
    if (!TAX.assets[it.a]) errs.push(`${it._where}: unknown asset ${it.a}`);
    if (!TAX.purposes[it.p]) errs.push(`${it._where}: unknown purpose ${it.p}`);
    if (!["dirty", "exact"].includes(it.k)) errs.push(`${it._where}: kind must be dirty|exact`);
    if (!it.f) errs.push(`${it._where}: missing formula`);
    ["n", "w", "u", "i", "h"].forEach((k) => { if (!it[k] || !it[k].en || !it[k].tr) errs.push(`${it._where}: ${it.id} missing ${k} en/tr`); });
    ["e", "r", "x"].forEach((k) => { if (it[k] && (!it[k].en || !it[k].tr)) errs.push(`${it._where}: ${it.id} ${k} needs both en and tr`); });
    if (it.k === "dirty" && !it.x) errs.push(`${it._where}: ${it.id} dirty approximation needs limits (x)`);
    delete it._where; delete it._deep;
  });
  // calculator input domains (audit A-06)
  const FXCalc = require(path.join(__dirname, "..", "app", "fxcalc.js"));
  const domFile = path.join(SRC, "_domains.fx");
  const doms = {};
  if (fs.existsSync(domFile)) fs.readFileSync(domFile, "utf8").split(/\r?\n/).forEach((raw, ln) => {
    const line = raw.trim(); const where = `_domains.fx:${ln + 1}`;
    if (!line || line.startsWith("#")) return;
    let mo = line.match(/^([A-Za-z0-9-]+)\s+out(\d+)\s+::\s+(.+?)\s+\|\s+(.+)$/);
    if (mo) { const d = doms[mo[1]] || (doms[mo[1]] = { in: {}, req: [] }); (d.out || (d.out = {}))[mo[2]] = { en: mo[3], tr: mo[4] }; return; }
    let m = line.match(/^([A-Za-z0-9-]+)\s+req(>=|>)\s+(.+?)\s+::\s+(.+?)\s+\|\s+(.+)$/);
    if (m) { const d = doms[m[1]] || (doms[m[1]] = { in: {}, req: [] }); try { FXCalc.parse(m[3]); } catch (e) { errs.push(`${where}: ${e.message}`); return; } d.req.push({ src: m[3], ge: m[2] === ">=", en: m[4], tr: m[5] }); return; }
    m = line.match(/^([A-Za-z0-9-]+)\.([A-Za-z_][A-Za-z0-9_]*)\s+(.+)$/);
    if (!m) { errs.push(`${where}: cannot parse`); return; }
    const d = doms[m[1]] || (doms[m[1]] = { in: {}, req: [] });
    if (d.in[m[2]]) errs.push(`${where}: duplicate domain ${m[1]}.${m[2]}`);
    try { d.in[m[2]] = FXCalc.parseInterval(m[3]); } catch (e) { errs.push(`${where}: ${e.message}`); }
  });
  items.forEach((it) => {
    if (!it.calc) { if (doms[it.id]) errs.push(`_domains.fx: ${it.id} has no calculator`); return; }
    let sp; try { sp = FXCalc.parseSpec(it.calc); } catch (e) { errs.push(`${it.id}: calc ${e.message}`); return; }
    const d = doms[it.id];
    if (!d) { errs.push(`_domains.fx: no domains for calculator ${it.id}`); return; }
    const ids = sp.inputs.map((i) => i.id);
    ids.forEach((i) => { if (!d.in[i]) errs.push(`_domains.fx: missing ${it.id}.${i}`); });
    Object.keys(d.in).forEach((i) => { if (!ids.includes(i)) errs.push(`_domains.fx: ${it.id}.${i} is not an input`); });
    const chk = FXCalc.validate(sp, d, {});
    if (!chk.ok) errs.push(`${it.id}: defaults violate the domain: ${JSON.stringify(chk.bad.concat(chk.req)).slice(0, 200)}`);
    if (d.out) Object.keys(d.out).forEach((k) => { if (!sp.outputs[k - 1]) errs.push(`_domains.fx: ${it.id} has no output ${k}`); });
    it.dom = { in: d.in, req: d.req.map((r) => ({ src: r.src, ge: r.ge, en: r.en, tr: r.tr })), out: d.out || {} };
  });
  // JSON has no Infinity: domains keep ±1e308 and the loader maps them back
  items.forEach((it) => { if (it.dom) Object.values(it.dom.in).forEach((d) => { if (d.lo === -Infinity) d.lo = -1e308; if (d.hi === Infinity) d.hi = 1e308; }); });
  const ids = new Set(items.map((x) => x.id));
  Object.keys(guides).forEach((k) => { const [a, p] = k.split("."); if (!TAX.assets[a] || (p !== "_" && !TAX.purposes[p])) errs.push(`guide ${k}: unknown asset/purpose`);
    [guides[k].en, guides[k].tr].forEach((t) => (t.match(/\[\[([a-z0-9-]+)\]\]/g) || []).forEach((m) => { if (!ids.has(m.slice(2, -2))) errs.push(`guide ${k}: unknown link ${m}`); })); if (!guides[k].en || !guides[k].tr) errs.push(`guide ${k}: needs en and tr`); });
  if (errs.length) { console.error(errs.join("\n")); process.exit(1); }
  const out = { version: 1, assets: TAX.assets, purposes: TAX.purposes, kinds: TAX.kinds, guides, items };
  fs.writeFileSync(OUT, "// Generated by tools/build_fx.js from tools/fx_src — do not edit by hand.\nwindow.DD_FX = " + JSON.stringify(out) + ";\n");
  const by = {}; items.forEach((it) => { by[it.b] = (by[it.b] || 0) + 1; });
  console.log(`fx.js: ${items.length} formulas, ${Object.keys(guides).length} guides`, by);
}
main();
