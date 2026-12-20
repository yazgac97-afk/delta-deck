/* Delta Deck 1.4.0 — Workbench: options strategy lab and delta-hedging simulator.
   Pure functions (bs, strategy, simulate) are exported for tests; the view is mounted by fx.js as the
   "Workbench" tab of Dirty Formulas. Nothing here touches cards, schedules or user data except the
   lab's own last inputs (kept with the formula UI state). */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory(require("./fxcalc.js"));
  else root.DDLab = factory(root.FXCalc);
})(typeof self !== "undefined" ? self : this, function (Calc) {
  "use strict";
  const N = (x) => Calc.ncdf(x);
  const npdf = (x) => Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI);

  // Black-Scholes-Merton with continuous dividend yield q. Rates and vols are decimals, T in years.
  // Returns price and Greeks per unit: delta, gamma, vega (per 1 vol point), theta (per calendar day).
  function bs(type, S, K, T, r, q, v) {
    if (T <= 0 || v <= 0) {
      const intr = type === "call" ? Math.max(S - K, 0) : Math.max(K - S, 0);
      const d = type === "call" ? (S > K ? 1 : 0) : (S < K ? -1 : 0);
      return { price: intr, delta: d, gamma: 0, vega: 0, theta: 0 };
    }
    const sq = Math.sqrt(T), d1 = (Math.log(S / K) + (r - q + v * v / 2) * T) / (v * sq), d2 = d1 - v * sq;
    const dq = Math.exp(-q * T), dr = Math.exp(-r * T);
    const call = type === "call";
    const price = call ? S * dq * N(d1) - K * dr * N(d2) : K * dr * N(-d2) - S * dq * N(-d1);
    const delta = call ? dq * N(d1) : -dq * N(-d1);
    const gamma = dq * npdf(d1) / (S * v * sq);
    const vega = S * dq * npdf(d1) * sq / 100;
    const th = -S * dq * npdf(d1) * v / (2 * sq) + (call ? q * S * dq * N(d1) - r * K * dr * N(d2) : -q * S * dq * N(-d1) + r * K * dr * N(-d2));
    return { price, delta, gamma, vega, theta: th / 365 };
  }

  // legs: [{type:'call'|'put'|'stock', side:+1|-1, K, qty}], market m: {S, T, r, q, v} (decimals)
  function legValue(l, S, T, m) {
    if (l.type === "stock") return { price: S, delta: 1, gamma: 0, vega: 0, theta: 0 };
    return bs(l.type, S, l.K, T, m.r, m.q, m.v);
  }
  function strategy(legs, m) {
    const tot = { cost: 0, delta: 0, gamma: 0, vega: 0, theta: 0 };
    legs.forEach((l) => { const g = legValue(l, m.S, m.T, m); const w = l.side * l.qty; tot.cost += w * g.price; tot.delta += w * g.delta; tot.gamma += w * g.gamma; tot.vega += w * g.vega; tot.theta += w * g.theta; });
    const lo = Math.max(0.01, m.S * 0.5), hi = m.S * 1.5, n = 121, xs = [], expiry = [], today = [];
    for (let i = 0; i < n; i++) {
      const S = lo + (hi - lo) * i / (n - 1); xs.push(S);
      let e = 0, t = 0;
      legs.forEach((l) => { const w = l.side * l.qty; const pay = l.type === "stock" ? S : l.type === "call" ? Math.max(S - l.K, 0) : Math.max(l.K - S, 0); e += w * pay; t += w * legValue(l, S, m.T, m).price; });
      expiry.push(e - tot.cost); today.push(t - tot.cost);
    }
    // break-evens: sign changes of the expiry P&L, linearly interpolated
    const be = [];
    for (let i = 1; i < n; i++) if ((expiry[i - 1] < 0) !== (expiry[i] < 0)) be.push(xs[i - 1] + (xs[i] - xs[i - 1]) * (0 - expiry[i - 1]) / (expiry[i] - expiry[i - 1]));
    return { tot, xs, expiry, today, be, maxGain: Math.max(...expiry), maxLoss: Math.min(...expiry) };
  }
  const PRESETS = {
    straddle: (K) => [{ type: "call", side: 1, K, qty: 1 }, { type: "put", side: 1, K, qty: 1 }],
    strangle: (K) => [{ type: "call", side: 1, K: K * 1.1, qty: 1 }, { type: "put", side: 1, K: K * 0.9, qty: 1 }],
    bullcall: (K) => [{ type: "call", side: 1, K, qty: 1 }, { type: "call", side: -1, K: K * 1.1, qty: 1 }],
    butterfly: (K) => [{ type: "call", side: 1, K: K * 0.9, qty: 1 }, { type: "call", side: -1, K, qty: 2 }, { type: "call", side: 1, K: K * 1.1, qty: 1 }],
    riskrev: (K) => [{ type: "call", side: 1, K: K * 1.1, qty: 1 }, { type: "put", side: -1, K: K * 0.9, qty: 1 }],
    collar: (K) => [{ type: "stock", side: 1, K: 0, qty: 1 }, { type: "put", side: 1, K: K * 0.9, qty: 1 }, { type: "call", side: -1, K: K * 1.1, qty: 1 }],
  };

  // Seeded normal draws (mulberry32 + Box–Muller) so a run can be repeated exactly.
  function rngN(seed) {
    let a = seed >>> 0; let spare = null;
    const u = () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
    return () => { if (spare !== null) { const s = spare; spare = null; return s; } let x = 0; while (x === 0) x = u(); const y = u(); const r = Math.sqrt(-2 * Math.log(x)); spare = r * Math.sin(2 * Math.PI * y); return r * Math.cos(2 * Math.PI * y); };
  }
  // Sell (side -1) or buy (+1) one call at implied vol vi, delta-hedge `steps` times to expiry while the
  // stock follows GBM with realised vol vr and drift mu. Hedge and option are financed at r (q = 0).
  // Returns per-path final P&L, plus one sample path. Theory: E[P&L] ≈ side × (vega-ish) × (vr² − vi²) / 2 terms;
  // for vr = vi the mean is ≈ 0 and the spread shrinks like 1/√steps (discrete-hedging error).
  function simulate(p) {
    const { S0, K, T, r, vi, vr, mu, steps, paths, side, seed } = p;
    const dt = T / steps, z = rngN(seed || 1), out = [];
    let sample = null;
    for (let k = 0; k < paths; k++) {
      let S = S0; const o0 = bs("call", S, K, T, r, 0, vi);
      let hedge = -side * o0.delta; // shares held against the option
      let cash = -side * o0.price - hedge * S; // premium received/paid and shares bought, financed at r
      const path = k === 0 ? { t: [0], S: [S], pnl: [0] } : null;
      for (let i = 1; i <= steps; i++) {
        S *= Math.exp((mu - vr * vr / 2) * dt + vr * Math.sqrt(dt) * z());
        cash *= Math.exp(r * dt);
        const tl = T - i * dt;
        const g = bs("call", S, K, tl, r, 0, vi);
        if (path) { path.t.push(i * dt); path.S.push(S); path.pnl.push(cash + hedge * S + side * g.price); }
        if (i < steps) { const nh = -side * g.delta; cash -= (nh - hedge) * S; hedge = nh; }
      }
      const pay = Math.max(S - K, 0);
      out.push(cash + hedge * S + side * pay);
      if (path) sample = path;
    }
    const mean = out.reduce((a, b) => a + b, 0) / out.length;
    const sd = Math.sqrt(out.reduce((a, b) => a + (b - mean) * (b - mean), 0) / Math.max(1, out.length - 1));
    return { pnl: out, mean, sd, sample };
  }
  return { bs, strategy, simulate, PRESETS, rngN };
});
