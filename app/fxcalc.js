/* Delta Deck — tiny, safe expression evaluator for the Dirty Formulas calculators.
   No eval/new Function (the app's CSP forbids them). Grammar: numbers, variables, + - * / ^, unary minus,
   parentheses and the functions below. Calculator spec (from tools/fx_src):
     name=default "English label|Turkish label"; ... => "English|Turkish" = expression ; ...           */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.FXCalc = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";
  function ncdf(x) {
    // Hart (1968) double-precision algorithm 5666 (|error| ≈ 1e-14); 1.3.0 used Abramowitz–Stegun 7.1.26
    // (|error| < 1.5e-7), which left ~2e-5 absolute error on a 100-spot option price.
    const z = Math.abs(x); let c;
    if (z > 37) c = 0;
    else {
      const e = Math.exp(-z * z / 2);
      if (z < 7.07106781186547) {
        let b = 3.52624965998911e-02 * z + 0.700383064443688; b = b * z + 6.37396220353165; b = b * z + 33.912866078383; b = b * z + 112.079291497871; b = b * z + 221.213596169931; b = b * z + 220.206867912376; c = e * b;
        b = 8.83883476483184e-02 * z + 1.75566716318264; b = b * z + 16.064177579207; b = b * z + 86.7807322029461; b = b * z + 296.564248779674; b = b * z + 637.333633378831; b = b * z + 793.826512519948; b = b * z + 440.413735824752; c = c / b;
      } else { let b = z + 0.65; b = z + 4 / b; b = z + 3 / b; b = z + 2 / b; b = z + 1 / b; c = e / b / 2.506628274631; }
    }
    return x > 0 ? 1 - c : c;
  }
  function ninv(p) {
    // Acklam's rational approximation of the inverse normal CDF (relative error < 1.2e-9)
    if (!(p > 0 && p < 1)) return NaN;
    const a = [-39.69683028665376, 220.9460984245205, -275.9285104469687, 138.357751867269, -30.66479806614716, 2.506628277459239];
    const b = [-54.47609879822406, 161.5858368580409, -155.6989798598866, 66.80131188771972, -13.28068155288572];
    const c = [-0.007784894002430293, -0.3223964580411365, -2.400758277161838, -2.549732539343734, 4.374664141464968, 2.938163982698783];
    const d = [0.007784695709041462, 0.3224671290700398, 2.445134137142996, 3.754408661907416];
    const pl = 0.02425;
    if (p < pl) { const q = Math.sqrt(-2 * Math.log(p)); return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
    if (p > 1 - pl) { const q = Math.sqrt(-2 * Math.log(1 - p)); return -(((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
    const q = p - 0.5, r = q * q;
    return (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q / (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1);
  }
  // log-gamma (Lanczos, g = 7) for exact small-sample formulas
  function lgamma(x) {
    const g = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313, -176.61502916214059, 12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7];
    if (x < 0.5) return Math.log(Math.PI / Math.abs(Math.sin(Math.PI * x))) - lgamma(1 - x);
    x -= 1; let a = g[0]; const t = x + 7.5;
    for (let i = 1; i < 9; i++) a += g[i] / (x + i);
    return 0.5 * Math.log(2 * Math.PI) + (x + 0.5) * Math.log(t) - t + Math.log(a);
  }
  const npdf = (x) => Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI);
  const FN = {
    sqrt: Math.sqrt, ln: Math.log, log: Math.log, exp: Math.exp, abs: Math.abs, min: Math.min, max: Math.max, pow: Math.pow,
    N: ncdf, n: npdf, Ninv: ninv, floor: Math.floor, round: Math.round, asin: Math.asin, fact: (n) => { n = Math.round(n); if (n < 0 || n > 170) return NaN; let f = 1; for (let i = 2; i <= n; i++) f *= i; return f; }, acos: Math.acos, atan: Math.atan, sin: Math.sin, cos: Math.cos, lgamma,
  };
  const CONST = { pi: Math.PI, e: Math.E };

  function tokenize(s) {
    const out = []; let i = 0;
    while (i < s.length) {
      const c = s[i];
      if (/\s/.test(c)) { i++; continue; }
      if (/[0-9.]/.test(c)) { const m = s.slice(i).match(/^(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?/); if (!m) throw new Error("Bad number"); out.push({ t: "num", v: parseFloat(m[0]) }); i += m[0].length; continue; }
      if (/[A-Za-z_]/.test(c)) { let j = i; while (j < s.length && /[A-Za-z0-9_]/.test(s[j])) j++; out.push({ t: "id", v: s.slice(i, j) }); i = j; continue; }
      if ("+-*/^(),".includes(c)) { out.push({ t: c }); i++; continue; }
      throw new Error("Unexpected character " + c);
    }
    return out;
  }
  function parse(src) {
    const tk = tokenize(src); let p = 0;
    const peek = () => tk[p], take = (t) => { const x = tk[p]; if (!x || (t && x.t !== t)) throw new Error("Expected " + t); p++; return x; };
    function expr() { let a = term(); while (peek() && (peek().t === "+" || peek().t === "-")) { const op = take().t; a = { op, a, b: term() }; } return a; }
    function term() { let a = unary(); while (peek() && (peek().t === "*" || peek().t === "/")) { const op = take().t; a = { op, a, b: unary() }; } return a; }
    function unary() { if (peek() && peek().t === "-") { take(); return { op: "neg", a: unary() }; } if (peek() && peek().t === "+") { take(); return unary(); } return power(); }
    function power() { const a = atom(); if (peek() && peek().t === "^") { take(); return { op: "^", a, b: unary() }; } return a; }
    function atom() {
      const x = take();
      if (x.t === "num") return { num: x.v };
      if (x.t === "(") { const e = expr(); take(")"); return e; }
      if (x.t === "id") {
        if (peek() && peek().t === "(") {
          take("("); const args = [];
          if (peek() && peek().t !== ")") { args.push(expr()); while (peek() && peek().t === ",") { take(","); args.push(expr()); } }
          take(")");
          if (!FN[x.v]) throw new Error("Unknown function " + x.v);
          return { fn: x.v, args };
        }
        return { id: x.v };
      }
      throw new Error("Unexpected token");
    }
    const e = expr(); if (p !== tk.length) throw new Error("Trailing input"); return e;
  }
  function evaluate(node, vars) {
    if ("num" in node) return node.num;
    if ("id" in node) { if (vars && node.id in vars) return Number(vars[node.id]); if (node.id in CONST) return CONST[node.id]; throw new Error("Unknown variable " + node.id); }
    if (node.fn) return FN[node.fn].apply(null, node.args.map((a) => evaluate(a, vars)));
    const a = evaluate(node.a, vars);
    if (node.op === "neg") return -a;
    const b = evaluate(node.b, vars);
    switch (node.op) { case "+": return a + b; case "-": return a - b; case "*": return a * b; case "/": return a / b; case "^": return Math.pow(a, b); }
    throw new Error("Bad node");
  }
  // "S=3000 \"Spot|Spot\"; v=20 \"Vol %|Vol %\" => \"ATM|ATM\" = 0.4*v/100*S"
  function parseSpec(spec) {
    const [lhs, rhs] = String(spec).split("=>");
    if (!rhs) throw new Error("Spec needs =>");
    const inputs = lhs.split(";").map((s) => s.trim()).filter(Boolean).map((s) => {
      const m = s.match(/^([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(-?[0-9.eE+-]+)\s*"([^"|]*)\|([^"]*)"$/);
      if (!m) throw new Error("Bad input: " + s);
      return { id: m[1], def: parseFloat(m[2]), en: m[3], tr: m[4] };
    });
    // outputs may reference earlier outputs by name: "Label|Etiket" name = expr
    const outputs = rhs.split(";").map((s) => s.trim()).filter(Boolean).map((s) => {
      const m = s.match(/^"([^"|]*)\|([^"]*)"\s*(?:([A-Za-z_][A-Za-z0-9_]*)\s*)?=\s*(.+)$/);
      if (!m) throw new Error("Bad output: " + s);
      return { en: m[1], tr: m[2], id: m[3] || null, src: m[4], ast: parse(m[4]) };
    });
    return { inputs, outputs };
  }
  function run(spec, vals) {
    const sp = typeof spec === "string" ? parseSpec(spec) : spec;
    const v = {}; sp.inputs.forEach((i) => (v[i.id] = vals && vals[i.id] !== undefined && vals[i.id] !== "" ? Number(vals[i.id]) : i.def));
    return sp.outputs.map((o) => { let r; try { r = evaluate(o.ast, v); } catch (e) { r = NaN; } if (o.id) v[o.id] = r; return { en: o.en, tr: o.tr, value: r }; });
  }
  // ---------- domains (audit A-06) ----------
  // dom: {in: {id: {lo, hi, loIn, hiIn, int}}, req: [{src, ast, ge, en, tr}]} — from tools/fx_src/_domains.fx
  function parseInterval(s) {
    const m = String(s).trim().match(/^([\[(])\s*([^,]+)\s*,\s*([^\])]+)\s*([\])])\s*(int)?$/);
    if (!m) throw new Error("Bad interval " + s);
    const num = (x) => (x.trim() === "inf" ? Infinity : x.trim() === "-inf" ? -Infinity : Number(x));
    const d = { lo: num(m[2]), hi: num(m[3]), loIn: m[1] === "[", hiIn: m[4] === "]", int: !!m[5] };
    if (!(d.lo <= d.hi) || isNaN(d.lo) || isNaN(d.hi)) throw new Error("Bad interval " + s);
    return d;
  }
  function inDomain(v, d) {
    if (!isFinite(v)) return false;
    if (d.int && Math.round(v) !== v) return false;
    if (v < d.lo || (v === d.lo && !d.loIn)) return false;
    if (v > d.hi || (v === d.hi && !d.hiIn)) return false;
    return true;
  }
  const big = (x) => { const a = Math.abs(x); return a >= 1e6 ? x.toExponential(0).replace("e+", "e") : String(x); };
  function fmtDomain(d, lang) {
    const tr = lang === "tr"; const f = (x) => (tr ? big(x).replace(".", ",") : big(x));
    const parts = [];
    if (isFinite(d.lo)) parts.push(f(d.lo) + (d.loIn ? " ≤" : " <"));
    parts.push("x");
    if (isFinite(d.hi)) parts.push((d.hiIn ? "≤ " : "< ") + f(d.hi));
    let s = parts.join(" ");
    if (d.int) s += tr ? ", tam sayı" : ", whole number";
    return s;
  }
  // Locale-aware number entry: accepts 1.5 and 1,5 (and 1e-3); rejects anything else. Blank → null.
  function parseNum(raw) {
    let s = String(raw == null ? "" : raw).trim().replace(/\s/g, "").replace(/−/g, "-");
    if (!s) return null;
    if (/^-?\d{1,3}(\.\d{3})+(,\d+)?$/.test(s)) s = s.replace(/\./g, "").replace(",", "."); // 1.234,5
    else if (/^-?\d{1,3}(,\d{3})+(\.\d+)?$/.test(s)) s = s.replace(/,/g, "");               // 1,234.5
    else s = s.replace(",", ".");
    if (!/^[-+]?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?$/.test(s)) return NaN;
    return Number(s);
  }
  // Returns {ok, bad: [{id, reason:{en,tr}}], req: [{en,tr}]}. vals: numbers (null/undefined = default).
  function validate(sp, dom, vals) {
    const out = { ok: true, bad: [], req: [] };
    const v = {};
    sp.inputs.forEach((i) => {
      const x = vals && vals[i.id] !== undefined && vals[i.id] !== null ? vals[i.id] : i.def;
      v[i.id] = x;
      const d = dom && dom.in && dom.in[i.id];
      if (typeof x !== "number" || isNaN(x)) { out.ok = false; out.bad.push({ id: i.id, reason: { en: "not a number", tr: "sayı değil" } }); return; }
      if (d && !inDomain(x, d)) { out.ok = false; out.bad.push({ id: i.id, reason: { en: "must satisfy " + fmtDomain(d, "en"), tr: "şu aralıkta olmalı: " + fmtDomain(d, "tr") } }); }
    });
    if (out.ok && dom && dom.req) dom.req.forEach((r) => {
      let x; try { x = evaluate(r.ast || (r.ast = parse(r.src)), v); } catch (e) { x = NaN; }
      if (!(r.ge ? x >= 0 : x > 0)) { out.ok = false; out.req.push({ en: r.en, tr: r.tr }); }
    });
    return out;
  }

  function fmt(x, lang) {
    if (!isFinite(x)) return "—";
    const a = Math.abs(x);
    const d = a >= 1000 ? 2 : a >= 100 ? 3 : a >= 1 ? 4 : 6;
    return Number(x.toFixed(d)).toLocaleString(lang === "tr" ? "tr-TR" : "en-GB", { maximumFractionDigits: d });
  }
  return { parse, evaluate, parseSpec, run, fmt, ncdf, npdf, parseInterval, inDomain, fmtDomain, parseNum, validate };
});
