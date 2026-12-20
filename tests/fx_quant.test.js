// Independent quantitative checks of the Dirty Formulas calculators (audit, Phase 1).
// Every expected value here is computed by separately written reference code — numerical integration,
// explicit cash-flow sums, replication, finite differences — never by re-evaluating the calculator's own
// expression. Tolerances are stated per check and reflect the calculator's normal-CDF accuracy (~1e-7).
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("path");
global.window = {};
require(path.join(__dirname, "..", "app", "data", "fx.js"));
const Calc = require(path.join(__dirname, "..", "app", "fxcalc.js"));
const FX = window.DD_FX;
const BY = Object.fromEntries(FX.items.map((x) => [x.id, x]));

function calc(id, vals) {
  const sp = Calc.parseSpec(BY[id].calc);
  const out = Calc.run(sp, vals || {});
  const r = {}; out.forEach((o, k) => { r[k + 1] = o.value; r[o.en] = o.value; });
  return r;
}
const near = (a, b, tol, msg) => assert.ok(Math.abs(a - b) <= tol * Math.max(1, Math.abs(b)), `${msg}: got ${a}, expected ${b} (tol ${tol})`);

// ---- reference tools ----
const pdf = (x) => Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI);
// standard normal CDF by composite Simpson integration of the density (independent of the A&S formula)
function cdf(x) {
  if (x < -12) return 0; if (x > 12) return 1;
  const a = -12, n = 6000, h = (x - a) / n; let s = pdf(a) + pdf(x);
  for (let i = 1; i < n; i++) s += (i % 2 ? 4 : 2) * pdf(a + i * h);
  return s * h / 3;
}
// E[(F_T − K)+] and E[(K − F_T)+] for a lognormal forward F_T = F exp(−σ²T/2 + σ√T Z), by Simpson
// integration over Z restricted to the exercise region (smooth integrand, so the rule is accurate to ~1e-12)
function simpson(f, a, b, n) { const h = (b - a) / n; let s = f(a) + f(b); for (let i = 1; i < n; i++) s += (i % 2 ? 4 : 2) * f(a + i * h); return s * h / 3; }
function lnCall(F, K, sig, T) { const sd = sig * Math.sqrt(T); const zs = (Math.log(K / F) + 0.5 * sd * sd) / sd; return simpson((z) => (F * Math.exp(-0.5 * sd * sd + sd * z) - K) * pdf(z), Math.max(zs, -14), 14, 8000); }
function lnPut(F, K, sig, T) { const sd = sig * Math.sqrt(T); const zs = (Math.log(K / F) + 0.5 * sd * sd) / sd; return zs <= -14 ? 0 : simpson((z) => (K - F * Math.exp(-0.5 * sd * sd + sd * z)) * pdf(z), -14, Math.min(zs, 14), 8000); }
function lnExpect(F, sig, T, f) { return simpson((z) => f(F * Math.exp(-0.5 * sig * sig * T + sig * Math.sqrt(T) * z)) * pdf(z), -14, 14, 20000); }
const callInt = (S, K, r, q, sig, T) => Math.exp(-r * T) * lnCall(S * Math.exp((r - q) * T), K, sig, T);
const putInt = (S, K, r, q, sig, T) => Math.exp(-r * T) * lnPut(S * Math.exp((r - q) * T), K, sig, T);

test("reference normal CDF agrees with known values, and the calculator CDF agrees with it to 1e-12", () => {
  for (let x = -8; x <= 8; x += 0.173) near(Calc.ncdf(x), cdf(x), 1e-12, "N(" + x.toFixed(3) + ")");
  near(cdf(0), 0.5, 1e-12, "N(0)"); near(cdf(1.959963985), 0.975, 1e-9, "N(1.96)"); near(cdf(-1), 0.158655253931, 1e-9, "N(-1)");
});

