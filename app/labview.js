/* Delta Deck 1.4.0 — Workbench view (Dirty Formulas → Workbench). Maths in lab.js. */
(function () {
  "use strict";
  const S = {
    en: {
      h: "Workbench", sub: "Build an option position and see its payoff and Greeks, or delta-hedge an option along simulated paths. Black-Scholes throughout; nothing here changes your cards.",
      t_strat: "Strategy lab", t_hedge: "Delta hedging", spot: "Spot", vol: "Vol %", rate: "Rate %", div: "Dividend %", days: "Days to expiry", preset: "Start from", custom: "Custom",
      p_straddle: "Long straddle", p_strangle: "Long strangle (±10 %)", p_bullcall: "Bull call spread (K, 1.1K)", p_butterfly: "Call butterfly (0.9K, K, 1.1K)", p_riskrev: "Risk reversal (long 1.1K call, short 0.9K put)", p_collar: "Collar (stock, 0.9K put, short 1.1K call)",
      legs: "Legs", type: "Type", side: "Side", strike: "Strike", qty: "Qty", call: "Call", put: "Put", stock: "Stock", long: "Long", short: "Short", add: "+ Add leg", rm: "Remove leg",
      cost: "Net premium", debit: "paid", credit: "received", delta: "Delta", gamma: "Gamma", vega: "Vega / vol pt", theta: "Theta / day", be: "Break-even at expiry", none: "none in range", maxg: "Max gain in range", maxl: "Max loss in range",
      ch_exp: "P&L at expiry", ch_today: "P&L today", ch_x: "Spot",
      k: "Strike", iv: "Implied vol % (traded)", rv: "Realised vol %", mu: "Drift %", freq: "Hedges", f_w: "weekly", f_d: "daily", f_4: "4× a day", paths: "Paths", hside: "Option", sell: "Sell the call", buy: "Buy the call", run: "Run", reseed: "New paths",
      mean: "Mean P&L", sd: "Spread (sd)", theory: "First-order guide: vega × (implied − realised)", per: "per option on 1 share; seed {s}",
      ch_hist: "Distribution of final P&L", ch_count: "paths", ch_path: "One path: hedged P&L over time", ch_t: "Years", ch_pnl: "P&L",
      n_hedges: "{n} hedges", note: "Same vols → the mean is about zero and the spread comes from hedging at discrete times; it falls roughly like 1/√(number of hedges). Sell above realised vol → positive mean.",
    },
    tr: {
      h: "Atölye", sub: "Bir opsiyon pozisyonu kur, getirisini ve Greek'lerini gör ya da bir opsiyonu simüle edilmiş patikalar boyunca delta hedge et. Her yerde Black-Scholes; burada yaptıkların kartlarını değiştirmez.",
      t_strat: "Strateji laboratuvarı", t_hedge: "Delta hedge", spot: "Spot", vol: "Vol %", rate: "Faiz %", div: "Temettü %", days: "Vadeye gün", preset: "Başlangıç", custom: "Özel",
      p_straddle: "Long straddle", p_strangle: "Long strangle (±%10)", p_bullcall: "Bull call spread (K, 1,1K)", p_butterfly: "Call kelebek (0,9K, K, 1,1K)", p_riskrev: "Risk reversal (long 1,1K call, short 0,9K put)", p_collar: "Collar (hisse, 0,9K put, short 1,1K call)",
      legs: "Bacaklar", type: "Tür", side: "Yön", strike: "Strike", qty: "Adet", call: "Call", put: "Put", stock: "Hisse", long: "Long", short: "Short", add: "+ Bacak ekle", rm: "Bacağı sil",
      cost: "Net prim", debit: "ödendi", credit: "alındı", delta: "Delta", gamma: "Gamma", vega: "Vega / vol puanı", theta: "Theta / gün", be: "Vadede başabaş", none: "aralıkta yok", maxg: "Aralıktaki en yüksek kazanç", maxl: "Aralıktaki en büyük kayıp",
      ch_exp: "Vadede K/Z", ch_today: "Bugün K/Z", ch_x: "Spot",
      k: "Strike", iv: "İma edilen vol % (işlem)", rv: "Gerçekleşen vol %", mu: "Drift %", freq: "Hedge sıklığı", f_w: "haftalık", f_d: "günlük", f_4: "günde 4 kez", paths: "Patika", hside: "Opsiyon", sell: "Call sat", buy: "Call al", run: "Çalıştır", reseed: "Yeni patikalar",
      mean: "Ortalama K/Z", sd: "Dağılım (sd)", theory: "Birinci derece rehber: vega × (ima − gerçekleşen)", per: "1 hisselik opsiyon başına; tohum {s}",
      ch_hist: "Son K/Z dağılımı", ch_count: "patika", ch_path: "Tek patika: zaman içinde hedge'li K/Z", ch_t: "Yıl", ch_pnl: "K/Z",
      n_hedges: "{n} hedge", note: "Vol'ler aynıysa ortalama sıfıra yakındır ve dağılım hedge'in kesikli zamanlarda yapılmasından gelir; hedge sayısıyla kabaca 1/√n hızında azalır. Gerçekleşenin üstünde satarsan ortalama pozitif olur.",
    },
  };
  let A;
  const tx = (k, v) => { const s = (S[A.L()] || S.en)[k] || S.en[k] || k; return v ? s.replace(/\{(\w+)\}/g, (_, x) => v[x]) : s; };
  const C = () => window.FXCalc; const f = (x) => C().fmt(x, A.L());
  const num = (el, d) => { const v = C().parseNum(el.value); return v === null || !isFinite(v) ? d : v; };
  function state() {
    const s = A.st(); s.lab = s.lab || {};
    const L = s.lab;
    if (!L.tab) L.tab = "strat";
    if (!L.m) L.m = { S: 100, v: 20, r: 3, q: 0, d: 90 };
    if (!L.preset) L.preset = "straddle";
    if (!L.legs) L.legs = window.DDLab.PRESETS[L.preset](100);
    if (!L.h) L.h = { S0: 100, K: 100, d: 63, r: 3, vi: 20, vr: 20, mu: 5, freq: "d", paths: 500, side: -1, seed: 1 };
    return L;
  }
  const save = () => A.H().saveUI();
  function view(body, api) {
    A = api; const L = state();
    body.innerHTML = `<div class="lab"><h2>${A.esc(tx("h"))}</h2><p class="muted small">${A.esc(tx("sub"))}</p>
      <div class="seg" role="tablist"><button role="tab" data-lab-tab="strat" aria-pressed="${L.tab === "strat"}">${A.esc(tx("t_strat"))}</button><button role="tab" data-lab-tab="hedge" aria-pressed="${L.tab === "hedge"}">${A.esc(tx("t_hedge"))}</button></div>
      <div class="lab-body"></div></div>`;
    body.querySelectorAll("[data-lab-tab]").forEach((b) => (b.onclick = () => { L.tab = b.dataset.labTab; save(); view(body, A); }));
    const lb = body.querySelector(".lab-body");
    if (L.tab === "hedge") hedge(lb, L); else strat(lb, L);
  }
  const field = (id, label, val) => `<label class="fx-f"><span class="lbl">${A.esc(label)}</span><input data-lab="${id}" inputmode="decimal" value="${A.esc(f(val))}"></label>`;
  function strat(box, L) {
    const P = window.DDLab.PRESETS;
    box.innerHTML = `<div class="fx-row lab-m">${field("S", tx("spot"), L.m.S)}${field("v", tx("vol"), L.m.v)}${field("r", tx("rate"), L.m.r)}${field("q", tx("div"), L.m.q)}${field("d", tx("days"), L.m.d)}
        <label class="fx-f"><span class="lbl">${A.esc(tx("preset"))}</span><select data-lab="preset"><option value="custom">${A.esc(tx("custom"))}</option>${Object.keys(P).map((k) => `<option value="${k}" ${L.preset === k ? "selected" : ""}>${A.esc(tx("p_" + k))}</option>`).join("")}</select></label></div>
      <h3>${A.esc(tx("legs"))}</h3><div class="lab-legs"></div><p><button class="btn small" data-lab="add">${A.esc(tx("add"))}</button></p>
      <div class="lab-out" aria-live="polite"></div><div class="lab-chart"></div>`;
    const legs = box.querySelector(".lab-legs");
    const paintLegs = () => {
      legs.innerHTML = `<table class="tbl lab-tbl"><thead><tr><th>${A.esc(tx("type"))}</th><th>${A.esc(tx("side"))}</th><th>${A.esc(tx("strike"))}</th><th>${A.esc(tx("qty"))}</th><th></th></tr></thead><tbody>${L.legs.map((l, i) => `<tr>
        <td><select data-leg="${i}" data-k="type" aria-label="${A.esc(tx("type"))}">${["call", "put", "stock"].map((t) => `<option value="${t}" ${l.type === t ? "selected" : ""}>${A.esc(tx(t))}</option>`).join("")}</select></td>
        <td><select data-leg="${i}" data-k="side" aria-label="${A.esc(tx("side"))}"><option value="1" ${l.side > 0 ? "selected" : ""}>${A.esc(tx("long"))}</option><option value="-1" ${l.side < 0 ? "selected" : ""}>${A.esc(tx("short"))}</option></select></td>
        <td><input data-leg="${i}" data-k="K" inputmode="decimal" value="${l.type === "stock" ? "" : A.esc(f(l.K))}" ${l.type === "stock" ? "disabled" : ""} aria-label="${A.esc(tx("strike"))}"></td>
        <td><input data-leg="${i}" data-k="qty" inputmode="decimal" value="${A.esc(f(l.qty))}" aria-label="${A.esc(tx("qty"))}"></td>
        <td><button class="btn small ghost" data-rm="${i}" aria-label="${A.esc(tx("rm"))}">✕</button></td></tr>`).join("")}</tbody></table>`;
    };
    const calc = () => {
      const m = { S: L.m.S, T: Math.max(L.m.d, 0) / 365, r: L.m.r / 100, q: L.m.q / 100, v: Math.max(L.m.v, 0.01) / 100 };
      const legsOk = L.legs.filter((l) => l.qty > 0 && (l.type === "stock" || l.K > 0));
      const out = box.querySelector(".lab-out"), ch = box.querySelector(".lab-chart");
      if (!legsOk.length || !(m.S > 0)) { out.innerHTML = ""; ch.innerHTML = ""; return; }
      const r = window.DDLab.strategy(legsOk, m); const t = r.tot;
      out.innerHTML = `<div class="fx-calc-out lab-res">${[[tx("cost"), `${f(Math.abs(t.cost))} ${tx(t.cost >= 0 ? "debit" : "credit")}`], [tx("delta"), f(t.delta)], [tx("gamma"), f(t.gamma)], [tx("vega"), f(t.vega)], [tx("theta"), f(t.theta)],
        [tx("be"), r.be.length ? r.be.map(f).join(" · ") : tx("none")], [tx("maxg"), f(r.maxGain)], [tx("maxl"), f(r.maxLoss)]].map(([k, v]) => `<div class="fx-out"><span>${A.esc(k)}</span><b>${A.esc(v)}</b></div>`).join("")}</div>`;
      const series = [{ ys: r.expiry, cls: "exact", name: tx("ch_exp") }, { ys: r.today, cls: "dirty", name: tx("ch_today") }];
      ch.innerHTML = A.svgChart({ xs: r.xs, series, xLabel: tx("ch_x"), marker: m.S, zero: true, aria: tx("ch_exp") }) + A.dataTable(r.xs, series, tx("ch_x"));
    };
    paintLegs(); calc();
    box.addEventListener("input", (e) => {
      const el = e.target;
      if (el.dataset.lab && el.dataset.lab in L.m) { L.m[el.dataset.lab] = num(el, L.m[el.dataset.lab]); save(); calc(); return; }
      if (el.dataset.leg !== undefined && el.tagName === "INPUT") { const l = L.legs[Number(el.dataset.leg)]; l[el.dataset.k] = num(el, l[el.dataset.k]); L.preset = "custom"; box.querySelector("[data-lab='preset']").value = "custom"; save(); calc(); }
    });
    box.addEventListener("change", (e) => {
      const el = e.target;
      if (el.dataset.lab === "preset") { L.preset = el.value; if (el.value !== "custom") L.legs = window.DDLab.PRESETS[el.value](L.m.S); save(); paintLegs(); calc(); return; }
      if (el.dataset.leg !== undefined && el.tagName === "SELECT") { const l = L.legs[Number(el.dataset.leg)]; l[el.dataset.k] = el.dataset.k === "side" ? Number(el.value) : el.value; if (l.type !== "stock" && !(l.K > 0)) l.K = L.m.S; L.preset = "custom"; box.querySelector("[data-lab='preset']").value = "custom"; save(); paintLegs(); calc(); }
    });
    box.addEventListener("click", (e) => {
      const rm = e.target.closest("[data-rm]"); if (rm) { L.legs.splice(Number(rm.dataset.rm), 1); L.preset = "custom"; save(); paintLegs(); calc(); return; }
      if (e.target.closest("[data-lab='add']")) { L.legs.push({ type: "call", side: 1, K: L.m.S, qty: 1 }); L.preset = "custom"; save(); paintLegs(); calc(); }
    });
  }
  function hedge(box, L) {
    const h = L.h;
    box.innerHTML = `<div class="fx-row lab-m">${field("S0", tx("spot"), h.S0)}${field("K", tx("k"), h.K)}${field("d", tx("days"), h.d)}${field("r", tx("rate"), h.r)}${field("vi", tx("iv"), h.vi)}${field("vr", tx("rv"), h.vr)}${field("mu", tx("mu"), h.mu)}
        <label class="fx-f"><span class="lbl">${A.esc(tx("freq"))}</span><select data-lab="freq">${["w", "d", "4"].map((k) => `<option value="${k}" ${h.freq === k ? "selected" : ""}>${A.esc(tx("f_" + k))}</option>`).join("")}</select></label>
        <label class="fx-f"><span class="lbl">${A.esc(tx("paths"))}</span><select data-lab="paths">${[200, 500, 1000].map((n) => `<option ${h.paths === n ? "selected" : ""}>${n}</option>`).join("")}</select></label>
        <label class="fx-f"><span class="lbl">${A.esc(tx("hside"))}</span><select data-lab="side"><option value="-1" ${h.side < 0 ? "selected" : ""}>${A.esc(tx("sell"))}</option><option value="1" ${h.side > 0 ? "selected" : ""}>${A.esc(tx("buy"))}</option></select></label></div>
      <p class="row"><button class="btn primary" data-lab="run">${A.esc(tx("run"))}</button><button class="btn" data-lab="reseed">${A.esc(tx("reseed"))}</button></p>
      <div class="lab-out" aria-live="polite"></div><div class="lab-chart"></div><p class="muted small">${A.esc(tx("note"))}</p>`;
    const run = () => {
      const T = Math.max(1, h.d) / 365; const per = { w: 52, d: 252, "4": 1008 }[h.freq] || 252; const steps = Math.max(1, Math.round(per * T));
      const res = window.DDLab.simulate({ S0: h.S0, K: h.K, T, r: h.r / 100, vi: Math.max(1, h.vi) / 100, vr: Math.max(1, h.vr) / 100, mu: h.mu / 100, steps, paths: h.paths, side: h.side, seed: h.seed });
      const vega = window.DDLab.bs("call", h.S0, h.K, T, h.r / 100, 0, Math.max(1, h.vi) / 100).vega;
      const guide = -h.side * vega * (h.vi - h.vr);
      box.querySelector(".lab-out").innerHTML = `<div class="fx-calc-out lab-res">${[[tx("mean"), f(res.mean)], [tx("sd"), f(res.sd)], [tx("theory"), f(guide)]].map(([k, v]) => `<div class="fx-out"><span>${A.esc(k)}</span><b>${A.esc(v)}</b></div>`).join("")}</div><p class="muted small">${A.esc(tx("per", { s: h.seed }))} · ${A.esc(tx("n_hedges", { n: steps }))}</p>`;
      const lo = Math.min(...res.pnl), hi = Math.max(...res.pnl), nb = 25, w = (hi - lo) / nb || 1, cnt = new Array(nb).fill(0);
      res.pnl.forEach((x) => cnt[Math.min(nb - 1, Math.floor((x - lo) / w))]++);
      const xs = cnt.map((_, i) => lo + (i + 0.5) * w);
      const hs = [{ ys: cnt, cls: "sens", name: tx("ch_count") }], ps = [{ ys: res.sample.pnl, cls: "exact", name: tx("ch_pnl") }];
      box.querySelector(".lab-chart").innerHTML = `<div class="lbl">${A.esc(tx("ch_hist"))}</div>` + A.svgChart({ xs, series: hs, xLabel: tx("ch_pnl"), marker: 0, aria: tx("ch_hist") }) + A.dataTable(xs, hs, tx("ch_pnl")) +
        `<div class="lbl" style="margin-top:10px">${A.esc(tx("ch_path"))}</div>` + A.svgChart({ xs: res.sample.t, series: ps, xLabel: tx("ch_t"), zero: true, h: 170, aria: tx("ch_path") });
    };
    box.addEventListener("input", (e) => { const el = e.target; if (el.dataset.lab && el.dataset.lab in h) { h[el.dataset.lab] = num(el, h[el.dataset.lab]); save(); } });
    box.addEventListener("change", (e) => { const el = e.target; if (el.dataset.lab === "freq") h.freq = el.value; else if (el.dataset.lab === "paths") h.paths = Number(el.value); else if (el.dataset.lab === "side") h.side = Number(el.value); else return; save(); run(); });
    box.querySelector("[data-lab='run']").onclick = run;
    box.querySelector("[data-lab='reseed']").onclick = () => { h.seed = (h.seed % 100000) + 1; save(); run(); };
    run();
  }
  window.DDLabView = view;
})();
