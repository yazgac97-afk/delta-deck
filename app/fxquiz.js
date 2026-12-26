/* Delta Deck — Dirty Formulas quiz.
   A separate practice mode built from the formula catalog. It never touches card progress or due dates:
   its own per-formula statistics live in the UI state (UI.fx.quiz). Depends on DDFormulas (passes API to view). */
(function () {
  "use strict";
  const S = {
    en: {
      tab: "Quiz", h: "Formula quiz", sub: "Questions are generated from the catalog. Formulas you miss come back more often. Your card progress is not touched.",
      types: "Question types", t_use: "What is it for?", t_which: "Which formula?", t_break: "When does it break?", t_kind: "Dirty or exact?", t_num: "Compute it",
      count: "Questions", scope: "Scope", start: "Start", again: "New round", retry: "Retry the ones I missed", next: "Next", finish: "See results",
      q_use: "What is this formula for?", q_which: "Which formula does this?", q_break: "When does this formula mislead you?", q_kind: "Is this a dirty approximation or an exact calculation formula?", q_num: "Compute: {out}",
      inputs: "Inputs", correct: "Correct", typed: "Type the answer to numeric questions (right within 1 %)", typed_lbl: "{out} =", check: "Check", typed_res: "You: {you} · exact: {v}.", typed_slip: "Off by a factor of 100 — a percent / decimal slip.", typed_err: "{e} % away.", typed_wrong: "Not quite.", weak_go: "Practise my weak formulas ({n})", wrong: "Not quite — the answer is highlighted.", open: "Open formula", score: "{ok} / {n} correct", missed: "Missed", none_missed: "Clean round — nothing missed.",
      stats: "Your record", seen: "{n} formulas practised · {acc}% correct overall", weak: "Weakest", reset: "Reset quiz stats", reset_q: "Reset quiz statistics? Card progress is not affected.", empty: "No formulas match this scope for the chosen question types.",
      key_hint: "Keys: 1–4 answer · Enter next", mini_h: "Formula check", mini_sub: "From the card you just rated. Your card schedule is not touched.", cont: "Continue", progress: "Question {i} of {n}", dirty: "≈ Dirty approximation", exact: "= Exact calculation formula", all: "All",
    },
    tr: {
      tab: "Quiz", h: "Formül quizi", sub: "Sorular katalogdan üretilir. Kaçırdığın formüller daha sık gelir. Kart ilerlemene dokunulmaz.",
      types: "Soru tipleri", t_use: "Ne işe yarar?", t_which: "Hangi formül?", t_break: "Ne zaman bozulur?", t_kind: "Kirli mi tam mı?", t_num: "Hesapla",
      count: "Soru sayısı", scope: "Kapsam", start: "Başla", again: "Yeni tur", retry: "Kaçırdıklarımı tekrar sor", next: "Sonraki", finish: "Sonuçları gör",
      q_use: "Bu formül ne işe yarar?", q_which: "Bunu hangi formül yapar?", q_break: "Bu formül seni ne zaman yanıltır?", q_kind: "Bu bir kirli yaklaşım mı, tam hesaplama formülü mü?", q_num: "Hesapla: {out}",
      inputs: "Girdiler", correct: "Doğru", typed: "Sayısal soruları yazarak cevapla (%1 içinde doğru sayılır)", typed_lbl: "{out} =", check: "Kontrol et", typed_res: "Sen: {you} · doğrusu: {v}.", typed_slip: "100 kat fark var — yüzde / ondalık karışmış.", typed_err: "%{e} uzakta.", typed_wrong: "Olmadı.", weak_go: "Zayıf formüllerimi çalış ({n})", wrong: "Olmadı — doğru cevap işaretli.", open: "Formülü aç", score: "{n} sorudan {ok} doğru", missed: "Kaçırılanlar", none_missed: "Temiz tur — hiçbirini kaçırmadın.",
      stats: "Kaydın", seen: "{n} formül çalışıldı · genel %{acc} doğru", weak: "En zayıflar", reset: "Quiz istatistiklerini sıfırla", reset_q: "Quiz istatistikleri sıfırlansın mı? Kart ilerlemen etkilenmez.", empty: "Seçilen soru tipleri için bu kapsamda formül yok.",
      key_hint: "Tuşlar: 1–4 cevap · Enter sonraki", mini_h: "Formül kontrolü", mini_sub: "Az önce değerlendirdiğin karttan. Kart takvimine dokunulmaz.", cont: "Devam", progress: "Soru {i} / {n}", dirty: "≈ Kirli yaklaşım", exact: "= Tam hesaplama formülü", all: "Tümü",
    },
  };
  let A = null; // API from fx.js
  let RUN = null; // current round {qs, i, answers}
  const L = () => A.H().L();
  const tx = (k, v) => { let s = (S[L()] && S[L()][k]) || S.en[k] || k; if (v) Object.keys(v).forEach((x) => (s = s.split("{" + x + "}").join(v[x]))); return s; };
  const TYPES = ["use", "which", "break", "kind", "num"];
  // seeded PRNG (mulberry32): a round is reproducible from RUN.seed (audit A-05)
  let rng = Math.random;
  function seedRng(seed) { let a = seed >>> 0; rng = () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  const shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rng() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const qs = () => { const s = A.st(); s.quiz = s.quiz || {}; s.quiz.stats = s.quiz.stats || {}; const d = { n: 10, types: ["use", "which", "break", "kind", "num"], asset: "", book: "", typed: false }; const c = (s.quiz.cfg = s.quiz.cfg || {}); Object.keys(d).forEach((k) => { if (c[k] === undefined) c[k] = d[k]; }); return s.quiz; }; // fills defaults in place, so every caller shares one config object
  const inBook = (it, b) => !b || it.b === b || (it.also || []).some((a) => a.b === b);

  function pool(cfg) { return A.FX.items.filter((it) => (!cfg.asset || it.a === cfg.asset) && inBook(it, cfg.book)); }
  function canAsk(it, t) {
    if (t === "break") return !!(it.x && A.lo(it.x));
    if (t === "num") return !!numQ(it, true);
    return true;
  }
  function pickDistractors(it, field, n) {
    const same = A.FX.items.filter((x) => x.id !== it.id && x.a === it.a && x[field] && (field !== "f" || x.f !== it.f));
    const other = A.FX.items.filter((x) => x.id !== it.id && x.a !== it.a && x[field]);
    const seen = new Set([field === "f" ? it.f : A.lo(it[field])]); const out = [];
    shuffle(same).concat(shuffle(other)).forEach((x) => { const k = field === "f" ? x.f : A.lo(x[field]); if (out.length < n && !seen.has(k)) { seen.add(k); out.push(x); } });
    return out;
  }
  // numeric question: inputs perturbed inside the calculator's domain; the main (last) output is asked.
  // Distractors come from plausible mistakes (a %/decimal slip, misreading one input by 20–60 %, another output
  // of the same calculator in the same range), topped up with irregular random factors, so the right answer
  // cannot be found from fixed ratios between the options (audit A-04). Options must differ after rounding.
  function domOf(it) { const d = it.dom; if (!d) return null; const o = { in: {}, req: d.req || [] }; Object.entries(d.in || {}).forEach(([k, x]) => (o.in[k] = Object.assign({}, x, { lo: x.lo <= -1e308 ? -Infinity : x.lo, hi: x.hi >= 1e308 ? Infinity : x.hi }))); return o; }
  function numQ(it, probe) {
    const C = window.FXCalc; if (!it.calc || !C) return null;
    let sp; try { sp = C.parseSpec(it.calc); } catch (e) { return null; }
    const dom = domOf(it);
    const round = (v) => { if (v === 0) return 0; const m = Math.pow(10, Math.floor(Math.log10(Math.abs(v))) - 1); return Math.round(v / m) * m; };
    const show = (x) => C.fmt(x, "en");
    for (let tries = 0; tries < (probe ? 1 : 8); tries++) {
      const vals = {};
      sp.inputs.forEach((i) => { const d = dom && dom.in[i.id]; let x = i.def;
        if (!probe && !(Number.isInteger(i.def) && Math.abs(i.def) < 4)) { const y = round(i.def * (0.75 + rng() * 0.5)); x = d && d.int ? Math.round(y) : y; }
        vals[i.id] = x; });
      if (dom && !C.validate(sp, dom, vals).ok) continue;
      let outs; try { outs = C.run(sp, vals); } catch (e) { continue; }
      const k = outs.length - 1; const v = outs[k] && outs[k].value;
      if (!isFinite(v) || Math.abs(v) < 1e-12) continue;
      if (probe) return { sp, vals, out: outs[k], v, opts: [v] };
      const cand = [];
      const tryVals = (mod) => { const w = Object.assign({}, vals, mod); if (dom && !C.validate(sp, dom, w).ok) return; try { const r = C.run(sp, w)[k].value; if (isFinite(r)) cand.push(r); } catch (e) {} };
      sp.inputs.forEach((i) => {
        const lab = (i.en || "").toLowerCase();
        if (lab.includes("%")) { tryVals({ [i.id]: vals[i.id] * 100 }); tryVals({ [i.id]: vals[i.id] / 100 }); }
        const f = 1 + (0.2 + rng() * 0.4) * (rng() < 0.5 ? -1 : 1); tryVals({ [i.id]: vals[i.id] * f });
      });
      outs.slice(0, k).forEach((o) => { if (isFinite(o.value) && o.value !== 0 && Math.abs(Math.log(Math.abs(o.value / v))) < Math.log(4)) cand.push(o.value); });
      // the right answer's rank among the four options is drawn uniformly, so "pick the middle one" is no better than chance
      const below = Math.floor(rng() * 4), need = { lo: below, hi: 3 - below };
      const shown = new Set([show(v)]); const pick = [];
      const ok = (x) => isFinite(x) && Math.abs(x - v) > 0.03 * Math.abs(v) && !shown.has(show(x));
      const take = (x) => { const side = x < v ? "lo" : "hi"; if (need[side] > 0 && ok(x)) { pick.push(x); shown.add(show(x)); need[side]--; } };
      shuffle(cand).forEach(take);
      for (let g = 0; (need.lo > 0 || need.hi > 0) && g < 80; g++) {
        const side = need.lo > 0 && (need.hi === 0 || rng() < 0.5) ? "lo" : "hi";
        take(side === "lo" ? v - Math.abs(v) * (0.06 + rng() * 0.55) : v + Math.abs(v) * (0.06 + rng() * 1.2));
      }
      if (pick.length < 3) continue;
      return { sp, vals, out: outs[k], v, opts: shuffle([v].concat(pick)) };
    }
    return null;
  }
  function weightOf(id) { const st = qs().stats[id]; if (!st || !st.n) return 3; const acc = st.ok / st.n; return 1 + 4 * (1 - acc); }
  function build(cfg, only) {
    const types = cfg.types.length ? cfg.types : TYPES;
    let cand = only ? A.FX.items.filter((it) => only.includes(it.id)) : pool(cfg);
    const qsOut = [];
    const n = only ? only.length : cfg.n;
    const bag = cand.slice();
    for (let guard = 0; qsOut.length < n && guard < n * 20 && bag.length; guard++) {
      // weighted draw without replacement
      const tot = bag.reduce((a, it) => a + weightOf(it.id), 0); let r = rng() * tot; let idx = 0;
      for (; idx < bag.length - 1; idx++) { r -= weightOf(bag[idx].id); if (r <= 0) break; }
      const it = bag[idx];
      const ts = shuffle(types.filter((t) => canAsk(it, t)));
      bag.splice(idx, 1);
      if (!ts.length) continue;
      const q = makeQ(it, ts[0]); if (q) qsOut.push(q);
    }
    return qsOut;
  }
  function makeQ(it, t) {
    if (t === "kind") return { it, t, opts: [{ k: "dirty", label: tx("dirty") }, { k: "exact", label: tx("exact") }], ans: it.k === "dirty" ? 0 : 1 };
    if (t === "num") { const nq = numQ(it); if (!nq) return null; return { it, t, nq, opts: nq.opts.map((v) => ({ v })), ans: nq.opts.indexOf(nq.v) }; }
    const field = t === "use" ? "u" : t === "break" ? "x" : "f";
    const ds = pickDistractors(it, field, 3); if (ds.length < 2) return null;
    const all = shuffle([it].concat(ds));
    return { it, t, opts: all.map((x) => ({ id: x.id })), ans: all.indexOf(it) };
  }

  // ---------- rendering ----------
  function view(body, api) {
    A = api;
    if (RUN && RUN.i < RUN.qs.length) return question(body);
    if (RUN && RUN.done) return results(body);
    setup(body);
  }
  function setup(body) {
    const q = qs(), cfg = q.cfg, H = A.H();
    const ids = Object.keys(q.stats).filter((id) => A.BY[id]);
    const tot = ids.reduce((a, id) => a + q.stats[id].n, 0), ok = ids.reduce((a, id) => a + q.stats[id].ok, 0);
    const weak = ids.filter((id) => q.stats[id].n >= 2).sort((a, b) => q.stats[a].ok / q.stats[a].n - q.stats[b].ok / q.stats[b].n).slice(0, 6);
    body.innerHTML = `<div class="fx-quiz"><h2>${A.esc(tx("h"))}</h2><p class="muted small">${A.esc(tx("sub"))}</p>
      <div class="fx-row">
        <label class="fx-f"><span class="lbl">${A.esc(tx("scope"))}</span><select id="qzAsset"><option value="">${A.esc(tx("all"))}</option>${A.ASSETS.map((a) => `<option value="${a}" ${cfg.asset === a ? "selected" : ""}>${A.esc(A.lo(A.FX.assets[a]))}</option>`).join("")}</select></label>
        <label class="fx-f"><span class="lbl">&nbsp;</span><select id="qzBook"><option value="">${A.esc(tx("all"))}</option>${H.BOOKS().map((b) => `<option value="${b.code}" ${cfg.book === b.code ? "selected" : ""}>${A.esc(A.bookShort(b.code))}</option>`).join("")}</select></label>
        <label class="fx-f fx-f-n"><span class="lbl">${A.esc(tx("count"))}</span><select id="qzN">${[5, 10, 20, 30].map((n) => `<option ${cfg.n === n ? "selected" : ""}>${n}</option>`).join("")}</select></label>
      </div>
      <div class="lbl" style="margin-top:12px">${A.esc(tx("types"))}</div>
      <div class="fx-chips">${TYPES.map((t) => `<button class="chip" data-qt="${t}" aria-pressed="${cfg.types.includes(t)}">${A.esc(tx("t_" + t))}</button>`).join("")}</div>
      <label class="check" style="margin-top:12px"><input type="checkbox" id="qzTyped" ${cfg.typed ? "checked" : ""}><span>${A.esc(tx("typed"))}</span></label>
      <p class="row" style="margin-top:16px"><button class="btn primary" id="qzStart">${A.esc(tx("start"))}</button>${weakIds().length ? `<button class="btn" id="qzWeak">${A.esc(tx("weak_go", { n: weakIds().length }))}</button>` : ""}</p>
      ${tot ? `<section class="fx-d-sec"><h3>${A.esc(tx("stats"))}</h3><p>${A.esc(tx("seen", { n: ids.length, acc: Math.round(100 * ok / tot) }))}</p>
        ${weak.length ? `<div class="lbl">${A.esc(tx("weak"))}</div><div class="fx-rel">${weak.map((id) => `<button class="chip" data-fx-open="${id}">${A.esc(A.lo(A.BY[id].n))} <span class="muted">${q.stats[id].ok}/${q.stats[id].n}</span></button>`).join("")}</div>` : ""}
        <p><button class="btn small ghost" id="qzReset">${A.esc(tx("reset"))}</button></p></section>` : ""}</div>`;
    const save = () => H.saveUI();
    body.querySelector("#qzAsset").onchange = (e) => { cfg.asset = e.target.value; save(); };
    body.querySelector("#qzBook").onchange = (e) => { cfg.book = e.target.value; save(); };
    body.querySelector("#qzN").onchange = (e) => { cfg.n = Number(e.target.value); save(); };
    body.querySelectorAll("[data-qt]").forEach((b) => (b.onclick = () => { const t = b.dataset.qt; cfg.types = cfg.types.includes(t) ? cfg.types.filter((x) => x !== t) : cfg.types.concat(t); if (!cfg.types.length) cfg.types = [t]; b.setAttribute("aria-pressed", cfg.types.includes(t)); save(); body.querySelectorAll("[data-qt]").forEach((x) => x.setAttribute("aria-pressed", cfg.types.includes(x.dataset.qt))); }));
    body.querySelector("#qzStart").onclick = () => start(body);
    body.querySelector("#qzTyped").onchange = (e) => { cfg.typed = e.target.checked; save(); };
    const wk = body.querySelector("#qzWeak"); if (wk) wk.onclick = () => start(body, weakIds());
    const rs = body.querySelector("#qzReset"); if (rs) rs.onclick = () => { if (window.confirm(tx("reset_q"))) { q.stats = {}; save(); setup(body); } };
  }
  // formulas answered wrongly most often (at least two attempts, under 80 % right), worst first
  function weakIds() { const st = qs().stats; return Object.keys(st).filter((id) => A.BY[id] && st[id].n >= 2 && st[id].ok / st[id].n < 0.8).sort((a, b) => st[a].ok / st[a].n - st[b].ok / st[b].n).slice(0, 10); }
  // typed numeric answers: right within 1 % of the exact value (or equal once rounded as the app shows it);
  // a factor-of-100 miss is reported as a %/decimal slip rather than just "wrong"
  function judge(raw, v) {
    const C = window.FXCalc; const x = C.parseNum(raw);
    if (x === null || !isFinite(x)) return { ok: false, bad: true };
    const near = (a) => Math.abs(a - v) <= Math.max(0.01 * Math.abs(v), 1e-9) || C.fmt(a, "en") === C.fmt(v, "en");
    if (near(x)) return { ok: true, x };
    return { ok: false, x, slip: near(x * 100) || near(x / 100), err: v ? Math.abs(x - v) / Math.abs(v) : null };
  }
  function start(body, only) {
    const seed = (Date.now() ^ Math.floor(Math.random() * 4294967296)) >>> 0; seedRng(seed);
    const list = build(qs().cfg, only);
    if (!list.length) { body.querySelector("#qzStart") && A.H().toast(tx("empty"), true); return; }
    RUN = { qs: list, i: 0, answers: [], typed: [], seed, typedMode: !!qs().cfg.typed };
    (window.DDCountdown || ((f) => f()))(() => { if (body.isConnected) question(body); });
  }
  function optHTML(q, o, k) {
    const key = `<span class="qz-k">${k + 1}</span>`;
    if (q.t === "kind") return key + A.esc(o.label);
    if (q.t === "num") return key + `<b>${A.esc(window.FXCalc.fmt(o.v, L()))}</b>`;
    const x = A.BY[o.id];
    if (q.t === "which") return key + `<span class="qz-f">\\(\\displaystyle ${A.esc(x.f)}\\)</span>`;
    return key + A.txt(A.lo(q.t === "use" ? x.u : x.x));
  }
  function question(body) {
    const q = RUN.qs[RUN.i]; const it = q.it; const answered = RUN.answers[RUN.i];
    let stem = "";
    if (q.t === "which") stem = `<p class="qz-stem">${A.txt(A.lo(it.u))}</p><p class="muted small">${A.esc(A.lo(A.FX.assets[it.a]))} · ${A.esc(A.lo(A.FX.purposes[it.p]))}</p>`;
    else if (q.t === "num") stem = `<p class="qz-stem"><b>${A.esc(A.lo(it.n))}</b></p><div class="fx-formula sm">\\[${A.esc(it.f)}\\]</div><div class="lbl" style="margin-top:8px">${A.esc(tx("inputs"))}</div><div class="qz-inputs">${q.nq.sp.inputs.map((i) => `<span><span class="muted">${A.esc(i[L()] || i.en)}</span> <b>${A.esc(window.FXCalc.fmt(q.nq.vals[i.id], L()))}</b></span>`).join("")}</div>`;
    else stem = `<p class="qz-stem"><b>${A.esc(A.lo(it.n))}</b></p><div class="fx-formula sm">\\[${A.esc(it.f)}\\]</div>`;
    const qtext = q.t === "num" ? tx("q_num", { out: q.nq.out[L()] || q.nq.out.en }) : tx("q_" + q.t);
    body.innerHTML = `<div class="fx-quiz"><div class="qz-top"><span class="muted small">${A.esc(tx("progress", { i: RUN.i + 1, n: RUN.qs.length }))} · ${A.esc(tx("t_" + q.t))}</span><span class="muted small">${A.esc(tx("key_hint"))}</span></div>
      <div class="qz-bar"><i style="width:${(100 * RUN.i) / RUN.qs.length}%"></i></div>
      <h3 class="qz-q">${A.esc(qtext)}</h3>${stem}
      ${q.t === "num" && RUN.typedMode ? `<div class="qz-typed"><label class="lbl" for="qzIn">${A.esc(tx("typed_lbl", { out: q.nq.out[L()] || q.nq.out.en }))}</label><div class="row"><input id="qzIn" inputmode="decimal" autocomplete="off" value="${A.esc(RUN.typed[RUN.i] ? RUN.typed[RUN.i].raw : "")}" ${answered !== undefined ? "disabled" : ""}><button class="btn primary" id="qzCheck" ${answered !== undefined ? "disabled" : ""}>${A.esc(tx("check"))}</button></div></div>` :
      `<div class="qz-opts ${q.t === "which" ? "wide" : ""}">${q.opts.map((o, k) => `<button class="qz-opt${answered !== undefined ? (k === q.ans ? " ok" : k === answered ? " bad" : " dim") : ""}" data-qa="${k}" ${answered !== undefined ? "disabled" : ""}>${optHTML(q, o, k)}</button>`).join("")}</div>`}
      <div class="qz-fb"></div></div>`;
    A.H().math(body);
    if (answered !== undefined) feedback(body, q, answered);
    body.querySelectorAll("[data-qa]").forEach((b) => (b.onclick = () => answer(body, Number(b.dataset.qa))));
    const inp = body.querySelector("#qzIn");
    if (inp && answered === undefined) {
      const go = () => { const j = judge(inp.value, q.opts[q.ans].v); if (j.bad) { inp.setAttribute("aria-invalid", "true"); inp.focus(); return; } RUN.typed[RUN.i] = Object.assign({ raw: inp.value }, j); answer(body, j.ok ? q.ans : -1); };
      body.querySelector("#qzCheck").onclick = go; inp.onkeydown = (e) => { if (e.key === "Enter") { e.preventDefault(); go(); } };
      setTimeout(() => inp.focus({ preventScroll: true }), 0);
    }
  }
  function answer(body, k) {
    if (RUN.answers[RUN.i] !== undefined) return;
    const q = RUN.qs[RUN.i]; RUN.answers[RUN.i] = k;
    const st = qs().stats; const r = (st[q.it.id] = st[q.it.id] || { n: 0, ok: 0 }); r.n++; if (k === q.ans) r.ok++; r.at = Date.now();
    A.H().saveUI();
    question(body);
  }
  function feedback(body, q, k) {
    const it = q.it; const ok = k === q.ans;
    const extra = q.t === "break" || q.t === "kind" ? (it.x ? A.lo(it.x) : A.lo(it.i)) : A.lo(it.i);
    const ty = RUN.typed[RUN.i]; const C = window.FXCalc;
    const typedNote = ty ? `<p>${A.esc(tx("typed_res", { you: C.fmt(ty.x, L()), v: C.fmt(q.opts[q.ans].v, L()) }))}${!ty.ok && ty.slip ? " " + A.esc(tx("typed_slip")) : !ty.ok && ty.err !== null ? " " + A.esc(tx("typed_err", { e: C.fmt(100 * ty.err, L()) })) : ""}</p>` : "";
    body.querySelector(".qz-fb").innerHTML = `<div class="banner qz-res ${ok ? "ok" : "bad"}"><b>${A.esc(ok ? tx("correct") : ty ? tx("typed_wrong") : tx("wrong"))}</b>${typedNote}</div>
      <div class="fx-d-sec"><p><b>${A.esc(A.lo(it.n))}</b> — ${A.txt(A.lo(it.u))}</p>${q.t !== "num" ? `<div class="fx-formula sm">\\[${A.esc(it.f)}\\]</div>` : ""}<p>${A.txt(extra)}</p>
      <div class="row"><button class="btn small ghost" data-fx-open="${it.id}">${A.esc(tx("open"))}</button></div></div>
      <p><button class="btn primary" id="qzNext">${A.esc(RUN.i + 1 < RUN.qs.length ? tx("next") : tx("finish"))}</button></p>`;
    A.H().math(body.querySelector(".qz-fb"));
    const nx = body.querySelector("#qzNext"); nx.onclick = () => { RUN.i++; if (RUN.i >= RUN.qs.length) { RUN.done = true; results(body); } else question(body); }; nx.focus({ preventScroll: true });
  }
  function results(body) {
    const n = RUN.qs.length, okN = RUN.qs.filter((q, i) => RUN.answers[i] === q.ans).length;
    const miss = RUN.qs.filter((q, i) => RUN.answers[i] !== q.ans).map((q) => q.it.id).filter((v, i, a) => a.indexOf(v) === i);
    body.innerHTML = `<div class="fx-quiz"><h2>${A.esc(tx("score", { ok: okN, n }))}</h2><div class="qz-bar big"><i style="width:${(100 * okN) / n}%"></i></div>
      <h3>${A.esc(tx("missed"))}</h3>${miss.length ? `<div class="fx-rel">${miss.map((id) => `<button class="chip" data-fx-open="${id}">${A.esc(A.lo(A.BY[id].n))}</button>`).join("")}</div>` : `<p class="muted">${A.esc(tx("none_missed"))}</p>`}
      <p class="row" style="margin-top:16px">${miss.length ? `<button class="btn primary" id="qzRetry">${A.esc(tx("retry"))}</button>` : ""}<button class="btn" id="qzAgain">${A.esc(tx("again"))}</button></p></div>`;
    const rt = body.querySelector("#qzRetry"); if (rt) rt.onclick = () => start(body, miss);
    body.querySelector("#qzAgain").onclick = () => { RUN = null; setup(body); };
  }
  document.addEventListener("keydown", (e) => {
    if (!A || !RUN || RUN.done || A.H().route() !== "formulas" || A.st().tab !== "quiz" || A.st().open) return;
    const t = e.target; if (t && (t.tagName === "INPUT" || t.tagName === "TEXTAREA" || t.tagName === "SELECT" || t.isContentEditable)) return;
    const body = document.querySelector(".fx-body"); if (!body) return;
    const q = RUN.qs[RUN.i]; if (!q) return;
    if (/^[1-4]$/.test(e.key) && RUN.answers[RUN.i] === undefined && Number(e.key) <= q.opts.length) { e.preventDefault(); answer(body, Number(e.key) - 1); }
    else if (e.key === "Enter" && RUN.answers[RUN.i] !== undefined) { const nx = body.querySelector("#qzNext"); if (nx && document.activeElement !== nx) { e.preventDefault(); nx.click(); } }
  });
  // 1.8.0: one question inside a Practice session (from fx.js API); counts in the quiz statistics only
  let MINI_KEYS = null;
  function mini(body, id, api, done) {
    A = api; const it = A.BY[id]; if (!it) return false;
    const can = TYPES.filter((t) => canAsk(it, t)); if (!can.length) return false;
    let q = null; for (const t of shuffle(can.filter((x) => x !== "kind")).concat(can.includes("kind") ? ["kind"] : [])) { q = makeQ(it, t); if (q) break; }
    if (!q) return false;
    let ans;
    const finish = () => { if (MINI_KEYS) { document.removeEventListener("keydown", MINI_KEYS, true); MINI_KEYS = null; } done(); };
    const draw = () => {
      let stem = "";
      if (q.t === "which") stem = `<p class="qz-stem">${A.txt(A.lo(it.u))}</p>`;
      else if (q.t === "num") stem = `<p class="qz-stem"><b>${A.esc(A.lo(it.n))}</b></p><div class="fx-formula sm">\\[${A.esc(it.f)}\\]</div><div class="lbl" style="margin-top:8px">${A.esc(tx("inputs"))}</div><div class="qz-inputs">${q.nq.sp.inputs.map((i) => `<span><span class="muted">${A.esc(i[L()] || i.en)}</span> <b>${A.esc(window.FXCalc.fmt(q.nq.vals[i.id], L()))}</b></span>`).join("")}</div>`;
      else stem = `<p class="qz-stem"><b>${A.esc(A.lo(it.n))}</b></p><div class="fx-formula sm">\\[${A.esc(it.f)}\\]</div>`;
      const qtext = q.t === "num" ? tx("q_num", { out: q.nq.out[L()] || q.nq.out.en }) : tx("q_" + q.t);
      const okNow = ans !== undefined && ans === q.ans;
      body.innerHTML = `<div class="fx-quiz mini"><div class="qz-top"><span class="tag st-note">${A.esc(tx("mini_h"))}</span><span class="muted small">${A.esc(tx("mini_sub"))}</span></div>
        <h3 class="qz-q">${A.esc(qtext)}</h3>${stem}
        <div class="qz-opts ${q.t === "which" ? "wide" : ""}">${q.opts.map((o, k) => `<button class="qz-opt${ans !== undefined ? (k === q.ans ? " ok" : k === ans ? " bad" : " dim") : ""}" data-mq="${k}" ${ans !== undefined ? "disabled" : ""}>${optHTML(q, o, k)}</button>`).join("")}</div>
        ${ans !== undefined ? `<div class="banner qz-res ${okNow ? "ok" : "bad"}"><b>${A.esc(okNow ? tx("correct") : tx("wrong"))}</b></div><div class="fx-d-sec"><p><b>${A.esc(A.lo(it.n))}</b>${it.u ? " — " + A.txt(A.lo(it.u)) : ""}</p>${q.t !== "num" && q.t !== "which" ? "" : `<div class="fx-formula sm">\\[${A.esc(it.f)}\\]</div>`}${it.i ? `<p>${A.txt(A.lo(it.i))}</p>` : ""}</div>` : ""}
        <p class="row" style="margin-top:12px">${ans !== undefined ? `<button class="btn primary" id="mqNext">${A.esc(tx("cont"))} <kbd>Enter</kbd></button><button class="btn ghost small" data-fx-open="${A.esc(it.id)}">${A.esc(tx("open"))}</button>` : `<button class="btn ghost small" id="mqSkip">${A.esc(L() === "tr" ? "Geç" : "Skip")}</button>`}</p></div>`;
      A.H().math(body);
      body.querySelectorAll("[data-mq]").forEach((b) => (b.onclick = () => pick(Number(b.dataset.mq))));
      const nx = body.querySelector("#mqNext"); if (nx) { nx.onclick = finish; nx.focus({ preventScroll: true }); }
      const sk = body.querySelector("#mqSkip"); if (sk) sk.onclick = finish;
      const op = body.querySelector("[data-fx-open]"); if (op) op.onclick = () => { finish(); A.open(it.id); };
    };
    const pick = (k) => { if (ans !== undefined) return; ans = k; const st = qs().stats; const r = (st[it.id] = st[it.id] || { n: 0, ok: 0 }); r.n++; if (k === q.ans) r.ok++; r.at = Date.now(); A.H().saveUI(); draw(); };
    if (MINI_KEYS) document.removeEventListener("keydown", MINI_KEYS, true);
    MINI_KEYS = (e) => {
      if (!body.isConnected) { document.removeEventListener("keydown", MINI_KEYS, true); MINI_KEYS = null; return; }
      const tg = e.target; if (tg && (tg.tagName === "INPUT" || tg.tagName === "TEXTAREA" || tg.tagName === "SELECT")) return;
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      if (ans === undefined && /^[1-4]$/.test(e.key) && Number(e.key) <= q.opts.length) { e.preventDefault(); e.stopPropagation(); pick(Number(e.key) - 1); }
      else if (ans !== undefined && e.key === "Enter") { e.preventDefault(); e.stopPropagation(); finish(); }
    };
    document.addEventListener("keydown", MINI_KEYS, true);
    draw();
    return true;
  }
  window.DDFxQuiz = { mini, label: (lang) => (S[lang] || S.en).tab, view, _build: (cfg, only, seed) => { if (seed !== undefined) seedRng(seed); return build(Object.assign({ n: 10, types: TYPES, asset: "", book: "" }, cfg), only); } };
})();
