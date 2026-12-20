"use strict";
// Workbench maths: Black-Scholes identities, strategy payoffs, and the delta-hedging simulator's known behaviour.
const test = require("node:test");
const assert = require("node:assert/strict");
const Lab = require("../app/lab.js");
const near = (a, b, tol, msg) => assert.ok(Math.abs(a - b) <= tol, `${msg}: ${a} vs ${b} (tol ${tol})`);

test("Black-Scholes: put-call parity and Greek identities", () => {
  for (const [S, K, T, r, q, v] of [[100, 100, 1, 0.05, 0.02, 0.2], [80, 100, 0.25, 0.01, 0, 0.45], [120, 90, 2, 0.03, 0.01, 0.15]]) {
    const c = Lab.bs("call", S, K, T, r, q, v), p = Lab.bs("put", S, K, T, r, q, v);
    near(c.price - p.price, S * Math.exp(-q * T) - K * Math.exp(-r * T), 1e-10, "parity");
    near(c.delta - p.delta, Math.exp(-q * T), 1e-12, "delta parity");
    near(c.gamma, p.gamma, 1e-14, "same gamma"); near(c.vega, p.vega, 1e-12, "same vega");
    const h = 1e-4; near(c.delta, (Lab.bs("call", S + h, K, T, r, q, v).price - Lab.bs("call", S - h, K, T, r, q, v).price) / (2 * h), 1e-6, "delta = dC/dS");
    near(c.vega, (Lab.bs("call", S, K, T, r, q, v + 0.0001).price - Lab.bs("call", S, K, T, r, q, v - 0.0001).price) / 0.0002 / 100, 1e-6, "vega per vol point");
  }
  near(Lab.bs("call", 100, 100, 1, 0, 0, 0.2).price, 7.965567455405804, 1e-9, "ATM call, r = 0, σ = 20 %");
});

test("strategy lab: straddle break-evens, spread maximum, collar is bounded", () => {
  const m = { S: 100, T: 0.5, r: 0.03, q: 0, v: 0.25 };
  const st = Lab.strategy(Lab.PRESETS.straddle(100), m);
  assert.equal(st.be.length, 2);
  near(st.be[0], 100 - st.tot.cost, 0.05, "lower break-even"); near(st.be[1], 100 + st.tot.cost, 0.05, "upper break-even");
  near(st.maxLoss, -st.tot.cost, 1e-9, "max loss = premium");
  const sp = Lab.strategy(Lab.PRESETS.bullcall(100), m);
  near(sp.maxGain, 10 - sp.tot.cost, 1e-9, "spread max gain = width − cost");
  const co = Lab.strategy(Lab.PRESETS.collar(100), m);
  assert.ok(co.maxLoss > -15 && co.maxGain < 15, "collar bounded both ways");
  const bf = Lab.strategy(Lab.PRESETS.butterfly(100), m);
  assert.ok(bf.tot.cost > 0 && bf.maxLoss >= -bf.tot.cost - 1e-9);
});

test("delta hedging: fair vol gives ≈ zero mean and the error shrinks like 1/√(hedges)", () => {
  const base = { S0: 100, K: 100, T: 0.25, r: 0.02, vi: 0.2, vr: 0.2, mu: 0.05, paths: 2000, side: -1, seed: 7 };
  const coarse = Lab.simulate(Object.assign({}, base, { steps: 13 }));
  const fine = Lab.simulate(Object.assign({}, base, { steps: 252 }));
  const price = Lab.bs("call", 100, 100, 0.25, 0.02, 0, 0.2).price;
  assert.ok(Math.abs(fine.mean) < 0.03 * price, `mean ${fine.mean}`);
  const ratio = fine.sd / coarse.sd; // theory √(13/252) ≈ 0.227
  assert.ok(ratio > 0.15 && ratio < 0.32, `sd ratio ${ratio}`);
  assert.deepEqual(Lab.simulate(Object.assign({}, base, { steps: 13, paths: 50 })).pnl, Lab.simulate(Object.assign({}, base, { steps: 13, paths: 50 })).pnl, "seeded");
});

test("delta hedging: selling at 25 % when 15 % is realised earns about vega × vol gap", () => {
  const p = { S0: 100, K: 100, T: 0.5, r: 0, vi: 0.25, vr: 0.15, mu: 0, steps: 252, paths: 1500, side: -1, seed: 3 };
  const res = Lab.simulate(p);
  const vegaPt = Lab.bs("call", 100, 100, 0.5, 0, 0, 0.25).vega;
  const rough = vegaPt * 10; // first-order: vega per point × 10 points
  assert.ok(res.mean > 0.5 * rough && res.mean < 1.3 * rough, `mean ${res.mean} vs ≈ ${rough}`);
});
