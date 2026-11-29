// ✦ AI layer for Delta Deck: per-card AI buttons, free questions with follow-ups,
// "ask about the selection", answer length control and a combine mode.
// Calls go through window.neftciAI (preload → main process → Claude API with the user's own key).
(function () {
  "use strict";
  const STORE = "neftci_ai_v1";
  const MODELS = [
    ["claude-sonnet-5-5", { en: "Sonnet 5.5 — balanced (default)", tr: "Sonnet 5.5 — dengeli (varsayılan)" }],
    ["claude-haiku-5-5", { en: "Haiku 5.5 — fastest, cheapest", tr: "Haiku 5.5 — en hızlı, en ucuz" }],
    ["claude-opus-5-5", { en: "Opus 5.5 — strongest", tr: "Opus 5.5 — en güçlü" }],
  ];
  const ACTIONS = [
    ["explain", { en: "Explain more", tr: "Daha fazla açıkla" }, "Explain this more deeply than the card does: build it up step by step, define every technical term, and show how it follows from the book's logic (cash-flow diagram / contract equation where relevant)."],
    ["intuition", { en: "Intuition", tr: "Sezgi" }, "Give the intuition: a mental picture of what is really going on, why it makes sense, what drives the result, one good analogy, and what happens when a key input moves. Light on formalism."],
    ["formula", { en: "Break down the formula", tr: "Formülü parçala" }, "Break down every formula involved: each symbol with its meaning and units, where each term comes from, a short derivation, limiting cases and a quick sanity check. If the card has no formula, write the contract equation or cash-flow equation instead and dissect that."],
    ["example", { en: "Worked example", tr: "Sayısal örnek" }, "Work one realistic numerical example end to end, showing every step and the arithmetic in LaTeX, then interpret the result. Label the numbers as illustrative and double-check the arithmetic."],
    ["real", { en: "Real world & Turkey", tr: "Gerçek dünya & Türkiye" }, "Give the real-world counterpart: who uses this today and why, one concrete market example, and how it maps to Turkish markets (VİOP, BİST, Takasbank, TCMB, TLREF, DİBS, bank products) where relevant. Every current-world fact must come from a source you cite; if you cannot verify something, say so."],
    ["purpose", { en: "What's it for?", tr: "Ne işe yarar?" }, "Explain what it is for: the problem it solves, who needs it, what would go wrong without it, and where it sits in the chapter's argument."],
    ["compare", { en: "Compare (vs)", tr: "Karşılaştır (vs)" }, "Compare it with the closest related concepts or products from the book: a compact Markdown table of the differences, then when to use which."],
    ["mainpoints", { en: "Main points", tr: "Ana noktalar" }, "List the main points, numbered, each a bold headline sentence followed by 1–2 sentences."],
    ["brief", { en: "TL;DR", tr: "Kısaca" }, "Give a TL;DR in at most 3 sentences."],
    ["mistakes", { en: "Common mistakes", tr: "Sık hatalar" }, "List the common mistakes and traps (conceptual errors, sign/direction mix-ups, day-count and quoting conventions, misuse in practice), each with how to avoid it."],
    ["quiz", { en: "Quiz me", tr: "Beni test et" }, "Quiz me: write 4 questions of increasing difficulty (at least one numerical, one 'what happens if…'). List all questions first; then put the answers with short explanations under a final heading named 'Answers' (or 'Cevaplar' in Turkish)."],
    ["hook", { en: "Make it stick", tr: "Akılda kalsın" }, "Give a short memorable story, image or mnemonic that makes this stick, then a one-line recap of the key formula or idea."],
  ];
  const ACT = Object.fromEntries(ACTIONS.map((a) => [a[0], a]));
  const NO_LEN = new Set(["brief"]);
  const LEN = {
    short: { en: "Short", tr: "Kısa", rule: "Keep it short: roughly 80–150 words.", tok: 1500 },
    medium: { en: "Medium", tr: "Orta", rule: "Medium length: roughly 250–450 words.", tok: 3000 },
    long: { en: "Long", tr: "Uzun", rule: "Be thorough: up to roughly 900 words, go deep.", tok: 7000 },
  };
  const TXT = {
    en: {
      title: "✦ Ask AI", scope: "1 · AI reads", buttons: "2 · AI buttons", ask: "3 · Ask your own question",
      s_card: "This card", s_sel: "Selection", s_ch: "Whole chapter", combine: "Combine", combine_hint: "Tick the buttons you want in one answer",
      run: "One answer", clear: "Clear", ph: "Ask anything about this card… (Enter = send, Shift+Enter = new line)",
      ph_sel: "Ask about the selected text…", send: "Send", stop: "Stop", redo: "Redo", shorter: "Shorter", longer: "Longer", copy: "Copy", del: "Delete",
      copied: "Copied", thinking: "Thinking…", searching: "Searching the web", sources: "Sources", nokey: "Add your Claude API key in Settings → AI to use these buttons.",
      to_settings: "Open Settings", sel_none: "Select some text on the card first, then press ✦ Ask.", bubble: "✦ Ask",
      e_key: "The API key was rejected. Check it in Settings → AI.", e_rate: "Rate limit reached. Wait a moment and try again.",
      e_net: "Couldn't reach the Claude API. Check your internet connection.", e_gen: "Claude API error", stopped: "Stopped.", cut: "The answer was cut off. Press Redo or Longer.",
      you: "You", clear_thread: "Clear this card's AI answers",
      // settings
      set_h: "✦ AI assistant", set_p: "The AI buttons call Claude with your own Anthropic API key. The key is stored encrypted on this computer and is never put into exports.",
      key: "Claude API key", key_ph: "sk-ant-…", key_save: "Save key", key_del: "Remove key", key_ok: "Key saved", key_has: "Key saved (ending …", key_none: "No key yet. Create one at console.anthropic.com → API keys.",
      model: "Model", web: "Let the AI search the web for current facts and cite sources", len: "Default answer length", test: "Test connection", test_ok: "Connection works ✓",
      dev: "AI is only available in the desktop app.",
    },
    tr: {
      title: "✦ AI'a sor", scope: "1 · AI neyi okusun", buttons: "2 · AI tuşları", ask: "3 · Kendi sorunu sor",
      s_card: "Bu kart", s_sel: "Seçim", s_ch: "Tüm bölüm", combine: "Birleştir", combine_hint: "Tek cevapta istediğin tuşları işaretle",
      run: "Tek cevap", clear: "Temizle", ph: "Bu kart hakkında ne istersen sor… (Enter = gönder, Shift+Enter = yeni satır)",
      ph_sel: "Seçtiğin metin hakkında sor…", send: "Gönder", stop: "Durdur", redo: "Yeniden", shorter: "Kısalt", longer: "Uzat", copy: "Kopyala", del: "Sil",
      copied: "Kopyalandı", thinking: "Düşünüyor…", searching: "Webde arıyor", sources: "Kaynaklar", nokey: "Bu tuşları kullanmak için Ayarlar → AI bölümüne Claude API anahtarını ekle.",
      to_settings: "Ayarları aç", sel_none: "Önce karttan bir metin seç, sonra ✦ Sor'a bas.", bubble: "✦ Sor",
      e_key: "API anahtarı reddedildi. Ayarlar → AI'dan kontrol et.", e_rate: "İstek sınırına takıldı. Biraz bekleyip tekrar dene.",
      e_net: "Claude API'ye ulaşılamadı. İnternet bağlantını kontrol et.", e_gen: "Claude API hatası", stopped: "Durduruldu.", cut: "Cevap yarıda kesildi. Yeniden ya da Uzat'a bas.",
      you: "Sen", clear_thread: "Bu kartın AI cevaplarını temizle",
      set_h: "✦ Yapay zekâ asistanı", set_p: "AI tuşları Claude'u senin Anthropic API anahtarınla çağırır. Anahtar bu bilgisayarda şifreli saklanır ve dışa aktarmaya hiç girmez.",
      key: "Claude API anahtarı", key_ph: "sk-ant-…", key_save: "Anahtarı kaydet", key_del: "Anahtarı sil", key_ok: "Anahtar kaydedildi", key_has: "Anahtar kayıtlı (sonu …", key_none: "Henüz anahtar yok. console.anthropic.com → API keys bölümünden oluştur.",
      model: "Model", web: "AI güncel bilgiler için webde arama yapsın ve kaynak göstersin", len: "Varsayılan cevap uzunluğu", test: "Bağlantıyı test et", test_ok: "Bağlantı çalışıyor ✓",
      dev: "AI yalnızca masaüstü uygulamasında çalışır.",
    },
  };

  let H = null; // helpers from app.js
  const L = () => H.L();
  const tx = (k) => TXT[L()][k] || TXT.en[k] || k;
  const lab = (o) => o[L()] || o.en;
  const api = () => window.neftciAI || null;

  // ---------- persistent state ----------
  let ST = loadState();
  function loadState() {
    try {
      const s = JSON.parse(localStorage.getItem(STORE) || "{}");
      return Object.assign({ cfg: { model: MODELS[0][0], web: true, len: "medium", open: true }, threads: {} }, s, { cfg: Object.assign({ model: MODELS[0][0], web: true, len: "medium", open: true }, s.cfg || {}) });
    } catch (e) { return { cfg: { model: MODELS[0][0], web: true, len: "medium", open: true }, threads: {} }; }
  }
  function saveState() {
    try {
      const out = { cfg: ST.cfg, threads: {} };
      let n = 0;
      const ids = Object.keys(ST.threads).sort((a, b) => (ST.threads[b].ts || 0) - (ST.threads[a].ts || 0));
      for (const id of ids) {
        const items = ST.threads[id].items.filter((x) => x.status === "done").map((x) => ({ k: x.k, act: x.act, acts: x.acts, len: x.len, scope: x.scope, sel: x.sel, q: x.q, md: x.md, src: x.src }));
        if (!items.length) continue;
        out.threads[id] = { ts: ST.threads[id].ts, items };
        if ((n += items.length) > 400) break;
      }
      localStorage.setItem(STORE, JSON.stringify(out));
    } catch (e) {}
  }
  const thread = (id) => (ST.threads[id] = ST.threads[id] || { ts: Date.now(), items: [] });
  const UI = {}; // per-card transient UI state: scope, sel, combo
  const ui = (id) => (UI[id] = UI[id] || { scope: "card", sel: "", combo: null });
  let keyState = { has: false };
  function refreshKey() { if (!api()) return Promise.resolve(); return api().keyStatus().then((s) => { keyState = s || { has: false }; }); }

  // ---------- text helpers ----------
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  function plain(html) {
    if (!html) return "";
    return String(html).replace(/<br\s*\/?>/gi, "\n").replace(/<\/(p|li|div|tr|h\d)>/gi, "\n").replace(/<li>/gi, "• ").replace(/<[^>]+>/g, "")
      .replace(/&nbsp;/g, " ").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&").replace(/[ \t]+\n/g, "\n").replace(/\n{3,}/g, "\n\n").trim();
  }

  // Minimal Markdown → HTML that leaves LaTeX untouched for KaTeX.
  function md2html(src) {
    const maths = [];
    const keep = (m) => { maths.push(m); return "\u0000" + (maths.length - 1) + "\u0000"; };
    let s = String(src || "");
    s = s.replace(/\$\$([\s\S]+?)\$\$/g, (_, m) => keep("\\[" + m + "\\]"))
      .replace(/\\\[([\s\S]+?)\\\]/g, (m) => keep(m))
      .replace(/\\\(([\s\S]+?)\\\)/g, (m) => keep(m))
      .replace(/(^|[^\\\w])\$([^\s$][^$\n]*?[^\s\\$]|[^\s$])\$(?!\d)/g, (_, pre, m) => pre + keep("\\(" + m + "\\)"));
    const inline = (t) => esc(t)
      .replace(/`([^`]+)`/g, "<code>$1</code>")
      .replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>")
      .replace(/(^|[^*\w])\*([^*\n]+)\*(?!\w)/g, "$1<i>$2</i>")
      .replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
    const lines = s.split("\n");
    const out = [];
    let i = 0;
    while (i < lines.length) {
      const ln = lines[i];
      if (/^\s*```/.test(ln)) {
        const buf = []; i++;
        while (i < lines.length && !/^\s*```/.test(lines[i])) buf.push(lines[i++]);
        i++; out.push("<pre><code>" + esc(buf.join("\n")) + "</code></pre>"); continue;
      }
      let m;
      if ((m = ln.match(/^\s*(#{1,6})\s+(.*)$/))) { const lv = Math.min(6, m[1].length + 2); out.push(`<h${lv}>${inline(m[2])}</h${lv}>`); i++; continue; }
      if (/^\s*(---|\*\*\*|___)\s*$/.test(ln)) { out.push("<hr>"); i++; continue; }
      if (/^\s*\|.*\|\s*$/.test(ln) && i + 1 < lines.length && /^\s*\|?\s*:?-{2,}/.test(lines[i + 1])) {
        const row = (r) => r.trim().replace(/^\||\|$/g, "").split("|").map((c) => c.trim());
        const head = row(ln); i += 2; const body = [];
        while (i < lines.length && /^\s*\|.*\|\s*$/.test(lines[i])) body.push(row(lines[i++]));
        out.push(`<table><thead><tr>${head.map((c) => `<th>${inline(c)}</th>`).join("")}</tr></thead><tbody>${body.map((r) => `<tr>${r.map((c) => `<td>${inline(c)}</td>`).join("")}</tr>`).join("")}</tbody></table>`);
        continue;
      }
      if (/^\s*>\s?/.test(ln)) { const buf = []; while (i < lines.length && /^\s*>\s?/.test(lines[i])) buf.push(lines[i++].replace(/^\s*>\s?/, "")); out.push(`<blockquote>${inline(buf.join(" "))}</blockquote>`); continue; }
      if (/^\s*([-*•]|\d+[.)])\s+/.test(ln)) {
        const ordered = /^\s*\d+[.)]\s+/.test(ln); const items = [];
        while (i < lines.length && /^\s*([-*•]|\d+[.)])\s+/.test(lines[i])) {
          let it = lines[i++].replace(/^\s*([-*•]|\d+[.)])\s+/, "");
          while (i < lines.length && /^\s{2,}\S/.test(lines[i]) && !/^\s*([-*•]|\d+[.)])\s+/.test(lines[i])) it += " " + lines[i++].trim();
          items.push(`<li>${inline(it)}</li>`);
        }
        out.push(ordered ? `<ol>${items.join("")}</ol>` : `<ul>${items.join("")}</ul>`); continue;
      }
      if (!ln.trim()) { i++; continue; }
      const buf = [];
      while (i < lines.length && lines[i].trim() && !/^\s*(#{1,6}\s|```|>|\|.*\||([-*•]|\d+[.)])\s+)/.test(lines[i])) buf.push(lines[i++]);
      if (!buf.length) buf.push(lines[i++]);
      out.push(`<p>${inline(buf.join("\n")).replace(/\n/g, "<br>")}</p>`);
    }
    return out.join("").replace(/\u0000(\d+)\u0000/g, (_, k) => esc(maths[+k]));
  }

  // ---------- prompts ----------
  function systemPrompt() {
    const tr = L() === "tr";
    return [
      "You are a tutor inside a study app for " + ((H.BOOK && H.BOOK.prompt) || "Salih N. Neftci, \"Principles of Financial Engineering\" (2nd ed., 2008)") + ". The learner is a capital-markets practitioner in Istanbul (VİOP derivatives, BİST equities, fixed income, structured products), so explain at practitioner level without dumbing down.",
      tr ? "Answer in natural, fluent Turkish. Keep standard market terms in English where Turkish practitioners use them (swap, forward, delta, carry…)." : "Answer in English.",
      "Write every formula and symbol in LaTeX using \\( … \\) inline and \\[ … \\] for display. Never use $ as a math delimiter.",
      "Use Markdown: short paragraphs, bullet or numbered lists, **bold** for key ideas, ### headings only when the answer has several parts, tables when comparing.",
      "Stay grounded in the card and the book; say explicitly when you go beyond the book. Market facts in the book date from around " + ((H.BOOK && H.BOOK.year) || 2008) + ": label them as book-era.",
      "For any current-world fact (rates, rules, contract specs, settlement cycles, dates, institutions, prices) use web search when it is available and cite the source. If you cannot verify a fact, say " + (tr ? "\"bilmiyorum, kontrol etmek gerekiyor\"" : "\"I don't know — this needs checking\"") + " instead of guessing.",
      "When you invent numbers for an example, say they are illustrative and check the arithmetic. Do not start with filler like 'Great question'.",
    ].join("\n");
  }
  function cardContext(c, scope, sel) {
    const ch = H.DATA.chapters.find((x) => x.no === c.ch);
    const lines = [];
    if (scope === "chapter" && ch) {
      lines.push(`<chapter title="${H.chLabel(c.ch)} · ${H.loc(ch.title)}" pages="${ch.pages || ""}">`);
      ch.cards.forEach((k, i) => lines.push(`[${i + 1}] Q: ${plain(H.loc(k.q))}\nA: ${plain(H.loc(k.a))}`));
      lines.push("</chapter>");
      lines.push(`The learner is currently on card ${c.idx + 1} of this chapter.`);
    }
    lines.push(`<card chapter="${H.chLabel(c.ch)} · ${H.chTitle(c.ch)}" source="${(H.BOOK && H.BOOK.cite) || "Neftci (2008)"}, ${plain(H.loc(c.src))}">`);
    lines.push("Question: " + plain(H.loc(c.q)));
    lines.push("Answer: " + plain(H.loc(c.a)));
    const ex = plain(H.loc(c.ex)); if (ex) lines.push("Note: " + ex);
    const d = c.d && (c.d[L()] || c.d.tr || c.d.en);
    if (d) {
      const parts = [];
      ["intu", "simple", "real", "use", "hook"].forEach((k) => d[k] && parts.push(`${k}: ${plain(d[k])}`));
      if (d.sym) parts.push("symbols: " + d.sym.map((x) => `\\(${x[0]}\\) = ${plain(x[1])}`).join("; "));
      if (d.steps) parts.push("steps: " + d.steps.map(plain).join(" | "));
      lines.push("Deep dive: " + parts.join("\n"));
    }
    lines.push("</card>");
    if (scope === "sel" && sel) lines.push(`<selection>\n${sel}\n</selection>\nFocus on the selected passage.`);
    let s = lines.join("\n");
    if (s.length > 150000) s = s.slice(0, 150000) + "\n…";
    return s;
  }
  function lenRule(len, prev) {
    if (!len) return "";
    let r = "\n\nLength: " + LEN[len].rule;
    if (prev) r += "\nRewrite your previous answer below to this length, keeping its content and corrections:\n<previous>\n" + prev + "\n</previous>";
    return r;
  }

  // ---------- running requests ----------
  let seq = 0;
  function cardById(id) { return H.BY_ID[id]; }
  function run(cid, spec) {
    // spec: {k:'act'|'ask'|'combo', act, acts, len, q, scope, sel, prev}
    const c = cardById(cid); if (!c) return;
    const th = thread(cid); th.ts = Date.now();
    const item = Object.assign({ id: "i" + Date.now().toString(36) + (seq++), md: "", src: [], status: "stream", searching: "" }, spec);
    th.items.push(item);
    paintThread(cid);
    scrollTo(cid, item.id);
    if (!api()) { item.status = "error"; item.err = tx("dev"); paintItem(cid, item); return; }
    const ctx = cardContext(c, spec.scope, spec.sel);
    let messages;
    if (spec.k === "ask") {
      // follow-ups: earlier finished questions on this card become the conversation history
      const hist = th.items.filter((x) => x !== item && x.k === "ask" && x.status === "done").slice(-5);
      messages = [];
      hist.forEach((h, j) => {
        messages.push({ role: "user", content: (j === 0 ? ctx + "\n\n" : "") + h.q });
        messages.push({ role: "assistant", content: h.md || "…" });
      });
      messages.push({ role: "user", content: (hist.length ? (spec.scope !== "card" ? ctx + "\n\n" : "") : ctx + "\n\n") + spec.q + lenRule(spec.len) });
    } else {
      let instr;
      if (spec.k === "combo") instr = "Answer in ONE response with a ### section for each of these, in this order:\n" + spec.acts.map((a) => `- ${lab(ACT[a][1])}: ${ACT[a][2]}`).join("\n");
      else instr = ACT[spec.act][2];
      messages = [{ role: "user", content: ctx + "\n\nTask: " + instr + lenRule(spec.len, spec.prev) }];
    }
    const body = { model: ST.cfg.model, max_tokens: spec.len ? LEN[spec.len].tok + (spec.k === "combo" ? 3000 : 0) : 1500, system: systemPrompt(), messages };
    if (ST.cfg.web) body.tools = [{ type: "web_search_20250305", name: "web_search", max_uses: 3 }];
    let timer = null;
    const flush = () => { timer = null; paintItem(cid, item); };
    item.req = "r" + Date.now().toString(36) + (seq++);
    api().start(item.req, body, (type, data) => {
      if (type === "text") { item.md += data; item.searching = ""; if (!timer) timer = setTimeout(flush, 90); }
      else if (type === "search") { item.searching = data || " "; paintItem(cid, item); }
      else if (type === "cite" || type === "results") {
        (Array.isArray(data) ? (type === "cite" ? data : []) : [data]).forEach((s) => { if (s && s.url && !item.src.some((x) => x.url === s.url)) item.src.push({ url: s.url, title: s.title || s.url }); });
      } else if (type === "stop") { if (data === "max_tokens" || data === "pause_turn") item.cut = true; }
      else if (type === "done") { item.status = "done"; clearTimeout(timer); paintItem(cid, item); saveState(); }
      else if (type === "error") {
        clearTimeout(timer);
        item.status = data && data.aborted && item.md ? "done" : "error";
        if (data && data.aborted) item.err = tx("stopped");
        else if (data && data.code === "nokey") { item.err = tx("nokey"); keyState = { has: false }; }
        else if (data && (data.status === 401 || data.status === 403)) item.err = tx("e_key");
        else if (data && data.status === 429) item.err = tx("e_rate");
        else if (data && data.status) item.err = `${tx("e_gen")} ${data.status}: ${data.message || ""}`;
        else item.err = tx("e_net") + (data && data.message ? ` (${data.message})` : "");
        paintItem(cid, item); saveState();
      }
    });
  }

  // ---------- rendering ----------
  function block(c) {
    const u = ui(c.id);
    const has = keyState.has;
    const scopeBtn = (k, label) => `<button class="ai-chip${u.scope === k ? " on" : ""}" data-ai="scope" data-v="${k}">${label}</button>`;
    const btns = ACTIONS.map((a) => `<button class="ai-tool${u.combo && u.combo.includes(a[0]) ? " picked" : ""}" data-ai="act" data-v="${a[0]}">${esc(lab(a[1]))}<span class="ai-tick">✓</span></button>`).join("");
    const lenSeg = Object.keys(LEN).map((k) => `<button class="${ST.cfg.len === k ? "on" : ""}" data-ai="len" data-v="${k}">${LEN[k][L()]}</button>`).join("");
    return `<details class="ai" data-cid="${c.id}" ${ST.cfg.open ? "open" : ""}>
      <summary>${tx("title")}</summary>
      ${has || !api() ? "" : `<div class="ai-nokey">${tx("nokey")} <button class="ghost small" data-ai="settings">${tx("to_settings")}</button></div>`}
      ${api() ? "" : `<div class="ai-nokey">${tx("dev")}</div>`}
      <div class="ai-row"><span class="ai-l">${tx("scope")}</span>${scopeBtn("card", tx("s_card"))}${scopeBtn("sel", tx("s_sel"))}${scopeBtn("chapter", tx("s_ch"))}</div>
      <div class="ai-selq"${u.scope === "sel" ? "" : " hidden"}>${u.sel ? "❝ " + esc(u.sel.length > 280 ? u.sel.slice(0, 280) + "…" : u.sel) : `<span class="muted">${tx("sel_none")}</span>`}</div>
      <div class="ai-row"><span class="ai-l">${tx("buttons")}</span><span class="ai-spacer"></span>
        <span class="ai-seg">${lenSeg}</span>
        <label class="ai-switch"><input type="checkbox" data-ai="combine" ${u.combo ? "checked" : ""}><span class="sw"></span>${tx("combine")}</label></div>
      <div class="ai-tools${u.combo ? " combining" : ""}">${btns}</div>
      <div class="ai-combo"${u.combo ? "" : " hidden"}>${comboBar(u)}</div>
      <div class="ai-thread"></div>
      <div class="ai-l ai-l2">${tx("ask")}</div>
      <div class="ai-ask"><textarea rows="2" placeholder="${esc(u.scope === "sel" ? tx("ph_sel") : tx("ph"))}"></textarea><button class="primary" data-ai="send">${tx("send")}</button></div>
    </details>`;
  }
  function comboBar(u) {
    if (!u.combo) return "";
    const n = u.combo.length;
    return `<span class="ai-combo-t">${n ? u.combo.map((a) => esc(lab(ACT[a][1]))).join(" + ") : tx("combine_hint")}</span>
      <button class="primary small" data-ai="combo-run" ${n ? "" : "disabled"}>${tx("run")}${n > 1 ? ` (${n})` : ""}</button>
      ${n ? `<button class="ghost small" data-ai="combo-clear">${tx("clear")}</button>` : ""}`;
  }
  function itemLabel(it) {
    if (it.k === "ask") return tx("you");
    if (it.k === "combo") return it.acts.map((a) => lab(ACT[a][1])).join(" + ");
    return lab(ACT[it.act][1]);
  }
  const scopeName = (s) => ({ card: tx("s_card"), sel: tx("s_sel"), chapter: tx("s_ch") }[s] || "");
  function itemHTML(it) {
    const meta = [scopeName(it.scope), it.len ? LEN[it.len][L()] : ""].filter(Boolean).join(" · ");
    const live = it.status === "stream";
    const tools = live ? `<button class="ghost small" data-ai="stop" data-i="${it.id}">■ ${tx("stop")}</button>`
      : `${it.k !== "ask" && it.len ? `<button class="ghost small" data-ai="relen" data-d="-1" data-i="${it.id}" ${it.len === "short" ? "disabled" : ""}>${tx("shorter")}</button><button class="ghost small" data-ai="relen" data-d="1" data-i="${it.id}" ${it.len === "long" ? "disabled" : ""}>${tx("longer")}</button>` : ""}
        <button class="ghost small" data-ai="redo" data-i="${it.id}" title="${tx("redo")}">↻</button>
        <button class="ghost small" data-ai="copy" data-i="${it.id}" title="${tx("copy")}">⧉</button>
        <button class="ghost small" data-ai="del" data-i="${it.id}" title="${tx("del")}">✕</button>`;
    const body = it.md ? md2html(it.md) : live ? "" : "";
    const status = live ? `<div class="ai-status"><span class="ai-spin"></span>${it.searching ? tx("searching") + (it.searching.trim() ? `: “${esc(it.searching)}”` : "") + "…" : tx("thinking")}</div>` : "";
    const src = it.src && it.src.length ? `<div class="ai-src"><span>${tx("sources")}:</span>${it.src.map((s, j) => `<a href="${esc(s.url)}" target="_blank" rel="noopener">${j + 1}. ${esc(s.title)}</a>`).join("")}</div>` : "";
    const err = it.err ? `<div class="ai-err">${esc(it.err)}</div>` : "";
    const cut = it.cut && it.status === "done" ? `<div class="ai-err">${tx("cut")}</div>` : "";
    return `<div class="ai-item${it.k === "ask" ? " ask" : ""}" id="ai-${it.id}">
      <div class="ai-item-h"><b>${esc(itemLabel(it))}</b><span class="muted small">${esc(meta)}</span><span class="ai-spacer"></span>${tools}</div>
      ${it.k === "ask" ? `<div class="ai-q">${it.sel && it.scope === "sel" ? `<div class="ai-quote">❝ ${esc(it.sel.length > 200 ? it.sel.slice(0, 200) + "…" : it.sel)}</div>` : ""}${esc(it.q)}</div>` : ""}
      ${status}<div class="ai-md">${body}</div>${err}${cut}${src}</div>`;
  }
  function boxes(cid) { return Array.from(document.querySelectorAll(`.ai[data-cid="${cid}"]`)); }
  function paintThread(cid) {
    const th = ST.threads[cid];
    boxes(cid).forEach((b) => {
      const tEl = b.querySelector(".ai-thread");
      tEl.innerHTML = th ? th.items.map(itemHTML).join("") : "";
      H.math(tEl);
    });
  }
  function paintItem(cid, it) {
    boxes(cid).forEach((b) => {
      const old = b.querySelector("#ai-" + it.id);
      if (!old) { paintThread(cid); return; }
      const wrap = document.createElement("div"); wrap.innerHTML = itemHTML(it);
      const nu = wrap.firstElementChild; old.replaceWith(nu); H.math(nu);
    });
  }
  function scrollTo(cid, iid) {
    const n = document.querySelector(`.ai[data-cid="${cid}"] #ai-${iid}`);
    if (n) n.scrollIntoView({ block: "nearest", behavior: "smooth" });
  }
  function repaintHead(cid) {
    boxes(cid).forEach((b) => {
      const c = cardById(cid); const tmp = document.createElement("div"); tmp.innerHTML = block(c);
      const nu = tmp.firstElementChild;
      const ta = b.querySelector("textarea"); const v = ta ? ta.value : "";
      nu.open = b.open; b.replaceWith(nu);
      nu.querySelector("textarea").value = v;
      paintThread(cid);
    });
  }
  // after app.js inserts cards into the page
  function mount(root) {
    (root || document).querySelectorAll(".ai[data-cid]").forEach((b) => {
      const cid = b.dataset.cid; const th = ST.threads[cid];
      if (th) { b.querySelector(".ai-thread").innerHTML = th.items.map(itemHTML).join(""); H.math(b.querySelector(".ai-thread")); }
    });
  }

  // ---------- events ----------
  function findItem(cid, iid) { const th = ST.threads[cid]; return th && th.items.find((x) => x.id === iid); }
  function send(box) {
    const cid = box.dataset.cid; const u = ui(cid);
    const ta = box.querySelector("textarea"); const q = ta.value.trim(); if (!q) return;
    ta.value = "";
    run(cid, { k: "ask", q, len: null, scope: u.scope === "sel" && !u.sel ? "card" : u.scope, sel: u.scope === "sel" ? u.sel : "" });
  }
  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-ai]"); if (!b) return;
    const box = b.closest(".ai"); const kind = b.dataset.ai;
    if (kind === "settings") { e.preventDefault(); H.goSettings(); return; }
    if (kind === "combine") return; // handled on change
    if (!box) return;
    const cid = box.dataset.cid; const u = ui(cid);
    e.preventDefault();
    if (kind === "scope") { u.scope = b.dataset.v; repaintHead(cid); return; }
    if (kind === "len") { ST.cfg.len = b.dataset.v; saveState(); box.querySelectorAll('[data-ai="len"]').forEach((x) => x.classList.toggle("on", x.dataset.v === ST.cfg.len)); return; }
    if (kind === "act") {
      const a = b.dataset.v;
      if (u.combo) { const i = u.combo.indexOf(a); i >= 0 ? u.combo.splice(i, 1) : u.combo.push(a); repaintHead(cid); return; }
      const len = NO_LEN.has(a) ? null : ST.cfg.len;
      const scope = u.scope === "sel" && !u.sel ? "card" : u.scope;
      const same = (ST.threads[cid] || { items: [] }).items.find((x) => x.k === "act" && x.act === a && x.len === len && x.scope === scope && x.sel === (scope === "sel" ? u.sel : "") && x.status !== "error");
      if (same) { scrollTo(cid, same.id); const n = document.getElementById("ai-" + same.id); if (n) { n.classList.add("flash"); setTimeout(() => n.classList.remove("flash"), 900); } return; }
      run(cid, { k: "act", act: a, len, scope, sel: scope === "sel" ? u.sel : "" });
      return;
    }
    if (kind === "combo-run") { const scope = u.scope === "sel" && !u.sel ? "card" : u.scope; run(cid, { k: "combo", acts: u.combo.slice(), len: ST.cfg.len, scope, sel: scope === "sel" ? u.sel : "" }); u.combo = []; repaintHead(cid); return; }
    if (kind === "combo-clear") { u.combo = []; repaintHead(cid); return; }
    if (kind === "send") { send(box); return; }
    const it = findItem(cid, b.dataset.i); if (!it) return;
    if (kind === "stop") { if (api() && it.req) api().abort(it.req); return; }
    if (kind === "copy") { (navigator.clipboard ? navigator.clipboard.writeText(it.md) : Promise.reject()).then(() => H.toast(tx("copied")), () => {}); return; }
    if (kind === "del") { const th = ST.threads[cid]; th.items = th.items.filter((x) => x !== it); saveState(); paintThread(cid); return; }
    if (kind === "redo" || kind === "relen") {
      const th = ST.threads[cid]; th.items = th.items.filter((x) => x !== it);
      const order = ["short", "medium", "long"];
      const spec = { k: it.k, act: it.act, acts: it.acts, q: it.q, scope: it.scope, sel: it.sel, len: it.len };
      if (kind === "relen") { spec.len = order[Math.max(0, Math.min(2, order.indexOf(it.len) + Number(b.dataset.d)))]; spec.prev = it.md; }
      run(cid, spec);
    }
  });
  document.addEventListener("change", (e) => {
    const b = e.target.closest('[data-ai="combine"]'); if (!b) return;
    const cid = b.closest(".ai").dataset.cid; ui(cid).combo = b.checked ? [] : null; repaintHead(cid);
  });
  document.addEventListener("keydown", (e) => {
    if (e.target && e.target.matches && e.target.matches(".ai-ask textarea") && e.key === "Enter" && !e.shiftKey && !e.isComposing) {
      e.preventDefault(); send(e.target.closest(".ai"));
    }
  });
  document.addEventListener("toggle", (e) => {
    if (e.target && e.target.classList && e.target.classList.contains("ai")) { ST.cfg.open = e.target.open; saveState(); }
  }, true);

  // "✦ Ask" bubble on text selection inside a card
  const bubble = document.createElement("button");
  bubble.className = "ai-bubble"; bubble.hidden = true;
  document.addEventListener("DOMContentLoaded", () => document.body.appendChild(bubble));
  let pending = null;
  document.addEventListener("mouseup", (e) => {
    if (e.target === bubble) return;
    setTimeout(() => {
      const s = window.getSelection(); const text = s ? s.toString().trim() : "";
      if (!text || text.length < 2 || !s.rangeCount) { bubble.hidden = true; pending = null; return; }
      const node = s.anchorNode && (s.anchorNode.nodeType === 1 ? s.anchorNode : s.anchorNode.parentElement);
      const panel = node && node.closest(".panel.card");
      if (!panel || node.closest(".ai-ask") || node.closest(".ai-item-h")) { bubble.hidden = true; return; }
      const box = panel.querySelector(".ai[data-cid]"); if (!box) { bubble.hidden = true; return; }
      const r = s.getRangeAt(0).getBoundingClientRect();
      pending = { cid: box.dataset.cid, text: text.slice(0, 4000) };
      bubble.textContent = tx("bubble");
      bubble.style.left = Math.max(8, Math.min(window.innerWidth - 90, r.left + r.width / 2 - 36)) + "px";
      bubble.style.top = Math.max(8, r.top - 40) + "px";
      bubble.hidden = false;
    }, 0);
  });
  bubble.addEventListener("mousedown", (e) => e.preventDefault());
  bubble.addEventListener("click", () => {
    if (!pending) return;
    const u = ui(pending.cid); u.sel = pending.text; u.scope = "sel";
    bubble.hidden = true; window.getSelection().removeAllRanges();
    const cid = pending.cid; pending = null;
    repaintHead(cid);
    const b = boxes(cid)[0]; if (b) { b.open = true; const ta = b.querySelector("textarea"); ta.focus(); b.querySelector(".ai-selq").scrollIntoView({ block: "center", behavior: "smooth" }); }
  });
  document.addEventListener("scroll", () => { bubble.hidden = true; }, true);

  // ---------- settings panel ----------
  function settingsHTML() {
    const opts = MODELS.map((m) => `<option value="${m[0]}" ${ST.cfg.model === m[0] ? "selected" : ""}>${esc(lab(m[1]))}</option>`).join("");
    const lens = Object.keys(LEN).map((k) => `<option value="${k}" ${ST.cfg.len === k ? "selected" : ""}>${LEN[k][L()]}</option>`).join("");
    return `<h2>${tx("set_h")}</h2><p class="muted small-p">${tx("set_p")}</p>
      ${api() ? "" : `<p class="ai-err">${tx("dev")}</p>`}
      <div class="ai-keystat muted" id="aiKeyStat"></div>
      <label class="field"><span>${tx("key")}</span><input id="aiKey" type="password" autocomplete="off" placeholder="${tx("key_ph")}"></label>
      <div class="btn-row"><button class="primary" id="aiKeySave">${tx("key_save")}</button><button class="ghost" id="aiKeyDel">${tx("key_del")}</button><button class="ghost" id="aiTest">${tx("test")}</button></div>
      <label class="field"><span>${tx("model")}</span><select id="aiModel">${opts}</select></label>
      <label class="field"><span>${tx("len")}</span><select id="aiLen">${lens}</select></label>
      <label class="toggle"><input id="aiWeb" type="checkbox" ${ST.cfg.web ? "checked" : ""}> ${tx("web")}</label>
      <div id="aiTestOut" class="muted"></div>`;
  }
  function bindSettings(root) {
    const $ = (s) => root.querySelector(s);
    const paintKey = () => { $("#aiKeyStat").textContent = keyState.has ? `${tx("key_has")}${keyState.tail})` : tx("key_none"); };
    refreshKey().then(paintKey); paintKey();
    $("#aiKeySave").onclick = () => { const v = $("#aiKey").value.trim(); if (!v || !api()) return; api().setKey(v).then((s) => { keyState = s; $("#aiKey").value = ""; paintKey(); H.toast(tx("key_ok")); }); };
    $("#aiKeyDel").onclick = () => { if (!api()) return; api().setKey("").then((s) => { keyState = s; paintKey(); }); };
    $("#aiModel").onchange = (e) => { ST.cfg.model = e.target.value; saveState(); H.toast(H.t("saved")); };
    $("#aiLen").onchange = (e) => { ST.cfg.len = e.target.value; saveState(); H.toast(H.t("saved")); };
    $("#aiWeb").onchange = (e) => { ST.cfg.web = e.target.checked; saveState(); H.toast(H.t("saved")); };
    $("#aiTest").onclick = () => {
      const out = $("#aiTestOut"); if (!api()) return;
      out.textContent = tx("thinking");
      let txt = "";
      api().start("test" + Date.now(), { model: ST.cfg.model, max_tokens: 20, messages: [{ role: "user", content: "Reply with the single word: OK" }] }, (type, data) => {
        if (type === "text") txt += data;
        else if (type === "done") out.textContent = `${tx("test_ok")} (${ST.cfg.model}: ${txt.trim()})`;
        else if (type === "error") out.textContent = data.code === "nokey" ? tx("nokey") : data.status === 401 ? tx("e_key") : `${tx("e_gen")} ${data.status || ""} ${data.message || ""}`;
      });
    };
  }

  window.NeftciAI = {
    init(helpers) { H = helpers; return refreshKey(); },
    block, mount, settingsHTML, bindSettings, md2html,
    clearThread(cid) { delete ST.threads[cid]; saveState(); paintThread(cid); },
  };
})();