test("Black-Scholes calculator vs. numerical integration, parity, delta and vega by finite differences", () => {
  for (const [S, K, r, v, T] of [[100, 100, 0, 20, 1], [100, 90, 5, 35, 0.5], [50, 60, 2, 15, 2], [3000, 3100, 40, 25, 0.25]]) {
    const o = calc("ben-bsm", { S, K, r, v, T });
    const c = callInt(S, K, r / 100, 0, v / 100, T), p = putInt(S, K, r / 100, 0, v / 100, T);
    near(o["Call"], c, 1e-9, `call ${S}/${K}`); near(o["Put"], p, 1e-9, `put ${S}/${K}`);
    near(o["Call"] - o["Put"], S - K * Math.exp(-r / 100 * T), 1e-9, "put-call parity");
    const h = S * 1e-4; const dC = (callInt(S + h, K, r / 100, 0, v / 100, T) - callInt(S - h, K, r / 100, 0, v / 100, T)) / (2 * h);
    near(o["Call delta"], dC, 1e-7, "delta");
    const dv = 1e-4; const vega = (callInt(S, K, r / 100, 0, v / 100 + dv, T) - callInt(S, K, r / 100, 0, v / 100 - dv, T)) / (2 * dv) / 100;
    near(o["Vega per vol pt"], vega, 1e-7, "vega per vol point");
  }
});

test("Generalised BSM (cost of carry) and Garman–Kohlhagen vs. integration", () => {
  for (const [S, X, r, b, v, t] of [[100, 100, 5, 0, 20, 1], [100, 110, 5, 3, 25, 0.75], [40, 42, 40, 36, 15, 0.25]]) {
    const o = calc("sot-gbsm", { S, X, r, b, v, t });
    near(o["Call"], callInt(S, X, r / 100, (r - b) / 100, v / 100, t), 1e-9, "gbsm call");
    near(o["Put"], putInt(S, X, r / 100, (r - b) / 100, v / 100, t), 1e-9, "gbsm put");
  }
  for (const [S, K, rd, rf, v, T] of [[40, 42, 40, 4, 15, 0.25], [1.1, 1.08, 3, 5, 9, 1]]) {
    const o = calc("bou-gk", { S, K, rd, rf, v, T });
    near(o["FX call"], callInt(S, K, rd / 100, rf / 100, v / 100, T), 1e-9, "GK call");
    near(o["FX put"], putInt(S, K, rd / 100, rf / 100, v / 100, T), 1e-9, "GK put");
    const h = S * 1e-4; near(o["Call delta"], (callInt(S + h, K, rd / 100, rf / 100, v / 100, T) - callInt(S - h, K, rd / 100, rf / 100, v / 100, T)) / (2 * h), 1e-7, "GK spot delta");
  }
});

test("Black-76 caplet/floorlet and Black swaption vs. integration", () => {
  for (const [f, K, v, t, D] of [[4, 4, 25, 1, 0.96], [3, 3.5, 40, 2, 0.93]]) {
    const o = calc("bou-black76", { f, K, v, t, D });
    near(o[2], D * lnCall(f, K, v / 100, t), 1e-9, "black76 call");
    near(o[3], D * lnPut(f, K, v / 100, t), 1e-9, "black76 put");
  }
  const o = calc("pfe-swaption", { f: 5, k: 4.5, v: 20, T: 1, A: 1.8 });
  near(o["Payer (per unit notional)"], 1.8 * lnCall(0.05, 0.045, 0.2, 1), 1e-11, "payer");
  near(o["Receiver"], 1.8 * lnPut(0.05, 0.045, 0.2, 1), 1e-11, "receiver");
});

test("ATM shortcuts: the 'exact' outputs equal integrated Black-Scholes; rho uses T(Δ − c) (audit A-03)", () => {
  for (const [v, T] of [[20, 1], [32, 1], [32, 0.25], [60, 3]]) {
    const o = calc("ben-atm04", { S: 100, v, T });
    near(o[3], callInt(100, 100, 0, 0, v / 100, T), 1e-9, "ben-atm04 exact");
    const m = calc("bou-atmmental", { v, T });
    near(m["Exact BS price, r = 0 (% of spot)"], callInt(100, 100, 0, 0, v / 100, T), 1e-9, "atmmental exact price");
    // exact rho by finite difference in the rate, per 1% of rates, in % of spot
    const h = 1e-4; const rho = (callInt(100, 100, h, 0, v / 100, T) - callInt(100, 100, -h, 0, v / 100, T)) / (2 * h) / 100;
    near(m["Exact BS rho, r = 0 (% per 1% rate)"], rho, 1e-7, `exact rho v=${v} T=${T}`);
    // the shortcut must be within 0.05 % of spot of the exact rho for short ATM options (it was 0.4 % off at T = 0.25)
    if (v * Math.sqrt(T) <= 32) near(m["Rho (% per 1% rate)"], rho, 0.05, `rho shortcut v=${v} T=${T}`);
  }
  // the book's Table 5.1 numbers (1-year, 32 %): BS rho 43.64 bp
  near(calc("bou-atmmental", { v: 32, T: 1 })["Exact BS rho, r = 0 (% per 1% rate)"], 0.4364, 1e-3, "Table 5.1 rho");
});

