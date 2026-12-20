// Static check for the bug class found in 1.4.0 work: a Turkish string pasted into the English
// dictionary (or the reverse), or a key missing from one language. Scans each `en: {` / `tr: {`
// object literal in the app's script files and compares their key sets.
"use strict";
const fs = require("fs"), path = require("path");
const dir = path.join(__dirname, "..", "app");
let bad = 0; const seen = [];
function objAt(src, i) { // i points at "{"; returns the literal text, skipping strings
  let d = 0, q = null;
  for (let j = i; j < src.length; j++) {
    const c = src[j];
    if (q) { if (c === "\\") j++; else if (c === q) q = null; continue; }
    if (c === '"' || c === "'" || c === "`") q = c;
    else if (c === "{") d++;
    else if (c === "}" && --d === 0) return src.slice(i, j + 1);
  }
  return "";
}
function keys(lit) { // top-level keys only
  const out = []; let d = 0, q = null, tok = "";
  for (let j = 0; j < lit.length; j++) {
    const c = lit[j];
    if (q) { if (c === "\\") j++; else if (c === q) q = null; continue; }
    if (c === '"' || c === "'" || c === "`") { q = c; continue; }
    if (c === "{" || c === "[" || c === "(") { d++; tok = ""; continue; }
    if (c === "}" || c === "]" || c === ")") { d--; tok = ""; continue; }
    if (d === 1 && c === ":" && /^[A-Za-z_$][\w$]*$/.test(tok.trim())) { out.push(tok.trim()); tok = ""; continue; }
    if (d === 1 && c === ",") { tok = ""; continue; }
    if (d === 1) tok += c;
  }
  return out;
}
const TR = /[çğışöüÇĞİŞÖÜ]/;
for (const f of fs.readdirSync(dir).filter((x) => x.endsWith(".js"))) {
  const src = fs.readFileSync(path.join(dir, f), "utf8");
  const re = /\ben\s*:\s*\{/g; let m;
  while ((m = re.exec(src))) {
    const en = objAt(src, m.index + m[0].length - 1); if (!en) continue;
    const after = src.slice(m.index + m[0].length - 1 + en.length);
    const tm = /^\s*,\s*tr\s*:\s*\{/.exec(after); if (!tm) continue;
    const tr = objAt(after, tm[0].length - 1);
    const ek = keys(en), tk = keys(tr);
    const dup = (a) => a.filter((k, i) => a.indexOf(k) !== i);
    const de = dup(ek), dt = dup(tk);
    const onlyE = ek.filter((k) => !tk.includes(k)), onlyT = tk.filter((k) => !ek.includes(k));
    if (ek.length < 5) continue; // small inline {en,tr} pairs are not dictionaries
    seen.push(`${f}(${ek.length})`);
    const line = src.slice(0, m.index).split("\n").length;
    // values in the English dictionary written in Turkish
    const trInEn = ek.filter((k) => { const r = new RegExp("\\b" + k + '\\s*:\\s*"([^"]*)"').exec(en); return r && TR.test(r[1]); });
    for (const [label, list] of [["duplicate key in en", de], ["duplicate key in tr", dt], ["missing in tr", onlyE], ["missing in en", onlyT], ["Turkish text in en", trInEn]])
      if (list.length) { bad++; console.log(`${f}:${line} ${label}: ${[...new Set(list)].join(", ")}`); }
  }
}
if (bad) { console.log(`${bad} problem(s)`); process.exit(1); }
console.log(`i18n: ${seen.length} dictionaries consistent — ${seen.join(", ")}`);
