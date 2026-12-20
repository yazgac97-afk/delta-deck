// ✦ AI layer for Delta Deck 1.1: per-card AI actions (four most relevant shown, the rest under "More"),
// free questions with follow-ups, "ask about the selection", answer length, Combine, an exact preview of
// what will be sent, and a labeled local explanation when AI is unavailable.
// Calls go through window.neftciAI (Electron: preload → main process; Android: native plugin) with the
// user's own key, which never enters this page's state, storage or backups.
// AI never rates cards, changes due dates or edits the published answer.
// 1.2: the same panel works on Dirty Formulas entries (subject id "fx:<id>"), and every finished AI answer can be
// edited by the learner; the AI original is kept so the edit can be reverted.
(function () {
  "use strict";
  const STORE = "ai"; // DDStore key (1.0.0 localStorage "neftci_ai_v1" is migrated by storage.js)
  const MODELS = [
    ["claude-sonnet-5-5", { en: "Sonnet 5.5 — balanced (default)", tr: "Sonnet 5.5 — dengeli (varsayılan)" }],
    ["claude-haiku-5-5", { en: "Haiku 5.5 — fastest, cheapest", tr: "Haiku 5.5 — en hızlı, en ucuz" }],
    ["claude-opus-5-5", { en: "Opus 5.5 — most capable 5.5 model", tr: "Opus 5.5 — en yetenekli 5.5 modeli" }],
    ["claude-fable-5-2", { en: "Fable 5.2 — deepest reasoning, slowest", tr: "Fable 5.2 — en derin akıl yürütme, en yavaş" }],
  ]; // IDs as listed on platform.claude.com/docs/en/models/overview (checked 2026-12-20); "Load models" uses the live list
  const ACTIONS = [
    ["explain", { en: "Explain More", tr: "Daha fazla açıkla" }, "Explain this more deeply than the card does: build it up step by step, define every technical term, and show how it follows from the book's logic (cash-flow diagram / contract equation where relevant)."],
    ["intuition", { en: "Intuition", tr: "Sezgi" }, "Give the intuition: a mental picture of what is really going on, why it makes sense, what drives the result, one good analogy, and what happens when a key input moves. Light on formalism."],
    ["formula", { en: "Break Down Formula", tr: "Formülü parçala" }, "Break down every formula involved: each symbol with its meaning and units, where each term comes from, a short derivation, limiting cases and a quick sanity check. If the card has no formula, write the contract equation or cash-flow equation instead and dissect that."],
    ["example", { en: "Numerical Example", tr: "Sayısal örnek" }, "Work one realistic numerical example end to end: first list the stated inputs (with units, day count and sign convention, and whose perspective), then show every step and the arithmetic in LaTeX, then interpret the result. Label the numbers as illustrative and double-check the arithmetic."],
    ["real", { en: "Real World & Türkiye", tr: "Gerçek dünya & Türkiye" }, "Give the real-world counterpart: who uses this today and why, one concrete market example, and how it maps to Turkish markets (VİOP, BİST, Takasbank, TCMB, TLREF, DİBS, bank products) where relevant. Mark educational assumptions explicitly. Every current-world fact must come from a source you cite with its date; label historical LIBOR examples as historical; if you cannot verify something, say so and use a clearly synthetic example instead."],
    ["purpose", { en: "What Is It For?", tr: "Ne işe yarar?" }, "Explain what it is for: the problem it solves, who needs it, what would go wrong without it, and where it sits in the chapter's argument."],
    ["compare", { en: "Compare", tr: "Karşılaştır" }, "Compare it with the closest related concepts or products from the book: a compact Markdown table of the differences, then when to use which."],
    ["mainpoints", { en: "Key Points", tr: "Ana noktalar" }, "List the main points, numbered, each a bold headline sentence followed by 1–2 sentences."],
    ["brief", { en: "Brief Summary", tr: "Kısaca" }, "Give a TL;DR in at most 3 sentences."],
    ["mistakes", { en: "Common Mistakes", tr: "Sık hatalar" }, "List the common mistakes and traps (conceptual errors, sign/direction mix-ups, day-count and quoting conventions, misuse in practice), each with how to avoid it."],
    ["quiz", { en: "Test Me", tr: "Beni test et" }, "Quiz me: write 4 questions of increasing difficulty (at least one numerical, one 'what happens if…'). List all questions first; then put the answers with short explanations under a final heading named 'Answers' (or 'Cevaplar' in Turkish)."],
    ["derive", { en: "Where It Comes From", tr: "Nereden geliyor?" }, "Derive the formula step by step from first principles (state the assumptions, show each algebraic step in LaTeX, and point out where an approximation enters). Name the book section it comes from when it is in the context."],
    ["accuracy", { en: "How Good Is the Shortcut?", tr: "Kısayol ne kadar iyi?" }, "If this is a dirty approximation, compare it numerically with the exact formula across a realistic grid of inputs in a small Markdown table (state the inputs, show the error in absolute and relative terms) and say where it breaks down. If it is already exact, give the best quick mental shortcut for it and test that the same way. Label numbers as illustrative and check the arithmetic."],
    ["hook", { en: "Memory Hook", tr: "Akılda kalsın" }, "Give a short memorable story, image or mnemonic that makes this stick, then a one-line recap of the key formula or idea. State the conditions under which the idea holds so the mnemonic does not overgeneralize."],
  ];
  const ACT = Object.fromEntries(ACTIONS.map((a) => [a[0], a]));
  const NO_LEN = new Set(["brief"]);
  const FX_ONLY = new Set(["derive", "accuracy"]); // formula-specific actions; cards keep their 1.1 action list
  const isFx = (cid) => String(cid).startsWith("fx:");
  const FXM = () => window.DDFormulas || null;
  const LEN = {
    short: { en: "Short", tr: "Kısa", rule: "Keep it short: roughly 80–150 words.", tok: 1500 },
    medium: { en: "Medium", tr: "Orta", rule: "Medium length: roughly 250–450 words.", tok: 3000 },
    long: { en: "Long", tr: "Uzun", rule: "Be thorough: up to roughly 900 words, go deep.", tok: 7000 },
  };
  const TXT = {
    en: {
      title: "✦ Ask AI", scope: "AI reads", s_card: "This card", s_sel: "Selected text", s_ch: "Entire chapter", combine: "Combine", combine_hint: "Tick the actions you want in one answer",
      run: "One answer", clear: "Clear", ph: "Ask anything about this card… (Enter = send, Shift+Enter = new line)", ph_sel: "Ask about the selected text…", send: "Send", stop: "Cancel", redo: "Retry", shorter: "Shorten", longer: "Expand", copy: "Copy", del: "Delete",
      copied: "Copied", thinking: "Thinking…", searching: "Searching the web", sources: "Sources", nokey: "Add your Claude API key in Settings › AI to use the AI actions.", to_settings: "Open AI settings",
      sel_none: "Select some text in the answer first, then press ✦ Ask.", bubble: "✦ Ask", more: "More AI actions", ask: "Ask your own question",
      e_key: "The API key was rejected. Check it in Settings › AI.", e_rate: "Rate limit reached. Wait a moment and try again.", e_model: "This model isn't available to your key. Pick another in Settings › AI (Load available models).",
      e_net: "Couldn't reach the Claude API. Check your internet connection.", e_timeout: "The request timed out.", e_gen: "Claude API error", stopped: "Cancelled.", cut: "The answer was cut off. Press Retry or Expand.",
      you: "You", consent_h: "Before the first AI request", consent_q: "AI requests send the card or formula you are on (question, answer and deep-dive text; the whole chapter's questions and answers if you choose that scope) and your own question to Anthropic's Claude API, using your own key, to the model you chose ({m}). Your progress, notes and other cards are not sent. Answers are saved on this device with the model name and time. Allow AI requests?", consent_ok: "Allow", gen: "AI-generated — not checked against the book. Verify numbers before relying on them.", draft: "Draft answers (AI) — reveal after trying",
      preview: "What will be sent", preview_n: "{c} characters (≈{k} tokens) · model {m}", ch_scope: "Chapter scope: {n} cards (questions and answers only).", trunc: "Truncated at {n} characters; later cards are omitted.", payload_note: "Only this book's card text below is sent — no other cards, notes, backups, files or your key.",
      local: "Local explanation", local_btn: "Show local explanation", local_note: "From this card's Deep Dive, source and check note — no AI involved.", offline: "You're offline: the AI actions are paused. Study, Read, Search and Statistics keep working.", unavailable: "AI isn't available in this build.",
      open_card: "Open card", s_fx: "This formula", s_grp: "Purpose group", ph_fx: "Ask anything about this formula… (Enter = send, Shift+Enter = new line)", grp_scope: "Group scope: {n} formulas with the same asset class and purpose.", payload_fx: "Only this formula's catalog entry (and, for group scope, the other entries of its group) is sent — no cards, notes, backups, files or your key.", local_note_fx: "From this formula's catalog entry — no AI involved.", open_fx: "Open formula",
      edit: "Edit", save: "Save", edited: "Edited by you", revert: "Revert to AI original", edit_hint: "Markdown and LaTeX (\\( … \\), \\[ … \\]) are kept. Ctrl+Enter saves, Esc cancels.", edited_note: "You edited this answer; follow-up questions use your version. The AI original is kept.",
      set_h: "✦ AI assistant", set_p: "The AI actions call Claude with your own Anthropic API key. The key is stored by the operating system's secure storage on this device, used only by the native side, and never put into backups.",
      key: "Claude API key", key_ph: "sk-ant-…", key_save: "Save key", key_del: "Remove key", key_ok: "Key saved", key_ok_plain: "Key saved without encryption on this device", key_plain_h: "No secure key storage on this computer", key_plain_q: "The operating system cannot encrypt the key here, so it would be stored as plain text in the app's data folder. Anyone with access to your user account could read it. Store it anyway?", key_plain_ok: "Store unencrypted", key_not_saved: "Key not saved", key_has: "Key saved (ending …", key_none: "No key yet. Create one at console.anthropic.com › API keys.",
      model: "Model", model_custom: "Custom model ID", model_load: "Load available models", model_loaded: "{n} models available to your key", model_hint: "Model IDs change over time. Load the list from your account or type one, then test the connection.",
      web: "Allow web search for current facts (sources and dates shown)", len: "Default answer length", test: "Test connection", test_ok: "Connection works ✓", testing: "Testing…",
    },
    tr: {
      title: "✦ AI'a sor", scope: "AI neyi okusun", s_card: "Bu kart", s_sel: "Seçili metin", s_ch: "Tüm bölüm", combine: "Birleştir", combine_hint: "Tek cevapta istediğin işlemleri işaretle",
      run: "Tek cevap", clear: "Temizle", ph: "Bu kart hakkında ne istersen sor… (Enter = gönder, Shift+Enter = yeni satır)", ph_sel: "Seçtiğin metin hakkında sor…", send: "Gönder", stop: "İptal", redo: "Yeniden", shorter: "Kısalt", longer: "Uzat", copy: "Kopyala", del: "Sil",
      copied: "Kopyalandı", thinking: "Düşünüyor…", searching: "Webde arıyor", sources: "Kaynaklar", nokey: "AI işlemlerini kullanmak için Ayarlar › AI'a Claude API anahtarını ekle.", to_settings: "AI ayarlarını aç",
      sel_none: "Önce cevaptan bir metin seç, sonra ✦ Sor'a bas.", bubble: "✦ Sor", more: "Diğer AI işlemleri", ask: "Kendi sorunu sor",
      e_key: "API anahtarı reddedildi. Ayarlar › AI'dan kontrol et.", e_rate: "İstek sınırına takıldı. Biraz bekleyip tekrar dene.", e_model: "Bu model anahtarına açık değil. Ayarlar › AI'dan başka bir model seç (Mevcut modelleri yükle).",
      e_net: "Claude API'ye ulaşılamadı. İnternet bağlantını kontrol et.", e_timeout: "İstek zaman aşımına uğradı.", e_gen: "Claude API hatası", stopped: "İptal edildi.", cut: "Cevap yarıda kesildi. Yeniden ya da Uzat'a bas.",
      you: "Sen", consent_h: "İlk AI isteğinden önce", consent_q: "AI istekleri, üzerinde olduğun kartı ya da formülü (soru, cevap ve derinlemesine metni; o kapsamı seçersen bütün bölümün soru ve cevaplarını) ve kendi sorunu, kendi anahtarınla, seçtiğin modele ({m}) Anthropic'in Claude API'sine gönderir. İlerlemen, notların ve diğer kartlar gönderilmez. Cevaplar model adı ve saatiyle bu cihazda saklanır. AI isteklerine izin verilsin mi?", consent_ok: "İzin ver", gen: "AI tarafından üretildi — kitapla karşılaştırılmadı. Sayılara güvenmeden önce kontrol et.", draft: "Taslak cevaplar (AI) — önce kendin dene",
      preview: "Gönderilecek içerik", preview_n: "{c} karakter (≈{k} token) · model {m}", ch_scope: "Bölüm kapsamı: {n} kart (yalnız soru ve cevaplar).", trunc: "{n} karakterde kesildi; sonraki kartlar gönderilmez.", payload_note: "Yalnızca bu kitabın aşağıdaki kart metni gönderilir — başka kart, not, yedek, dosya ya da anahtarın gitmez.",
      local: "Yerel açıklama", local_btn: "Yerel açıklamayı göster", local_note: "Bu kartın Derinlemesine, kaynak ve kontrol notundan — AI kullanılmadı.", offline: "Çevrimdışısın: AI işlemleri duraklatıldı. Çalış, Oku, Ara ve İstatistik çalışmaya devam eder.", unavailable: "Bu sürümde AI yok.",
      open_card: "Kartı aç", s_fx: "Bu formül", s_grp: "Amaç grubu", ph_fx: "Bu formül hakkında ne istersen sor… (Enter = gönder, Shift+Enter = yeni satır)", grp_scope: "Grup kapsamı: aynı varlık sınıfı ve amaçtaki {n} formül.", payload_fx: "Yalnızca bu formülün katalog kaydı (grup kapsamında grubun diğer kayıtları da) gönderilir — kart, not, yedek, dosya ya da anahtarın gitmez.", local_note_fx: "Bu formülün katalog kaydından — AI kullanılmadı.", open_fx: "Formülü aç",
      edit: "Düzenle", save: "Kaydet", edited: "Senin düzenlemen", revert: "AI orijinaline dön", edit_hint: "Markdown ve LaTeX (\\( … \\), \\[ … \\]) korunur. Ctrl+Enter kaydeder, Esc iptal eder.", edited_note: "Bu cevabı düzenledin; devam soruları senin sürümünü kullanır. AI orijinali saklanıyor.",
      set_h: "✦ Yapay zekâ asistanı", set_p: "AI işlemleri Claude'u senin Anthropic API anahtarınla çağırır. Anahtar bu cihazda işletim sisteminin güvenli deposunda tutulur, sadece yerel taraf kullanır ve yedeklere hiç girmez.",
      key: "Claude API anahtarı", key_ph: "sk-ant-…", key_save: "Anahtarı kaydet", key_del: "Anahtarı sil", key_ok: "Anahtar kaydedildi", key_ok_plain: "Anahtar bu cihazda şifrelenmeden kaydedildi", key_plain_h: "Bu bilgisayarda güvenli anahtar deposu yok", key_plain_q: "İşletim sistemi anahtarı burada şifreleyemiyor; anahtar uygulamanın veri klasöründe düz metin olarak saklanır. Kullanıcı hesabına erişen biri okuyabilir. Yine de kaydedilsin mi?", key_plain_ok: "Şifresiz kaydet", key_not_saved: "Anahtar kaydedilmedi", key_has: "Anahtar kayıtlı (sonu …", key_none: "Henüz anahtar yok. console.anthropic.com › API keys bölümünden oluştur.",
      model: "Model", model_custom: "Özel model kimliği", model_load: "Mevcut modelleri yükle", model_loaded: "Anahtarına açık {n} model", model_hint: "Model kimlikleri zamanla değişir. Listeyi hesabından yükle ya da birini yaz, sonra bağlantıyı test et.",
      web: "Güncel bilgiler için web aramasına izin ver (kaynak ve tarih gösterilir)", len: "Varsayılan cevap uzunluğu", test: "Bağlantıyı test et", test_ok: "Bağlantı çalışıyor ✓", testing: "Test ediliyor…",
    },
  };

  let H = null; // helpers from app.js
  const L = () => H.L();
  const tx = (k, v) => { let s = TXT[L()][k] || TXT.en[k] || k; if (v) Object.keys(v).forEach((x) => (s = s.split("{" + x + "}").join(v[x]))); return s; };
  const lab = (o) => o[L()] || o.en;
  const api = () => window.neftciAI || null;
  const online = () => navigator.onLine !== false;

  // ---------- persistent state (DDStore "ai": settings + finished answers; never the key) ----------
  const DEF_CFG = { model: MODELS[0][0], web: false, len: "medium", open: false, models: null };
  let ST = { cfg: Object.assign({}, DEF_CFG), threads: {} };
  function loadState() {
    const s = (H.storeGet && H.storeGet(STORE)) || {};
    ST = { cfg: Object.assign({}, DEF_CFG, s.cfg || {}), threads: {} };
    // 1.0.0 keyed threads by bare card id; 1.1 keys them by book + card id
    Object.entries(s.threads || {}).forEach(([k, v]) => { if (k.includes(":")) ST.threads[k] = v; else { const b = H.bookOf && H.bookOf(k); if (b) ST.threads[b + ":" + k] = v; } });
    restoreItems();
  }
  // saved answers are finished answers: give them an id and status so their buttons (edit, copy, delete…) work after a restart or an import
  let restored = 0;
  function restoreItems() { Object.values(ST.threads).forEach((th) => (th.items || []).forEach((it) => { if (!it.id) it.id = "s" + (restored++).toString(36); if (!it.status) it.status = "done"; })); }
  function snapshot() {
    const out = { cfg: ST.cfg, threads: {} };
    let n = 0;
    const ids = Object.keys(ST.threads).sort((a, b) => (ST.threads[b].ts || 0) - (ST.threads[a].ts || 0));
    for (const id of ids) {
      const items = ST.threads[id].items.filter((x) => x.status === "done").map((x) => { const o = { k: x.k, act: x.act, acts: x.acts, len: x.len, scope: x.scope, sel: x.sel, q: x.q, md: x.md, src: x.src, model: x.model, at: x.at }; if (x.edited) { o.edited = true; o.orig = x.orig; } return o; });
      if (!items.length) continue;
      out.threads[id] = { ts: ST.threads[id].ts, items };
      if ((n += items.length) > 400) break;
    }
    return out;
  }
  function saveState() { if (H.storePut) H.storePut(STORE, snapshot()).catch(() => {}); }
  // Threads are keyed by book + card id, so a card never shows another card's (or book's) conversation.
  const tkey = (cid) => (isFx(cid) ? cid : H.BOOK.code + ":" + cid); // formulas are not tied to the open book
  const thread = (cid) => (ST.threads[tkey(cid)] = ST.threads[tkey(cid)] || { ts: Date.now(), items: [] });
  const UIS = {}; // transient per-card UI: scope, sel, combo
  const ui = (cid) => (UIS[tkey(cid)] = UIS[tkey(cid)] || { scope: "card", sel: "", combo: null });
  let keyState = { has: false };
  function refreshKey() { if (!api()) return Promise.resolve(); return api().keyStatus().then((s) => { keyState = s || { has: false }; }).catch(() => {}); }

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
  function systemPrompt(c) {
    const tr = L() === "tr";
    const fx = c && c.fx;
    const B = fx ? (H.bookByCode && H.bookByCode(fx.b)) || H.BOOK : H.BOOK;
    return [
      (fx ? "You are a tutor inside the \"Dirty Formulas\" module of a derivatives study app: a catalog of calculation formulas and dirty (rule-of-thumb) approximations taken from eight derivatives books, grouped by asset class and purpose. The formula in context comes from " + (B.prompt || B.short) + ". For a dirty approximation always say when it holds and how far it is from the exact form." : "You are a tutor inside a study app for " + (B.prompt || B.short) + ".") + " The learner is a capital-markets practitioner in Istanbul (VİOP derivatives, BİST equities, fixed income, structured products), so explain at practitioner level without dumbing down.",
      tr ? "Answer in natural, fluent Turkish. Keep standard market terms in English where Turkish practitioners use them (swap, forward, delta, carry…)." : "Answer in English.",
      "Write every formula and symbol in LaTeX using \\( … \\) inline and \\[ … \\] for display. Never use $ as a math delimiter.",
      "Use Markdown: short paragraphs, bullet or numbered lists, **bold** for key ideas, ### headings only when the answer has several parts, tables when comparing.",
      "Stay grounded in the card and the book; say explicitly when you go beyond the book. Market facts in the book date from around " + (B.year || 2008) + ": label them as book-era. Keep signs, currencies, compounding, day count, maturity, exercise style and measure/numeraire explicit where they matter; keep model conditions separate from intuition.",
      "For any current-world fact (rates, rules, contract specs, settlement cycles, dates, institutions, prices) use web search when it is available and cite the source with its date. If you cannot verify a fact, say " + (tr ? "\"bilmiyorum, kontrol etmek gerekiyor\"" : "\"I don't know — this needs checking\"") + " instead of guessing.",
      "When you invent numbers for an example, state the inputs first, say they are illustrative and check the arithmetic. " + (fx ? "When you refer to another formula in a group listing, cite it as [formula N]." : "When you refer to a card in a chapter listing, cite it as [card N].") + " Do not start with filler like 'Great question'.",
    ].join("\n");
  }
  const MAX_CTX = 120000;
  function cardContext(c, scope, sel) {
    if (c && c.fx && FXM()) { const r = FXM().aiContext(c, scope); if (scope === "sel" && sel) r.text += `\n<selection>\n${sel}\n</selection>\nFocus on the selected passage.`; return r; }
    const deck = H.DECK; const ch = deck.chapters.find((x) => x.no === c.ch);
    const lines = []; let truncated = false; let nCh = 0;
    if (scope === "chapter" && ch) {
      lines.push(`<chapter title="${H.chLabel(c.ch)} · ${H.loc(ch.title)}" pages="${ch.pages || ""}">`);
      let size = 0;
      for (let i = 0; i < ch.cards.length; i++) {
        const k = ch.cards[i];
        const ln = `[card ${i + 1}] Q: ${plain(H.loc(k.q))}\nA: ${plain(H.loc(k.a))}`;
        if (size + ln.length > MAX_CTX) { truncated = true; break; }
        lines.push(ln); size += ln.length; nCh++;
      }
      lines.push("</chapter>");
      lines.push(`The learner is currently on card ${c.idx + 1} of this chapter.`);
    }
    lines.push(`<card chapter="${H.chLabel(c.ch)} · ${H.chTitle(c.ch)}" source="${H.BOOK.cite}, ${plain(H.loc(c.src))}">`);
    lines.push("Question: " + plain(H.loc(c.q)));
    lines.push("Answer: " + plain(H.loc(c.a)));
    const ex = plain(H.loc(c.ex)); if (ex) lines.push("Check note: " + ex);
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
    return { text: lines.join("\n"), truncated, nCh, total: ch ? ch.cards.length : 0 };
  }
  function lenRule(len, prev) {
    if (!len) return "";
    let r = "\n\nLength: " + LEN[len].rule;
    if (prev) r += "\nRewrite your previous answer below to this length, keeping its content and corrections:\n<previous>\n" + prev + "\n</previous>";
    return r;
  }
  function buildBody(c, spec, th) {
    const ctx = cardContext(c, spec.scope, spec.sel).text;
    let messages;
    if (spec.k === "ask") {
      const hist = (th ? th.items : []).filter((x) => x.k === "ask" && x.status === "done" && x !== spec.self).slice(-5);
      messages = [];
      hist.forEach((h, j) => { messages.push({ role: "user", content: (j === 0 ? ctx + "\n\n" : "") + h.q }); messages.push({ role: "assistant", content: h.md || "…" }); });
      messages.push({ role: "user", content: (hist.length ? (spec.scope !== "card" ? ctx + "\n\n" : "") : ctx + "\n\n") + spec.q + lenRule(spec.len) });
    } else {
      const instr = spec.k === "combo" ? "Answer in ONE response with a ### section for each of these, in this order:\n" + spec.acts.map((a) => `- ${lab(ACT[a][1])}: ${ACT[a][2]}`).join("\n") : ACT[spec.act][2];
      messages = [{ role: "user", content: ctx + "\n\nTask: " + instr + lenRule(spec.len, spec.prev) }];
    }
    const body = { model: ST.cfg.model, max_tokens: spec.len ? LEN[spec.len].tok + (spec.k === "combo" ? 3000 : 0) : 1500, system: systemPrompt(c), messages };
    if (ST.cfg.web) body.tools = [{ type: "web_search_20250305", name: "web_search", max_uses: 3 }];
    return body;
  }

  // ---------- running requests ----------
  let seq = 0;
  const cardById = (id) => (isFx(id) ? (FXM() ? FXM().aiCard(id) : null) : H.BY_ID()[id]);
  const TIMEOUT = 120000;
  // 1.4.0: the first request asks once what leaves the device and where it goes; nothing is sent before a yes
  async function consented() {
    if (ST.cfg.consent) return true;
    const yes = H.confirmDialog ? await H.confirmDialog(tx("consent_h"), tx("consent_q", { m: ST.cfg.model }), tx("consent_ok"), false) : false;
    if (yes) { ST.cfg.consent = Date.now(); saveState(); }
    return yes;
  }
  async function run(cid, spec) {
    const c = cardById(cid); if (!c) return;
    if (!(await consented())) return;
    const th = thread(cid); th.ts = Date.now();
    // provenance: which model wrote it and when, kept with the answer
    const item = Object.assign({ id: "i" + Date.now().toString(36) + (seq++), md: "", src: [], status: "stream", searching: "", model: ST.cfg.model, at: Date.now() }, spec);
    th.items.push(item);
    paintThread(cid); scrollTo(cid, item.id);
    if (!api()) { item.status = "error"; item.err = tx("unavailable"); paintItem(cid, item); return; }
    if (!online()) { item.status = "error"; item.err = tx("offline"); paintItem(cid, item); return; }
    const body = buildBody(c, Object.assign({}, spec, { self: item }), th);
    let timer = null; let idle = null;
    const flush = () => { timer = null; paintItem(cid, item); };
    const arm = () => { clearTimeout(idle); idle = setTimeout(() => { if (item.status === "stream") { api().abort(item.req); item.timedOut = true; } }, TIMEOUT); };
    item.req = "r" + Date.now().toString(36) + (seq++);
    arm();
    try {
      api().start(item.req, body, (type, data) => {
        arm();
        if (type === "text") { item.md += data; item.searching = ""; if (!timer) timer = setTimeout(flush, 90); }
        else if (type === "search") { item.searching = data || " "; paintItem(cid, item); }
        else if (type === "cite" || type === "results") {
          (Array.isArray(data) ? (type === "cite" ? data : []) : [data]).forEach((s) => { if (s && s.url && !item.src.some((x) => x.url === s.url)) item.src.push({ url: s.url, title: s.title || s.url }); });
        } else if (type === "stop") { if (data === "max_tokens" || data === "pause_turn") item.cut = true; }
        else if (type === "done") { clearTimeout(idle); item.status = "done"; clearTimeout(timer); paintItem(cid, item); saveState(); }
        else if (type === "error") {
          clearTimeout(idle); clearTimeout(timer);
          item.status = data && data.aborted && item.md ? "done" : "error";
          if (item.timedOut) item.err = tx("e_timeout");
          else if (data && data.aborted) item.err = tx("stopped");
          else if (data && data.code === "nokey") { item.err = tx("nokey"); keyState = { has: false }; }
          else if (data && (data.status === 401 || data.status === 403)) item.err = tx("e_key");
          else if (data && data.status === 404) item.err = tx("e_model");
          else if (data && data.status === 429) item.err = tx("e_rate");
          else if (data && data.status) item.err = `${tx("e_gen")} ${data.status}: ${data.message || ""}`;
          else item.err = tx("e_net") + (data && data.message ? ` (${data.message})` : "");
          paintItem(cid, item); saveState();
        }
      });
    } catch (e) { item.status = "error"; item.err = tx("e_net") + " (" + e.message + ")"; paintItem(cid, item); }
  }

  // ---------- local (no-AI) explanation ----------
  function localItem(c) {
    if (c.fx && FXM()) return { id: "local" + c.id.replace(/[^a-z0-9-]/gi, "_"), k: "local", status: "done", html: FXM().localHTML(c), src: [] };
    const d = c.d && (c.d[L()] || c.d.tr || c.d.en) || {};
    const names = { intu: H.t("d_intu"), simple: H.t("d_simple"), real: H.t("d_real"), use: H.t("d_use"), hook: H.t("d_hook") };
    let html = "";
    ["intu", "simple", "real", "use"].forEach((k) => { if (d[k]) html += `<h4>${esc(names[k])}</h4><p>${d[k]}</p>`; });
    if (d.steps) html += `<h4>${esc(H.t("d_steps"))}</h4><ol>${d.steps.map((x) => `<li>${x}</li>`).join("")}</ol>`;
    const ex = H.loc(c.ex); if (ex) html += `<h4>${esc(H.t("note_h"))}</h4><p>${ex}</p>`;
    html += `<p class="muted small">${esc(H.t("source"))}: ${esc(H.BOOK.cite)}, ${esc(plain(H.loc(c.src)))}</p>`;
    return { id: "local" + c.id, k: "local", status: "done", html, src: [] };
  }

  // ---------- rendering ----------
  function topActions(c) {
    if (c.fx) return c.fx.k === "dirty" ? ["accuracy", "intuition", "example", "real"] : ["formula", "intuition", "example", "real"];
    const top = (H.META.aiTop && H.META.aiTop[c.t]) || ["explain", "intuition", "formula", "example"];
    return top.filter((a) => ACT[a]);
  }
  function block(c) {
    const u = ui(c.id);
    const avail = !!api();
    const top = topActions(c);
    const rest = ACTIONS.map((a) => a[0]).filter((a) => !top.includes(a) && (c.fx || !FX_ONLY.has(a)));
    const toolBtn = (a) => `<button class="ai-tool${u.combo && u.combo.includes(a) ? " picked" : ""}" data-ai="act" data-v="${a}" ${u.combo ? `aria-pressed="${u.combo.includes(a)}"` : ""}>${esc(lab(ACT[a][1]))}</button>`;
    const scopeBtn = (k, label) => `<button class="ai-chip" data-ai="scope" data-v="${k}" aria-pressed="${u.scope === k}">${esc(label)}</button>`;
    const lenSeg = Object.keys(LEN).map((k) => `<button data-ai="len" data-v="${k}" aria-pressed="${ST.cfg.len === k}">${LEN[k][L()]}</button>`).join("");
    let banner = "";
    if (!avail) banner = `<div class="ai-info">${esc(tx("unavailable"))}</div>`;
    else if (!online()) banner = `<div class="ai-info">${esc(tx("offline"))}</div>`;
    else if (!keyState.has) banner = `<div class="ai-info">${esc(tx("nokey"))} <button class="btn small" data-ai="settings">${esc(tx("to_settings"))}</button></div>`;
    const ready = avail && online() && keyState.has;
    return `<details class="ai" data-cid="${esc(c.id)}" ${ST.cfg.open ? "open" : ""}>
      <summary>${esc(tx("title"))}</summary><div class="ai-body">
      ${banner}
      ${!ready ? `<div class="ai-row"><button class="btn small" data-ai="local">${esc(tx("local_btn"))}</button></div>` : ""}
      <div class="ai-row"><span class="ai-l">${esc(tx("scope"))}</span>${scopeBtn("card", c.fx ? tx("s_fx") : tx("s_card"))}${scopeBtn("sel", tx("s_sel"))}${scopeBtn("chapter", c.fx ? tx("s_grp") : tx("s_ch"))}</div>
      <div class="ai-selq"${u.scope === "sel" ? "" : " hidden"}>${u.sel ? "❝ " + esc(u.sel.length > 280 ? u.sel.slice(0, 280) + "…" : u.sel) : `<span class="muted">${esc(tx("sel_none"))}</span>`}</div>
      <div class="ai-row"><div class="ai-tools">${top.map(toolBtn).join("")}</div>
        <details class="ai-more"><summary>${esc(tx("more"))} (${rest.length})</summary><div class="ai-tools">${rest.map(toolBtn).join("")}</div></details></div>
      <div class="ai-row"><span class="seg" role="group" aria-label="${esc(tx("len"))}">${lenSeg}</span>
        <label class="check small" style="padding:0"><input type="checkbox" data-ai="combine" ${u.combo ? "checked" : ""}><span>${esc(tx("combine"))}</span></label></div>
      <div class="ai-combo"${u.combo ? "" : " hidden"}>${comboBar(u)}</div>
      <details class="ai-ctx" data-ai-ctx><summary>${esc(tx("preview"))}</summary><div class="ai-ctx-body"></div></details>
      <div class="ai-thread" aria-live="polite"></div>
      <div class="ai-l" style="margin-top:12px">${esc(tx("ask"))}</div>
      <div class="ai-ask"><label class="sr-only" for="ask-${esc(c.id)}">${esc(tx("ask"))}</label><textarea id="ask-${esc(c.id)}" rows="2" placeholder="${esc(u.scope === "sel" ? tx("ph_sel") : c.fx ? tx("ph_fx") : tx("ph"))}"></textarea><button class="btn primary" data-ai="send">${esc(tx("send"))}</button></div>
    </div></details>`;
  }
  function comboBar(u) {
    if (!u.combo) return "";
    const n = u.combo.length;
    return `<span>${n ? u.combo.map((a) => esc(lab(ACT[a][1]))).join(" + ") : esc(tx("combine_hint"))}</span>
      <button class="btn primary small" data-ai="combo-run" ${n ? "" : "disabled"}>${esc(tx("run"))}${n > 1 ? ` (${n})` : ""}</button>
      ${n ? `<button class="btn small" data-ai="combo-clear">${esc(tx("clear"))}</button>` : ""}`;
  }
  function previewHTML(c) {
    const u = ui(c.id); const scope = u.scope === "sel" && !u.sel ? "card" : u.scope;
    const ctx = cardContext(c, scope, u.sel);
    const sys2 = systemPrompt(c);
    return `<p class="hint">${esc(tx(c.fx ? "payload_fx" : "payload_note"))}</p><p class="muted small">${esc(tx("preview_n", { c: (ctx.text.length + sys2.length).toLocaleString(), k: Math.round((ctx.text.length + sys2.length) / 3.6).toLocaleString(), m: ST.cfg.model }))}${scope === "chapter" ? " · " + esc(tx(c.fx ? "grp_scope" : "ch_scope", { n: ctx.nCh })) : ""}${ctx.truncated ? " · " + esc(tx("trunc", { n: MAX_CTX.toLocaleString() })) : ""}</p><pre class="preview">${esc(ctx.text)}</pre>`;
  }
  function itemLabel(it) {
    if (it.k === "local") return tx("local");
    if (it.k === "ask") return tx("you");
    if (it.k === "combo") return it.acts.map((a) => lab(ACT[a][1])).join(" + ");
    return lab(ACT[it.act][1]);
  }
  const scopeName = (s, cid) => ({ card: cid && isFx(cid) ? tx("s_fx") : tx("s_card"), sel: tx("s_sel"), chapter: cid && isFx(cid) ? tx("s_grp") : tx("s_ch") }[s] || "");
  function aiBody(it) {
    let html = md2html(it.md);
    // Practice questions: keep the AI's draft answers behind a separate reveal.
    if (it.act === "quiz" || (it.acts && it.acts.includes("quiz"))) {
      html = html.replace(/<h(\d)>(Answers|Cevaplar|Yanıtlar)<\/h\1>([\s\S]*)$/i, (_, lv, name, rest) => `<details class="draft"><summary>${esc(tx("draft"))}</summary>${rest}</details>`);
    }
    // [card N] references (chapter scope) become links to the cited card
    if (it.scope === "chapter" && isFx(it.cid) && FXM()) {
      const c = cardById(it.cid);
      if (c) html = html.replace(/\[formula (\d+)\]/gi, (m, n) => { const x = FXM().groupItem(c, Number(n)); return x ? `<button class="btn small" data-fx-open="${esc(x.id)}">${esc(tx("open_fx"))} ${n}</button>` : m; });
    } else if (it.scope === "chapter") {
      const c = cardById(it.cid); const ch = c && H.DECK.chapters.find((x) => x.no === c.ch);
      if (ch) html = html.replace(/\[card (\d+)\]/gi, (m, n) => { const k = ch.cards[Number(n) - 1]; return k ? `<button class="btn small" data-ai="open" data-open="${esc(k.id)}">${esc(tx("open_card"))} ${n}</button>` : m; });
    }
    return html;
  }
  function itemHTML(it) {
    if (it.k === "local") return `<div class="ai-item local" id="ai-${esc(it.id)}"><div class="ai-item-h"><b>${esc(tx("local"))}</b><span class="muted small">${esc(tx(isFx(it.cid || "") ? "local_note_fx" : "local_note"))}</span><span class="ai-spacer"></span><button class="btn small ghost" data-ai="del" data-i="${esc(it.id)}" aria-label="${esc(tx("del"))}">✕</button></div><div class="ai-md">${it.html}</div></div>`;
    const meta = [scopeName(it.scope, it.cid), it.len ? LEN[it.len][L()] : ""].filter(Boolean).join(" · ");
    const live = it.status === "stream";
    const tools = live ? `<button class="btn small" data-ai="stop" data-i="${it.id}">■ ${esc(tx("stop"))}</button>`
      : `${it.k !== "ask" && it.len ? `<button class="btn small ghost" data-ai="relen" data-d="-1" data-i="${it.id}" ${it.len === "short" ? "disabled" : ""}>${esc(tx("shorter"))}</button><button class="btn small ghost" data-ai="relen" data-d="1" data-i="${it.id}" ${it.len === "long" ? "disabled" : ""}>${esc(tx("longer"))}</button>` : ""}
        ${it.status === "done" && it.md ? `<button class="btn small ghost" data-ai="edit" data-i="${it.id}">✎ ${esc(tx("edit"))}</button>` : ""}
        <button class="btn small ghost" data-ai="redo" data-i="${it.id}">↻ ${esc(tx("redo"))}</button>
        <button class="btn small ghost" data-ai="copy" data-i="${it.id}">⧉ ${esc(tx("copy"))}</button>
        <button class="btn small ghost" data-ai="del" data-i="${it.id}" aria-label="${esc(tx("del"))}">✕</button>`;
    const status = live ? `<div class="ai-status"><span class="ai-spin"></span>${it.searching ? esc(tx("searching")) + (it.searching.trim() ? `: “${esc(it.searching)}”` : "") + "…" : esc(tx("thinking"))}</div>` : "";
    const src = it.src && it.src.length ? `<div class="ai-src"><span>${esc(tx("sources"))}:</span>${it.src.map((s, j) => `<a href="${esc(s.url)}" target="_blank" rel="noopener">${j + 1}. ${esc(s.title)}</a>`).join("")}</div>` : "";
    const err = it.err ? `<div class="ai-err" role="alert">${esc(it.err)}</div>` : "";
    const cut = it.cut && it.status === "done" ? `<div class="ai-err">${esc(tx("cut"))}</div>` : "";
    const gen = it.md && it.status === "done" ? (it.edited ? `<div class="ai-gen ai-edited-note">✎ ${esc(tx("edited_note"))} <button class="btn small ghost" data-ai="revert" data-i="${it.id}">${esc(tx("revert"))}</button></div>` : `<div class="ai-gen">${it.model ? `<b>${esc(it.model)}</b>${it.at ? " · " + esc(new Date(it.at).toLocaleString(L() === "tr" ? "tr-TR" : "en-GB", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" })) : ""} — ` : ""}${esc(tx("gen"))}</div>`) : "";
    return `<div class="ai-item${it.k === "ask" ? " ask" : ""}" id="ai-${it.id}">
      <div class="ai-item-h"><b>${esc(itemLabel(it))}</b><span class="muted small">${esc(meta)}</span>${it.edited ? `<span class="tag ai-edited">✎ ${esc(tx("edited"))}</span>` : ""}<span class="ai-spacer"></span>${tools}</div>
      ${it.k === "ask" ? `<div class="ai-q">${it.sel && it.scope === "sel" ? `<div class="ai-quote">❝ ${esc(it.sel.length > 200 ? it.sel.slice(0, 200) + "…" : it.sel)}</div>` : ""}${esc(it.q)}</div>` : ""}
      ${status}<div class="ai-md">${it.md ? aiBody(it) : ""}</div>${err}${cut}${gen}${src}</div>`;
  }
  function boxes(cid) { return Array.from(document.querySelectorAll(".ai[data-cid]")).filter((b) => b.dataset.cid === cid); }
  function paintThread(cid) {
    const th = ST.threads[tkey(cid)];
    boxes(cid).forEach((b) => { const tEl = b.querySelector(".ai-thread"); tEl.innerHTML = th ? th.items.map((x) => itemHTML(Object.assign(x, { cid }))).join("") : ""; H.math(tEl); });
  }
  function paintItem(cid, it) {
    it.cid = cid;
    boxes(cid).forEach((b) => {
      const old = b.querySelector("#ai-" + CSS.escape(it.id));
      if (!old) { paintThread(cid); return; }
      const wrap = document.createElement("div"); wrap.innerHTML = itemHTML(it);
      const nu = wrap.firstElementChild; old.replaceWith(nu); H.math(nu);
    });
  }
  function scrollTo(cid, iid) { const b = boxes(cid)[0]; const n = b && b.querySelector("#ai-" + CSS.escape(iid)); if (n) n.scrollIntoView({ block: "nearest" }); }
  function repaintHead(cid) {
    boxes(cid).forEach((b) => {
      const c = cardById(cid); const tmp = document.createElement("div"); tmp.innerHTML = block(c);
      const nu = tmp.firstElementChild; const ta = b.querySelector("textarea"); const v = ta ? ta.value : "";
      nu.open = b.open; b.replaceWith(nu); nu.querySelector("textarea").value = v;
      paintThread(cid);
    });
  }
  function mount(root) { (root || document).querySelectorAll(".ai[data-cid]").forEach((b) => paintThread(b.dataset.cid)); }

  // ---------- events ----------
  function findItem(cid, iid) { const th = ST.threads[tkey(cid)]; return th && th.items.find((x) => x.id === iid); }
  // ---------- editing an AI answer (the learner's version replaces the shown text; the AI original is kept) ----------
  function startEdit(cid, it) {
    boxes(cid).forEach((b, j) => {
      const n = b.querySelector("#ai-" + CSS.escape(it.id)); if (!n || j > 0) return;
      const md = n.querySelector(".ai-md");
      md.innerHTML = `<label class="sr-only" for="ed-${esc(it.id)}">${esc(tx("edit"))}</label><textarea class="ai-edit" id="ed-${esc(it.id)}" rows="${Math.min(24, Math.max(6, it.md.split("\n").length + 2))}" spellcheck="false"></textarea>
        <div class="hint small">${esc(tx("edit_hint"))}</div>
        <div class="row" style="margin-top:6px"><button class="btn primary small" data-ai="edit-save" data-i="${esc(it.id)}">${esc(tx("save"))}</button><button class="btn small" data-ai="edit-cancel" data-i="${esc(it.id)}">${esc(H.t("cancel"))}</button></div>`;
      const ta = md.querySelector("textarea"); ta.value = it.md; ta.focus();
    });
  }
  function saveEdit(cid, it) {
    const b = boxes(cid)[0]; const ta = b && b.querySelector("#ed-" + CSS.escape(it.id)); if (!ta) return;
    const v = ta.value.replace(/\s+$/, "");
    if (v === it.md) { paintItem(cid, it); return; }
    if (!it.edited) { it.orig = it.md; it.edited = true; }
    it.md = v; if (it.md === it.orig) { delete it.orig; it.edited = false; }
    saveState(); paintItem(cid, it); H.toast(H.t("saved"));
  }
  async function send(box) {
    const cid = box.dataset.cid; const u = ui(cid);
    const ta = box.querySelector("textarea"); const q = ta.value.trim(); if (!q) return;
    if (!(await consented())) return; // keep the typed question if the user says no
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
    if (kind === "open") { const id = b.dataset.open; if (H.openCard) H.openCard(id); return; }
    if (kind === "local") { const th = thread(cid); const c = cardById(cid); th.items = th.items.filter((x) => x.k !== "local"); th.items.push(localItem(c)); paintThread(cid); return; }
    if (kind === "scope") { u.scope = b.dataset.v; repaintHead(cid); return; }
    if (kind === "len") { ST.cfg.len = b.dataset.v; saveState(); box.querySelectorAll('[data-ai="len"]').forEach((x) => x.setAttribute("aria-pressed", String(x.dataset.v === ST.cfg.len))); return; }
    if (kind === "act") {
      const a = b.dataset.v;
      if (u.combo) { const i = u.combo.indexOf(a); i >= 0 ? u.combo.splice(i, 1) : u.combo.push(a); repaintHead(cid); return; }
      const len = NO_LEN.has(a) ? null : ST.cfg.len;
      const scope = u.scope === "sel" && !u.sel ? "card" : u.scope;
      const th = ST.threads[tkey(cid)];
      const same = th && th.items.find((x) => x.k === "act" && x.act === a && x.len === len && x.scope === scope && x.sel === (scope === "sel" ? u.sel : "") && x.status !== "error");
      if (same) { scrollTo(cid, same.id); const n = box.querySelector("#ai-" + CSS.escape(same.id)); if (n) { n.classList.add("flash"); setTimeout(() => n.classList.remove("flash"), 900); } return; }
      run(cid, { k: "act", act: a, len, scope, sel: scope === "sel" ? u.sel : "" });
      return;
    }
    if (kind === "combo-run") { const scope = u.scope === "sel" && !u.sel ? "card" : u.scope; run(cid, { k: "combo", acts: u.combo.slice(), len: ST.cfg.len, scope, sel: scope === "sel" ? u.sel : "" }); u.combo = []; repaintHead(cid); return; }
    if (kind === "combo-clear") { u.combo = []; repaintHead(cid); return; }
    if (kind === "send") { send(box); return; }
    const it = findItem(cid, b.dataset.i); if (!it) return;
    if (kind === "stop") { if (api() && it.req) api().abort(it.req); return; }
    if (kind === "copy") { (navigator.clipboard ? navigator.clipboard.writeText(it.md || plain(it.html)) : Promise.reject()).then(() => H.toast(tx("copied")), () => {}); return; }
    if (kind === "edit") { startEdit(cid, it); return; }
    if (kind === "edit-save") { saveEdit(cid, it); return; }
    if (kind === "edit-cancel") { paintItem(cid, it); return; }
    if (kind === "revert") { if (it.edited) { it.md = it.orig; delete it.orig; it.edited = false; saveState(); paintItem(cid, it); } return; }
    if (kind === "del") { const th = ST.threads[tkey(cid)]; th.items = th.items.filter((x) => x !== it); saveState(); paintThread(cid); return; }
    if (kind === "redo" || kind === "relen") {
      const th = ST.threads[tkey(cid)]; th.items = th.items.filter((x) => x !== it);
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
    if (e.target && e.target.matches && e.target.matches(".ai-ask textarea") && e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); send(e.target.closest(".ai")); }
    if (e.target && e.target.matches && e.target.matches("textarea.ai-edit")) {
      const box = e.target.closest(".ai"); const it = box && findItem(box.dataset.cid, e.target.id.slice(3));
      if (it && e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); saveEdit(box.dataset.cid, it); }
      else if (it && e.key === "Escape") { e.preventDefault(); e.stopImmediatePropagation(); paintItem(box.dataset.cid, it); }
    }
  });
  document.addEventListener("toggle", (e) => {
    const el = e.target;
    if (el && el.classList && el.classList.contains("ai")) { ST.cfg.open = el.open; saveState(); }
    if (el && el.matches && el.matches("[data-ai-ctx]") && el.open) { const box = el.closest(".ai"); const c = cardById(box.dataset.cid); el.querySelector(".ai-ctx-body").innerHTML = previewHTML(c); }
  }, true);

  // "✦ Ask" bubble on text selection — only inside a revealed answer
  const bubble = document.createElement("button");
  bubble.className = "ai-bubble"; bubble.hidden = true; bubble.type = "button";
  if (document.body) document.body.appendChild(bubble); else document.addEventListener("DOMContentLoaded", () => document.body.appendChild(bubble));
  let pending = null;
  document.addEventListener("mouseup", (e) => {
    if (e.target === bubble) return;
    setTimeout(() => {
      const s = window.getSelection(); const text = s ? s.toString().trim() : "";
      if (!text || text.length < 2 || !s.rangeCount) { bubble.hidden = true; pending = null; return; }
      const node = s.anchorNode && (s.anchorNode.nodeType === 1 ? s.anchorNode : s.anchorNode.parentElement);
      const wrap = node && node.closest(".answer-wrap, .fx-detail");
      if (!wrap || node.closest(".ai")) { bubble.hidden = true; return; }
      const box = wrap.querySelector(".ai[data-cid]"); if (!box) { bubble.hidden = true; return; }
      const r = s.getRangeAt(0).getBoundingClientRect();
      pending = { cid: box.dataset.cid, text: text.slice(0, 4000) };
      bubble.textContent = tx("bubble");
      bubble.style.left = Math.max(8, Math.min(window.innerWidth - 90, r.left + r.width / 2 - 36)) + "px";
      bubble.style.top = Math.max(8, r.top - 44) + "px";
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
    const b = boxes(cid)[0]; if (b) { b.open = true; b.querySelector("textarea").focus(); b.querySelector(".ai-selq").scrollIntoView({ block: "center" }); }
  });
  document.addEventListener("scroll", () => { bubble.hidden = true; }, true);

  // ---------- settings ----------
  function modelOptions() {
    const list = (ST.cfg.models && ST.cfg.models.length ? ST.cfg.models.map((m) => [m.id, { en: m.name || m.id, tr: m.name || m.id }]) : MODELS);
    const ids = list.map((m) => m[0]);
    const all = ids.includes(ST.cfg.model) ? list : [[ST.cfg.model, { en: ST.cfg.model, tr: ST.cfg.model }]].concat(list);
    return all.map((m) => `<option value="${esc(m[0])}" ${ST.cfg.model === m[0] ? "selected" : ""}>${esc(lab(m[1]))}</option>`).join("");
  }
  function settingsHTML() {
    const lens = Object.keys(LEN).map((k) => `<option value="${k}" ${ST.cfg.len === k ? "selected" : ""}>${LEN[k][L()]}</option>`).join("");
    return `<h2>${esc(tx("set_h"))}</h2><p class="hint">${esc(tx("set_p"))}</p>
      ${api() ? "" : `<p class="ai-err">${esc(tx("unavailable"))}</p>`}
      <div class="muted small" id="aiKeyStat" aria-live="polite"></div>
      <div class="field"><label for="aiKey">${esc(tx("key"))}</label><input id="aiKey" type="password" autocomplete="off" spellcheck="false" placeholder="${esc(tx("key_ph"))}"></div>
      <div class="row"><button class="btn primary" id="aiKeySave">${esc(tx("key_save"))}</button><button class="btn" id="aiKeyDel">${esc(tx("key_del"))}</button></div>
      <h3>${esc(tx("model"))}</h3><p class="hint">${esc(tx("model_hint"))}</p>
      <div class="field"><label for="aiModel">${esc(tx("model"))}</label><select id="aiModel">${modelOptions()}</select></div>
      <div class="field"><label for="aiModelCustom">${esc(tx("model_custom"))}</label><input id="aiModelCustom" type="text" spellcheck="false" placeholder="claude-…" value=""></div>
      <div class="row"><button class="btn" id="aiLoad">${esc(tx("model_load"))}</button><button class="btn" id="aiTest">${esc(tx("test"))}</button></div>
      <div id="aiTestOut" class="muted small" aria-live="polite" style="margin-top:8px"></div>
      <div class="field"><label for="aiLen">${esc(tx("len"))}</label><select id="aiLen">${lens}</select></div>
      <label class="check"><input id="aiWeb" type="checkbox" ${ST.cfg.web ? "checked" : ""}><span>${esc(tx("web"))}</span></label>`;
  }
  function bindSettings(root) {
    const $ = (s) => root.querySelector(s);
    const out = $("#aiTestOut");
    const paintKey = () => { $("#aiKeyStat").textContent = keyState.has ? `${tx("key_has")}${keyState.tail})` + (keyState.plain ? " — " + tx("key_ok_plain") : "") : tx("key_none"); };
    refreshKey().then(paintKey); paintKey();
    $("#aiKeySave").onclick = () => { const v = $("#aiKey").value.trim(); if (!v || !api()) return;
      const done = (s) => { keyState = s; $("#aiKey").value = ""; paintKey(); H.toast(tx(s.plain ? "key_ok_plain" : "key_ok")); };
      api().setKey(v).then(async (s) => {
        if (s && s.error === "no-encryption") {
          // the OS cannot encrypt here (no keychain): store unencrypted only with explicit consent
          const yes = H.confirmDialog ? await H.confirmDialog(tx("key_plain_h"), tx("key_plain_q"), tx("key_plain_ok"), true) : false;
          if (!yes) { H.toast(tx("key_not_saved"), true); return; }
          return api().setKey(v, true).then(done);
        }
        done(s);
      }); };
    $("#aiKeyDel").onclick = () => { if (!api()) return; api().setKey("").then((s) => { keyState = s; paintKey(); }); };
    $("#aiModel").onchange = (e) => { ST.cfg.model = e.target.value; saveState(); H.toast(H.t("saved")); };
    $("#aiModelCustom").onchange = (e) => { const v = e.target.value.trim(); if (!v) return; ST.cfg.model = v; saveState(); $("#aiModel").innerHTML = modelOptions(); H.toast(H.t("saved")); };
    $("#aiLen").onchange = (e) => { ST.cfg.len = e.target.value; saveState(); H.toast(H.t("saved")); };
    $("#aiWeb").onchange = (e) => { ST.cfg.web = e.target.checked; saveState(); H.toast(H.t("saved")); };
    $("#aiLoad").onclick = () => {
      if (!api() || !api().models) { out.textContent = tx("unavailable"); return; }
      out.textContent = tx("testing");
      api().models().then((list) => {
        if (!Array.isArray(list)) throw new Error((list && list.message) || "no list");
        ST.cfg.models = list.map((m) => ({ id: m.id, name: m.display_name || m.id })); saveState();
        $("#aiModel").innerHTML = modelOptions(); out.textContent = tx("model_loaded", { n: list.length });
      }).catch((err) => { out.textContent = `${tx("e_gen")}: ${(err && err.message) || err}`; });
    };
    $("#aiTest").onclick = () => {
      if (!api()) { out.textContent = tx("unavailable"); return; }
      if (!online()) { out.textContent = tx("offline"); return; }
      out.textContent = tx("testing");
      let txt = "";
      api().start("test" + Date.now(), { model: ST.cfg.model, max_tokens: 20, messages: [{ role: "user", content: "Reply with the single word: OK" }] }, (type, data) => {
        if (type === "text") txt += data;
        else if (type === "done") out.textContent = `${tx("test_ok")} (${ST.cfg.model}: ${txt.trim()})`;
        else if (type === "error") out.textContent = data.code === "nokey" ? tx("nokey") : data.status === 401 || data.status === 403 ? tx("e_key") : data.status === 404 ? tx("e_model") + ` (${ST.cfg.model})` : `${tx("e_gen")} ${data.status || ""} ${data.message || ""}`;
      });
    };
  }

  window.NeftciAI = {
    init(helpers) { H = helpers; H.openCard = H.openCard || null; loadState(); return refreshKey(); },
    block, mount, settingsHTML, bindSettings, md2html, cardContext: (c, s, sel) => cardContext(c, s, sel), buildBody,
    exportState: () => snapshot(),
    importState: (s) => { const cur = snapshot(); const merged = { cfg: cur.cfg, threads: Object.assign({}, (s && s.threads) || {}, cur.threads) }; ST.threads = merged.threads; restoreItems(); return merged; },
    setOpenCard(fn) { H.openCard = fn; },
  };
})();