test("rule of 16, MAD rule and duration against their exact references", () => {
  for (const d of [0.5, 1, 2.5]) { const o = calc("ben-rule16", { d }); near(o[2], d * 15.874507866387544, 1e-12, "sqrt 252"); }
  for (const m of [0.5, 1, 2]) { const o = calc("ben-mad", { m }); near(o[1], m / Math.sqrt(2 / Math.PI), 1e-12, "E|Z| = sqrt(2/pi)"); }
  for (const [D, dr] of [[5, 1], [10, -2], [2, 0.25]]) {
    const o = calc("bou-duration", { D, C: 0, dr });
    near(o[2], 100 * (Math.exp(-D * dr / 100) - 1), 1e-12, "zero-coupon exact"); // P = exp(-yD), D = maturity
  }
});

test("credit: triangle, discrete CDS annuity and index notional by explicit sums", () => {
  const o = calc("pfe-credittriangle", { c: 200, R: 40, T: 5, dc: 18, Nn: 1e8, A: 2.457 });
  near(o[1], 200 / 100 / 0.6, 1e-12, "λ = c/(1−R)");
  near(o[4], 100 * (1 - Math.exp(-o[1] / 100)), 1e-12, "1 − e^{−λ}");
  // discrete CDS: premium leg equals protection leg exactly when p = c/(1−R), and the annuity is the explicit sum
  const c = 120, R = 40, r = 4, n = 5; const d = calc("pfe-cdsdiscrete", { c, R, r, n, N: 1e7, dc: 20 });
  const p = c / 1e4 / (1 - R / 100);
  let A = 0, prot = 0;
  for (let i = 1; i <= n; i++) { const B = Math.exp(-r / 100 * i); A += B * Math.pow(1 - p, i - 1); prot += B * Math.pow(1 - p, i - 1) * p * (1 - R / 100); } // Neftci's convention: premium at t_i if alive at t_{i−1}
  near(d[1], p * 100, 1e-12, "per-period default probability");
  near(d[2], A, 1e-12, "risky annuity Σ B(t_i)(1−p)^{i−1}");
  // premium leg (c × A) vs protection leg — equal at the fair spread in this discrete model
  let prem = 0; for (let i = 1; i <= n; i++) prem += Math.exp(-r / 100 * i) * Math.pow(1 - p, i - 1) * c / 1e4;
  near(prem, prot, 1e-12, "premium = protection at the fair spread");
  const ix = calc("pfe-indexcds", { n: 125, k: 3, N: 125e6, R: 40, c: 60 });
  near(ix[1], 125e6 * 122 / 125, 1e-12, "notional after 3 defaults");
});

test("rates: forward rate by deposit replication, bond and PV01 by explicit sums, FX forward by money-market replication", () => {
  const [L1, d1, L2, d2, B] = [4, 90, 5, 180, 360];
  const fwd = calc("pfe-fwdrate", { L1, d1, L2, d2, B })[1];
  // borrow 1 for 90 days, roll at F for 90 days = deposit for 180 days
  near((1 + L1 / 100 * d1 / B) * (1 + fwd / 100 * (d2 - d1) / B), 1 + L2 / 100 * d2 / B, 1e-12, "forward replication");
  let bond = 0; for (let i = 1; i <= 3; i++) bond += 5 * Math.exp(-0.06 * i); bond += 100 * Math.exp(-0.18);
  near(calc("bou-bond", { c: 5, y: 6, n: 3 })[1], bond, 1e-10, "bond price");
  near(calc("pfe-pv01", { B1: 0.96, B2: 0.91, B3: 0.87, dl: 1, N: 1e7 })[1], (0.96 + 0.91 + 0.87) * 1e7 * 1e-4, 1e-10, "PV01");
  const F = calc("tal-fxfwdmm", { S: 1.605, d: 183, rd: 5.8438, rf: 6.915, B: 360 })[1];
  // 1 unit of foreign deposited grows to (1 + rf·d/B) foreign; converted at F must equal S deposited domestically
  near(F * (1 + 6.915 / 100 * 183 / 360), 1.605 * (1 + 5.8438 / 100 * 183 / 360), 1e-12, "FX forward replication");
  const swr = calc("pfe-swaprate", { B1: 0.96, B2: 0.91, B3: 0.87, dl: 1 })[1];
  near(swr / 100 * (0.96 + 0.91 + 0.87) + 0.87, 1, 1e-12, "par swap: fixed leg + final DF = 1");
});

test("binomial step, state prices, Poisson and implied correlation by independent constructions", () => {
  // one-step binomial: replicate the option with Δ shares and a bond, price = replication cost
  const [S, X, v, r, t] = [100, 100, 30, 5, 0.3333];
  const o = calc("sot-binomial", { S, X, v, r, t });
  const u = Math.exp(v / 100 * Math.sqrt(t)), d = 1 / u; const Cu = Math.max(S * u - X, 0), Cd = Math.max(S * d - X, 0);
  const delta = (Cu - Cd) / (S * u - S * d); const bondPV = (Cu - delta * S * u) * Math.exp(-r / 100 * t);
  near(o[4], delta * S + bondPV, 1e-10, "replication cost"); near(o[5], delta, 1e-12, "hedge ratio");
  // Poisson: direct factorial formula for small k
  for (const [L, T, k] of [[0.25, 1, 0], [2, 3, 4], [10, 1, 12]]) {
    let f = 1; for (let i = 2; i <= k; i++) f *= i;
    near(calc("nefm-poisson", { L, T, k })[1], Math.pow(L * T, k) * Math.exp(-L * T) / f, 1e-9, `Poisson k=${k}`);
  }
  // implied correlation: build an index of n equal-weight, equal-vol members with correlation ρ, then back it out
  for (const [n, rho, s] of [[50, 0.4, 25], [20, 0.7, 30]]) {
    const w = 1 / n; const idxVar = n * w * w * s * s + n * (n - 1) * w * w * rho * s * s;
    const o2 = calc("ben-impcorr", { I: Math.sqrt(idxVar), A: s, n });
    near(o2[2], 100 * rho, 1e-9, "exact equal-correlation solution"); // second output: exact
  }
  // FX triangle: R3 = R1/R2 ⇒ σ3² = σ1² + σ2² − 2ρσ1σ2
  const rho = 0.27; const s3 = Math.sqrt(64 + 100 - 2 * rho * 8 * 10);
  near(calc("bou-fxcorr", { s1: 8, s2: 10, s3 })[1], rho, 1e-12, "FX implied correlation");
});

test("domains: invalid inputs are rejected with a reason, never evaluated (audit A-06)", () => {
  const dom = (id) => { const d = BY[id].dom; const o = { in: {}, req: d.req }; Object.entries(d.in).forEach(([k, x]) => (o.in[k] = Object.assign({}, x, { lo: x.lo <= -1e308 ? -Infinity : x.lo, hi: x.hi >= 1e308 ? Infinity : x.hi }))); return o; };
  const sp = (id) => Calc.parseSpec(BY[id].calc);
  assert.equal(Calc.validate(sp("ben-margrabe"), dom("ben-margrabe"), { rho: 1.5 }).ok, false, "correlation 1.5");
  assert.equal(Calc.validate(sp("ben-bsm"), dom("ben-bsm"), { v: -5 }).ok, false, "negative vol");
  assert.equal(Calc.validate(sp("ben-bsm"), dom("ben-bsm"), { T: 0 }).ok, false, "zero maturity in a log-normal formula");
  assert.equal(Calc.validate(sp("bou-bond"), dom("bou-bond"), { n: 2.5 }).ok, false, "non-integer year count");
  const fv = Calc.validate(sp("ben-fwdvol"), dom("ben-fwdvol"), { s1: 30, T1: 1, s2: 20, T2: 2 });
  assert.equal(fv.ok, false); assert.match(fv.req[0].en, /calendar arbitrage/);
  assert.equal(Calc.validate(sp("ben-bsm"), dom("ben-bsm"), {}).ok, true, "defaults are valid");
  // localized number entry
  assert.equal(Calc.parseNum("1,5"), 1.5); assert.equal(Calc.parseNum("1.5"), 1.5); assert.equal(Calc.parseNum("−2,25"), -2.25);
  assert.equal(Calc.parseNum("1.234,5"), 1234.5); assert.equal(Calc.parseNum("1,234.5"), 1234.5); assert.equal(Calc.parseNum("2e-3"), 0.002);
  assert.equal(Calc.parseNum(""), null); assert.ok(isNaN(Calc.parseNum("12abc"))); assert.ok(isNaN(Calc.parseNum("1,2,3,4")));
});
