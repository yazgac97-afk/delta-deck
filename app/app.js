/* Delta Deck 1.2 — application shell and workspaces.
   Depends on: SRS (srs.js), DDCore (core.js), DDStore (storage.js), DDPlatform (platform.js), NeftciAI (ai.js), DDFormulas (fx.js), DD_META. */
(async function () {
  "use strict";
  const SRS = window.SRS, C = window.DDCore, Store = window.DDStore, P = window.DDPlatform, META = window.DD_META || {};
  const AI = window.NeftciAI;
  const FXM = window.DDFormulas && window.DDFormulas.count ? window.DDFormulas : null;
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
  const now = () => (window.__ddNow ? window.__ddNow() : Date.now()); // injectable clock for tests
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  // ---------- books ----------
  const BOOKS = (window.DD_BOOKS || []).filter((b) => b && b.data && b.data.chapters && b.data.chapters.length);
  BOOKS.forEach((b) => {
    Object.keys(b.data.types).forEach((k) => { if (META.types && META.types[k]) Object.assign(b.data.types[k], META.types[k]); });
    b.meta = (META.books && META.books[b.code]) || { author: "", title: b.short, edition: { en: "", tr: "" } };
  });
  const DECKS = {}; BOOKS.forEach((b) => (DECKS[b.code] = C.indexDeck(b.data)));
  const KNOWN = {}; BOOKS.forEach((b) => (KNOWN[b.code] = new Set((DECKS[b.code].pool || DECKS[b.code].all).map((c) => c.id))));
  const storeKeys = {}; BOOKS.forEach((b) => (storeKeys[b.code] = b.store));
  const storeInfo = await Store.init(storeKeys);

  // ---------- global prefs ----------
  const G = Object.assign({ lang: "tr", theme: "tradermath", book: BOOKS[0].code, rail: false, fontScale: 100, motion: "system", diagDark: true, countdown: true, tourSeen: false }, Store.get("global") || {});
  // 1.5.0: the interface moved to the TraderMath look; switch once, any theme picked afterwards is kept
  if (!G.tm15) { G.theme = "tradermath"; G.tm15 = true; }
  if (!BOOKS.some((b) => b.code === G.book)) G.book = BOOKS[0].code;
  const saveG = () => Store.put("global", G).catch(() => {});
  const UI = Object.assign({ route: "today", search: { q: "", scope: "book", ch: "", type: "", fig: false, note: false, scroll: 0 } }, Store.get("ui") || {});
  let uiTimer; const saveUI = () => { clearTimeout(uiTimer); uiTimer = setTimeout(() => Store.put("ui", UI).catch(() => {}), 300); };

  // ---------- per-book state ----------
  const STATES = {};
  function bookState(code) {
    if (!STATES[code]) STATES[code] = C.normalizeBookState(Store.get("book:" + code) || null, DECKS[code]);
    return STATES[code];
  }
  let BOOK = BOOKS.find((b) => b.code === G.book);
  let DECK = DECKS[BOOK.code];
  let S = bookState(BOOK.code);
  const persist = (code, st) => Store.put("book:" + code, st || STATES[code]);
  let saveTimer; const saveSoon = () => { clearTimeout(saveTimer); const code = BOOK.code; saveTimer = setTimeout(() => persist(code).catch((e) => toast(t("save_err") + " " + e.message, true)), 250); };

  // ---------- i18n ----------
  const T = {
    en: {
      today: "Dashboard", study: "Practice", read: "Read", search: "Search", formulas: "Dirty Formulas", back_formulas: "Back to the formula", xref_h: "In other books", xref_sub: "The same idea, as other books on your shelf treat it", xref_open: "Open in that book", xref_back: "Back to", xref_shared: "Shared topic", xref_ai: "Compare with AI", logic_btn: "Explain the Logic", logic_show: "Show the logic explanation", logic_sub: "step by step, with the reason for each step", recall_ph: "Type your answer first (optional). Ctrl+Enter shows the answer.", recall_lbl: "Your answer", recall_cmp: "Compare with AI", lapse_note: "You missed this one last time. Start with the intuition and the simple version below.", fx_h: "Formula on this card", fx_hn: "Formulas on this card", fx_exact: "Exact form", fx_open: "Formula and calculator", fx_dirty: "≈ dirty approximation", fx_exactk: "= exact", bullets_lbl: "Show long answers as bullet points", recall_set: "Show a box to type my answer before revealing it", fxq_set: "Ask a formula question now and then in Practice (does not change card schedules)", concepts: "Concepts", concepts_sub: "{n} finance concepts, each with the cards that cover it in every book", c_cards: "{n} cards · {b} books", c_study: "Study these {n} cards", c_only: "Studying one concept only: {c}", c_clear: "Back to the normal queue", c_back: "All concepts", c_find: "Find a concept…", c_none: "No concept matches.", c_page: "Concept page", c_back_to: "Back to the concept", q_more: "Details", notebook: "Notebook", nb_save: "Save to notebook", nb_saved: "Saved to your notebook", nb_already: "Already in your notebook", nb_imp: "Important", nb_meth: "Method", nb_plain: "Note", nb_all: "All", nb_sub: "What you saved while studying: cards, AI explanations and formulas. Copy them to OneNote whenever you like.", nb_empty: "Nothing saved yet. Use \u201cSave to notebook\u201d under an answer, an AI explanation or a formula.", nb_find: "Search the notebook…", nb_on: "Copy for OneNote", nb_on_all: "Copy all shown for OneNote", nb_copied: "Copied for OneNote: formulas paste as real equations, no empty lines.", nb_copied_txt: "Copied as text (formulas as $LaTeX$). This device does not allow formatted copying.", nb_kind_sel: "Selection", grab_btn: "Select part of the page (S)", zoom: "Zoom", zoom_in: "Zoom in", zoom_out: "Zoom out", zoom_reset: "Reset to 100%", zoom_hint: "Everything gets bigger or smaller. Ctrl + / Ctrl − / Ctrl 0, Ctrl + mouse wheel, or pinch with two fingers on a phone.", nb_md: "Download as Markdown", nb_del: "Remove", nb_del_q: "Remove this from your notebook?", nb_open: "Open the card", nb_tag: "Label", nb_kind_card: "Card", nb_kind_ai: "AI explanation", nb_kind_fx: "Formula", nb_pick: "Save as", nb_mynote: "Your note (optional)", stats: "Progress", method: "Method", settings: "Settings", more: "More", library: "Library",
      collapse: "Collapse sidebar", expand: "Expand sidebar", skip: "Skip to content", lang: "Language", theme: "Theme",
      th_tradermath: "TraderMath", th_system: "System", th_dark: "Dark", th_light: "Light", th_contrast: "High contrast",
      books_h: "Books", book_sets: "sets", due: "due", cards: "cards", switch_q: "Switch book?", switch_p: "Your place in this session ({b}) is saved. You can resume it when you come back.", switch_ok: "Switch", cancel: "Cancel", close: "Close",
      learning_now: "Learning now", reviews_due: "Reviews due", new_avail: "New available", studied_today: "Studied today",
      start: "Start Study", resume: "Resume Study", streak: "Day streak", cards_n: "{n} cards",
      q_line: "This session: {n} cards — {l} learning, {r} reviews, {w} new.",
      q_due: "{n} reviews due in this scope; {q} fit today's review limit ({lim}).", q_over: "{n} more reviews are due but over the daily limit — raise it in Settings › Study.",
      q_new: "{e} new cards eligible; {q} queued by today's new-card limit ({lim}/day, {d} already studied).", q_later: "Learning cards due later today: {n}.", q_next: "Next card due: {t}.",
      empty_done: "You're done for now.", empty_scope: "No chapters or card types are selected.", empty_new_limit: "Today's new-card limit is reached.", empty_rev_limit: "Today's review limit is reached.", empty_all: "Every card in this scope has been seen and nothing is due.",
      act_search: "Search", act_read: "Read", act_scope: "Change chapters", act_extra: "Study new cards anyway",
      scope_h: "Study scope", scope_all: "All chapters", scope_sel: "Selected chapters: {n} of {m}", scope_bw: "Book-wide set included", scope_change: "Change scope", scope_order_i: "New cards are interleaved across the selected chapters.", scope_order_b: "New cards come in book order.",
      types_all: "All card types", types_some: "{n} of {m} card types", scope_find: "Find a chapter…", all: "All", none: "None", done: "Done", pages: "pp.", ch_counts: "{n} new · {d} due",
      chapter: "Chapter", whole_book: "Book-wide set", card_types: "Card types",
      remain_new: "New", remain_learn: "Learning", remain_rev: "Review", remaining: "Remaining",
      reveal: "Reveal Answer", again: "Again", hard: "Hard", good: "Good", easy: "Easy", undo: "Undo", in_: "in", next_due: "next review",
      dock_note: "Intervals shown are the ones saved when you rate.", committing: "Saving…",
      sketch: "Sketch the cash flows or payoff first, then reveal.", scratch: "Scratchpad", clear: "Clear", scratch_note: "Offline sketch area — not saved and not graded.",
      deep: "Deep Dive", d_intu: "Intuition", d_simple: "Simple Version", d_sym: "Symbols", d_steps: "Step by Step", d_real: "Real World", d_use: "What It Is For", d_hook: "Memory Hook",
      hook_cond: "A memory aid, not a rule: it holds under the card's stated model and conditions.", expand_all: "Expand all", collapse_all: "Collapse all",
      note_h: "Source and check note", source: "Source", edition: "ed.", expand_fig: "Expand diagram", show_table: "Values table", hide_table: "Hide table", fig_h: "Diagram",
      scope_override: "This session is limited to {c}.", clear_override: "Use my saved scope",
      session_hint: "Exit session", exit: "Exit",
      sel_ch: "Chapter", jump: "Go to card", position: "Card {i} of {n}", prev: "Previous", next: "Next", selftest: "Self-test", selftest_on: "Self-test — answers hidden, nothing is graded or scheduled.",
      reveal_ng: "Reveal (no grading)", hide: "Hide answer", study_ch: "Study this chapter", study_ch_q: "Study only {c}?", study_ch_p: "Starts a session limited to this chapter. Cards are graded and scheduled normally; your saved study scope does not change.", study_ok: "Start", back_search: "Back to search",
      s_ph: "Search questions, answers, deep dives, notes, chapters… (TR + EN)", s_this: "This book", s_all: "All books", s_any_ch: "All chapters", s_any_type: "All types", s_fig: "Has diagram", s_note: "Has check note", s_results: "{n} results", s_more: "Showing first {n}.", s_in: "matched in", s_empty: "Type at least 2 characters.", s_none: "No matches. Try the other language or a symbol name (sigma, delta…).",
      m_q: "question", m_a: "answer", m_d: "deep dive", m_n: "note", m_c: "chapter", m_t: "card type", m_s: "source",
      st_scope: "Scope", st_book: "This book", st_all: "All books", st_new: "New", st_learn: "Learning", st_rev_due: "Review — due today", st_rev_later: "Review — later", st_mature: "Mature (≥21 days)", st_ret: "Recall (30 days, reviews)", st_ret_n: "{ok} of {n} reviews recalled", st_ret_few: "not enough reviews yet ({n} / 20)",
      st_7: "Scheduled — next 7 days", st_14: "Actual — last 14 days", st_events: "review events", st_distinct: "distinct cards", st_table: "Show as table", st_chart: "Show as chart", st_ch: "By chapter", st_total: "Total", st_due: "Due today", st_prog: "Seen",
      st_defs: "Definitions", def_new: "never studied", def_learn: "in learning or relearning steps (minutes)", def_rev: "graduated; scheduled in days", def_mature: "review interval of 21 days or more", def_day: "a study day runs from 04:00 to 04:00 local time",
      day: "Day", count: "Count",
      set_general: "General", set_display: "Display & Accessibility", set_study: "Study", set_data: "Data & Backup", set_ai: "AI", set_keys: "Keyboard Shortcuts", set_about: "About",
      font: "Text size", motion: "Motion", motion_sys: "Follow system", motion_red: "Reduce motion", rail: "Collapse sidebar to icons",
      new_per_day: "New cards per day", max_rev: "Maximum reviews per day", interleave: "Interleave new cards across chapters", deep_open: "Open Deep Dive sections by default", book_note: "These limits apply to the current book ({b}).",
      saved: "Saved", save_err: "Saving failed:", grade_err: "Couldn't save this rating — nothing was changed. Try again.",
      exp_all: "Export all books", exp_book: "Export this book", imp: "Import backup…", reset: "Reset progress…",
      exp_done: "Backup exported", transfer_h: "Moving progress between Windows and Android", transfer_p: "On the source device: Settings › Data & Backup › Export all books, then copy the file (cloud drive, e-mail, USB). On the other device: Import backup… — you'll see what will be added before anything changes. Importing merges: a card keeps whichever review is newer, nothing is erased, and re-importing the same file adds nothing. API keys are never in backups.",
      imp_h: "Import preview", imp_file: "File", imp_kind_v2: "Delta Deck backup (v2)", imp_kind_v1: "Delta Deck 1.0.0 export (one book)",
      i_book: "Book", i_add: "Added", i_upd: "Updated", i_same: "Unchanged", i_keep: "Kept (local newer)", i_unav: "Unavailable cards", i_bad: "Invalid records", i_ev: "Events added", i_dup: "Duplicate events",
      imp_go: "Import", nav_you: "You", chat: "AI chat", ai_panel: "AI chat panel", tm_sess_done: "Round complete", tm_recalled: "recalled", tm_cards: "Cards", tm_new: "New", tm_time: "Time", tm_per: "Per card", tm_round: "Round progress", books_switch: "Switch book", tm_session: "Session", tm_yourstats: "Your statistics", tm_how: "How today's queue works", tm_studied: "Cards studied", tm_mature: "Mature (21+ days)", tm_lib_sub: "{b} books · {c} cards · {f} formulas", tm_lib_ph: "Search books or authors", tm_filter: "Filter", tm_all: "All", tm_marked: "Bookmarked", cat_opt: "Options & volatility", cat_exo: "Equity derivatives & structured", cat_fe: "Financial engineering", cat_math: "Mathematics", tm_open: "Open {b}", tm_mark: "Bookmark", tm_tools: "Formulas and tools", tm_t_fx: "Dirty Formulas", tm_t_fx_p: "171 formulas with calculators and charts", tm_t_quiz: "Formula quiz", tm_t_quiz_p: "Timed rounds, typed answers, weak formulas", tm_t_lab: "Workbench", tm_t_lab_p: "Strategy lab and delta-hedging simulator", tm_t_sym: "Symbols", tm_t_sym_p: "Every symbol and its meanings across the books", tm_t_read: "Read", tm_t_read_p: "Go through the current book card by card", tm_t_search: "Search", tm_t_search_p: "Find any card in the current book", tm_skip: "any key skips", countdown_lbl: "3-2-1 countdown before short sessions and quiz rounds", cloze_tag: "List item {k} / {n}", cloze_tip: "A long list from one card, asked one item at a time", split_lbl: "Ask long numbered lists one item at a time (cards you have already studied stay as they are)", pal_h: "Go to or do anything", pal_ph: "Screen, formula, book, setting… or text to search in cards", pal_hint: "↑ ↓ to choose · Enter to open · Esc to close · / opens card search", pal_go: "Go to", pal_act: "Actions", pal_set: "Settings", pal_book: "Books", pal_cards: "Cards", pal_search: "Search cards for “{q}”", diag_dark: "Show diagrams on a dark background in the dark theme (colours kept)", est_min: "≈ {m} min", est_default: "typical pace until you have more reviews", est_total: "all books ≈ {m} min", quick_h: "Short session", quick_n: "{m} min", quick_done: "Short session done — {n} cards", quick_done_p: "Your schedule is saved. Stop here, or keep going with the rest of today's queue.", quick_more: "Keep going", quick_prog: "{d} / {n}", all_books: "All books", imp_done: "Import complete", undo_imp_h: "Undo the last import", undo_imp_p: "Before the import of {f} on {at} the app saved the previous state of everything that import changed.", undo_imp: "Restore the state before that import", undo_imp_q: "Progress, favourites, notes and AI threads go back to how they were before the import on {at}. Anything studied since then in the affected books is lost. Continue?", undo_imp_done: "Restored — reloading", imp_fail: "Import failed — nothing was changed:", imp_unknown: "not in this app", imp_unav_note: "Unavailable cards are kept aside and restored automatically if that content is added later.",
      reset_h: "Reset progress", reset_this: "This book only ({b})", reset_all: "All books", reset_what: "Will delete: progress on {c} cards and {e} review events. Settings are kept.", reset_export: "Export a backup first", reset_type: "Type {w} to confirm", reset_word: "RESET", reset_go: "Reset", reset_done: "Progress reset",
      keys_h: "Keyboard shortcuts", k_reveal: "Reveal answer (Study)", k_grade: "Rate a revealed card", k_undo: "Undo last rating", k_browse: "Previous / next card (Read)", k_search: "Card search", k_pal: "Command palette: screens, formulas, books, settings, short sessions", k_palnav: "Move and open in the palette", k_esc: "Close panel or dialog", k_selftest: "Reveal or hide in self-test",
      about_v: "Version", about_store: "Storage", about_mig: "Migrated from", about_none: "Fresh install", about_content: "Bundled content", about_content_v: "{b} books · {s} sets · {c} cards · {d} diagrams", about_lic: "Software licenses", about_priv: "Book texts are not included; cards paraphrase and cite pages. Private distribution.",
      tour: "Quick tour", tour_skip: "Skip", tour_next: "Next", tour_done: "Done", tour_hi: "New in 1.1: a cleaner study flow. Take the 4-step tour?",
      tour1: "Today shows exactly how many cards are queued and why. Start or resume with one click.", tour2: "In Study, recall before revealing. The four rating buttons stay docked at the bottom and show the next interval.", tour3: "Read lets you browse and self-test without changing your schedule.", tour4: "Search both languages from anywhere with Ctrl+K or /.",
      ai_open: "AI", offline: "Offline",
    },
    tr: {
      today: "Panel", study: "Pratik", read: "Oku", search: "Ara", formulas: "Dirty Formulas", back_formulas: "Formüle dön", xref_h: "Diğer kitaplarda", xref_sub: "Aynı fikir, raftaki başka kitaplarda nasıl işleniyor", xref_open: "O kitapta aç", xref_back: "Geri dön:", xref_shared: "Ortak konu", xref_ai: "AI ile karşılaştır", logic_btn: "Mantığıyla açıkla", logic_show: "Mantık açıklamasını göster", logic_sub: "adım adım, her adımın nedeniyle", recall_ph: "Önce kendi cevabını yaz (isteğe bağlı). Ctrl+Enter cevabı gösterir.", recall_lbl: "Senin cevabın", recall_cmp: "AI ile karşılaştır", lapse_note: "Bunu geçen sefer bilemedin. Aşağıdaki sezgi ve basit anlatımla başla.", fx_h: "Bu kartın formülü", fx_hn: "Bu kartın formülleri", fx_exact: "Tam hali", fx_open: "Formül ve hesaplayıcı", fx_dirty: "≈ kirli yaklaşım", fx_exactk: "= tam", bullets_lbl: "Uzun cevapları madde madde göster", recall_set: "Cevabı açmadan önce yazmam için kutu göster", fxq_set: "Pratik'te ara ara formül sorusu sor (kart takvimini değiştirmez)", concepts: "Kavramlar", concepts_sub: "{n} finans kavramı; her biri için onu işleyen kartlar, bütün kitaplarda", c_cards: "{n} kart · {b} kitap", c_study: "Bu {n} kartı çalış", c_only: "Sadece bir kavram çalışılıyor: {c}", c_clear: "Normal sıraya dön", c_back: "Tüm kavramlar", c_find: "Kavram ara…", c_none: "Eşleşen kavram yok.", c_page: "Kavram sayfası", c_back_to: "Kavrama dön", q_more: "Ayrıntılar", notebook: "Defter", nb_save: "Deftere kaydet", nb_saved: "Defterine kaydedildi", nb_already: "Zaten defterinde", nb_imp: "Önemli", nb_meth: "Yöntem", nb_plain: "Not", nb_all: "Tümü", nb_sub: "Çalışırken kaydettiklerin: kartlar, AI açıklamaları ve formüller. İstediğin zaman OneNote'a kopyalayabilirsin.", nb_empty: "Henüz kayıt yok. Bir cevabın, AI açıklamasının ya da formülün altındaki \u201cDeftere kaydet\u201d ile ekleyebilirsin.", nb_find: "Defterde ara…", nb_on: "OneNote için kopyala", nb_on_all: "Gösterilenlerin hepsini OneNote için kopyala", nb_copied: "OneNote için kopyalandı: formüller gerçek denklem olarak, satır arasında boşluk olmadan yapışır.", nb_copied_txt: "Metin olarak kopyalandı (formüller $LaTeX$). Bu cihaz biçimli kopyalamaya izin vermiyor.", nb_kind_sel: "Seçim", grab_btn: "Sayfanın bir parçasını seç (S)", zoom: "Yakınlaştırma", zoom_in: "Yakınlaştır", zoom_out: "Uzaklaştır", zoom_reset: "%100'e dön", zoom_hint: "Her şey büyür ya da küçülür. Ctrl + / Ctrl − / Ctrl 0, Ctrl + fare tekerleği ya da telefonda iki parmakla sıkıştır.", nb_md: "Markdown olarak indir", nb_del: "Kaldır", nb_del_q: "Bu kayıt defterinden kaldırılsın mı?", nb_open: "Kartı aç", nb_tag: "Etiket", nb_kind_card: "Kart", nb_kind_ai: "AI açıklaması", nb_kind_fx: "Formül", nb_pick: "Şöyle kaydet", nb_mynote: "Kendi notun (isteğe bağlı)", stats: "İlerleme", method: "Yöntem", settings: "Ayarlar", more: "Diğer", library: "Kütüphane",
      collapse: "Kenar çubuğunu daralt", expand: "Kenar çubuğunu genişlet", skip: "İçeriğe geç", lang: "Dil", theme: "Tema",
      th_tradermath: "TraderMath", th_system: "Sistem", th_dark: "Koyu", th_light: "Açık", th_contrast: "Yüksek kontrast",
      books_h: "Kitaplar", book_sets: "set", due: "zamanı gelen", cards: "kart", switch_q: "Kitap değiştirilsin mi?", switch_p: "Bu oturumdaki yerin ({b}) kaydedildi. Geri dönünce kaldığın yerden devam edebilirsin.", switch_ok: "Değiştir", cancel: "Vazgeç", close: "Kapat",
      learning_now: "Şu an öğreniliyor", reviews_due: "Tekrarı gelen", new_avail: "Yeni kart", studied_today: "Bugün çalışılan",
      start: "Çalışmaya başla", resume: "Çalışmaya devam et", streak: "Gün serisi", cards_n: "{n} kart",
      q_line: "Bu oturum: {n} kart — {l} öğrenme, {r} tekrar, {w} yeni.",
      q_due: "Bu kapsamda {n} tekrar zamanı gelmiş; bugünkü tekrar sınırına ({lim}) {q} tanesi sığıyor.", q_over: "{n} tekrar daha zamanı gelmiş ama günlük sınırın üstünde — Ayarlar › Çalışma'dan artırabilirsin.",
      q_new: "{e} yeni kart uygun; bugünkü yeni kart sınırıyla ({lim}/gün, {d} tanesi çalışıldı) {q} tanesi sırada.", q_later: "Bugün daha sonra gelecek öğrenme kartı: {n}.", q_next: "Sıradaki kartın zamanı: {t}.",
      empty_done: "Şimdilik bu kadar.", empty_scope: "Hiç bölüm ya da kart türü seçili değil.", empty_new_limit: "Bugünkü yeni kart sınırına ulaşıldı.", empty_rev_limit: "Bugünkü tekrar sınırına ulaşıldı.", empty_all: "Bu kapsamdaki tüm kartlar görüldü ve zamanı gelen kart yok.",
      act_search: "Ara", act_read: "Oku", act_scope: "Bölümleri değiştir", act_extra: "Yine de yeni kart çalış",
      scope_h: "Çalışma kapsamı", scope_all: "Tüm bölümler", scope_sel: "Seçili bölümler: {n} / {m}", scope_bw: "Kitap geneli seti dahil", scope_change: "Kapsamı değiştir", scope_order_i: "Yeni kartlar seçili bölümler arasında karışık gelir.", scope_order_b: "Yeni kartlar kitap sırasıyla gelir.",
      types_all: "Tüm kart türleri", types_some: "{n} / {m} kart türü", scope_find: "Bölüm ara…", all: "Hepsi", none: "Hiçbiri", done: "Tamam", pages: "s.", ch_counts: "{n} yeni · {d} zamanı gelen",
      chapter: "Bölüm", whole_book: "Kitap geneli set", card_types: "Kart türleri",
      remain_new: "Yeni", remain_learn: "Öğrenme", remain_rev: "Tekrar", remaining: "Kalan",
      reveal: "Cevabı göster", again: "Tekrar", hard: "Zor", good: "İyi", easy: "Kolay", undo: "Geri al", in_: "", next_due: "sonraki tekrar",
      dock_note: "Gösterilen aralıklar, değerlendirince kaydedilenlerin aynısıdır.", committing: "Kaydediliyor…",
      sketch: "Önce nakit akışlarını ya da payoff'u çiz, sonra cevabı aç.", scratch: "Karalama alanı", clear: "Temizle", scratch_note: "Çevrimdışı karalama — kaydedilmez, notu etkilemez.",
      deep: "Derinlemesine", d_intu: "Sezgi", d_simple: "Basit versiyon", d_sym: "Semboller", d_steps: "Adım adım", d_real: "Gerçek dünya", d_use: "Ne işe yarar", d_hook: "Akılda kalsın",
      hook_cond: "Bir hafıza ipucu, kural değil: kartın belirttiği model ve koşullar altında geçerlidir.", expand_all: "Hepsini aç", collapse_all: "Hepsini kapat",
      note_h: "Kaynak ve kontrol notu", source: "Kaynak", edition: "baskı", expand_fig: "Diyagramı büyüt", show_table: "Değer tablosu", hide_table: "Tabloyu gizle", fig_h: "Diyagram",
      scope_override: "Bu oturum {c} ile sınırlı.", clear_override: "Kayıtlı kapsamıma dön",
      session_hint: "Oturumdan çık", exit: "Çık",
      sel_ch: "Bölüm", jump: "Karta git", position: "Kart {i} / {n}", prev: "Önceki", next: "Sonraki", selftest: "Kendini test et", selftest_on: "Kendini test et — cevaplar gizli; not verilmez, takvim değişmez.",
      reveal_ng: "Göster (notsuz)", hide: "Cevabı gizle", study_ch: "Bu bölümü çalış", study_ch_q: "Sadece {c} çalışılsın mı?", study_ch_p: "Bu bölümle sınırlı bir oturum başlar. Kartlar normal şekilde değerlendirilir ve planlanır; kayıtlı çalışma kapsamın değişmez.", study_ok: "Başla", back_search: "Aramaya dön",
      s_ph: "Soru, cevap, derinlemesine, not, bölüm ara… (TR + EN)", s_this: "Bu kitap", s_all: "Tüm kitaplar", s_any_ch: "Tüm bölümler", s_any_type: "Tüm türler", s_fig: "Diyagramlı", s_note: "Kontrol notlu", s_results: "{n} sonuç", s_more: "İlk {n} tanesi gösteriliyor.", s_in: "eşleşen yer", s_empty: "En az 2 karakter yaz.", s_none: "Sonuç yok. Diğer dilde ya da sembol adıyla dene (sigma, delta…).",
      m_q: "soru", m_a: "cevap", m_d: "derinlemesine", m_n: "not", m_c: "bölüm", m_t: "kart türü", m_s: "kaynak",
      st_scope: "Kapsam", st_book: "Bu kitap", st_all: "Tüm kitaplar", st_new: "Yeni", st_learn: "Öğreniliyor", st_rev_due: "Tekrar — bugün", st_rev_later: "Tekrar — sonra", st_mature: "Oturmuş (≥21 gün)", st_ret: "Hatırlama (30 gün, tekrarlar)", st_ret_n: "{ok} / {n} tekrar hatırlandı", st_ret_few: "henüz yeterli tekrar yok ({n} / 20)",
      st_7: "Planlanan — önümüzdeki 7 gün", st_14: "Gerçekleşen — son 14 gün", st_events: "değerlendirme", st_distinct: "farklı kart", st_table: "Tablo olarak göster", st_chart: "Grafik olarak göster", st_ch: "Bölüm bazında", st_total: "Toplam", st_due: "Bugün zamanı gelen", st_prog: "Görülen",
      st_defs: "Tanımlar", def_new: "hiç çalışılmamış", def_learn: "öğrenme ya da yeniden öğrenme adımlarında (dakikalar)", def_rev: "mezun olmuş; günlerle planlanıyor", def_mature: "tekrar aralığı 21 gün ve üstü", def_day: "çalışma günü yerel saatle 04:00'ten 04:00'e sürer",
      day: "Gün", count: "Sayı",
      set_general: "Genel", set_display: "Görünüm ve erişilebilirlik", set_study: "Çalışma", set_data: "Veri ve yedek", set_ai: "AI", set_keys: "Klavye kısayolları", set_about: "Hakkında",
      font: "Yazı boyutu", motion: "Hareket", motion_sys: "Sistemi izle", motion_red: "Hareketi azalt", rail: "Kenar çubuğunu ikonlara daralt",
      new_per_day: "Günlük yeni kart", max_rev: "Günlük en fazla tekrar", interleave: "Yeni kartları bölümler arasında karıştır", deep_open: "Derinlemesine bölümleri açık başlasın", book_note: "Bu sınırlar şu anki kitap için geçerli ({b}).",
      saved: "Kaydedildi", save_err: "Kaydedilemedi:", grade_err: "Bu değerlendirme kaydedilemedi — hiçbir şey değişmedi. Tekrar dene.",
      exp_all: "Tüm kitapları dışa aktar", exp_book: "Bu kitabı dışa aktar", imp: "Yedeği içe aktar…", reset: "İlerlemeyi sıfırla…",
      exp_done: "Yedek dışa aktarıldı", transfer_h: "İlerlemeyi Windows ile Android arasında taşıma", transfer_p: "Kaynak cihazda: Ayarlar › Veri ve yedek › Tüm kitapları dışa aktar, sonra dosyayı kopyala (bulut, e-posta, USB). Diğer cihazda: Yedeği içe aktar… — bir şey değişmeden önce neyin ekleneceğini görürsün. İçe aktarma birleştirir: her kartta daha yeni değerlendirme kalır, hiçbir şey silinmez, aynı dosyayı tekrar yüklemek bir şey eklemez. API anahtarları yedeğe hiç girmez.",
      imp_h: "İçe aktarma önizlemesi", imp_file: "Dosya", imp_kind_v2: "Delta Deck yedeği (v2)", imp_kind_v1: "Delta Deck 1.0.0 dışa aktarması (tek kitap)",
      i_book: "Kitap", i_add: "Eklenecek", i_upd: "Güncellenecek", i_same: "Aynı", i_keep: "Korunacak (yerel daha yeni)", i_unav: "Bulunmayan kart", i_bad: "Geçersiz kayıt", i_ev: "Eklenecek olay", i_dup: "Tekrarlanan olay",
      imp_go: "İçe aktar", imp_done: "İçe aktarma tamam", nav_you: "Sen", chat: "AI sohbet", ai_panel: "AI sohbet paneli", tm_sess_done: "Tur tamamlandı", tm_recalled: "hatırlandı", tm_cards: "Kart", tm_new: "Yeni", tm_time: "Süre", tm_per: "Kart başına", tm_round: "Tur ilerlemesi", books_switch: "Kitap değiştir", tm_session: "Oturum", tm_yourstats: "İstatistiklerin", tm_how: "Bugünkü kuyruk nasıl çalışıyor", tm_studied: "Çalışılan kart", tm_mature: "Oturmuş (21+ gün)", tm_lib_sub: "{b} kitap · {c} kart · {f} formül", tm_lib_ph: "Kitap ya da yazar ara", tm_filter: "Süz", tm_all: "Tümü", tm_marked: "Yer imli", cat_opt: "Opsiyon & volatilite", cat_exo: "Hisse türevleri & yapılandırılmış", cat_fe: "Finans mühendisliği", cat_math: "Matematik", tm_open: "{b} kitabını aç", tm_mark: "Yer imi", tm_tools: "Formüller ve araçlar", tm_t_fx: "Dirty Formulas", tm_t_fx_p: "Hesaplayıcı ve grafikli 171 formül", tm_t_quiz: "Formül quizi", tm_t_quiz_p: "Turlar, yazarak cevap, zayıf formüller", tm_t_lab: "Atölye", tm_t_lab_p: "Strateji laboratuvarı ve delta hedge simülatörü", tm_t_sym: "Semboller", tm_t_sym_p: "Her sembol ve kitaplardaki anlamları", tm_t_read: "Oku", tm_t_read_p: "Seçili kitabı kart kart gez", tm_t_search: "Ara", tm_t_search_p: "Seçili kitapta herhangi bir kartı bul", tm_skip: "herhangi bir tuş atlar", countdown_lbl: "Kısa oturum ve quiz turlarından önce 3-2-1 geri sayım", cloze_tag: "Liste maddesi {k} / {n}", cloze_tip: "Tek karttaki uzun bir liste, her seferinde bir maddesi soruluyor", split_lbl: "Uzun numaralı listeleri madde madde sor (daha önce çalıştığın kartlar olduğu gibi kalır)", pal_h: "Git ya da yap", pal_ph: "Ekran, formül, kitap, ayar… ya da kartlarda aranacak metin", pal_hint: "↑ ↓ seç · Enter aç · Esc kapat · / kart aramasını açar", pal_go: "Git", pal_act: "İşlemler", pal_set: "Ayarlar", pal_book: "Kitaplar", pal_cards: "Kartlar", pal_search: "Kartlarda “{q}” ara", diag_dark: "Koyu temada diyagramları koyu zeminde göster (renkler korunur)", est_min: "≈ {m} dk", est_default: "daha fazla tekrar birikene kadar tipik hız", est_total: "tüm kitaplar ≈ {m} dk", quick_h: "Kısa oturum", quick_n: "{m} dk", quick_done: "Kısa oturum bitti — {n} kart", quick_done_p: "Planın kaydedildi. Burada bırakabilir ya da bugünkü kuyruğun kalanıyla devam edebilirsin.", quick_more: "Devam et", quick_prog: "{d} / {n}", all_books: "Tüm kitaplar", undo_imp_h: "Son içe aktarmayı geri al", undo_imp_p: "{at} tarihinde {f} içe aktarılmadan önce uygulama, o aktarmanın değiştirdiği her şeyin önceki halini sakladı.", undo_imp: "O içe aktarmadan önceki hale dön", undo_imp_q: "İlerleme, favoriler, notlar ve AI sohbetleri {at} tarihindeki içe aktarmadan önceki haline döner. O zamandan beri etkilenen kitaplarda çalıştıkların kaybolur. Devam edilsin mi?", undo_imp_done: "Geri yüklendi — yeniden açılıyor", imp_fail: "İçe aktarma başarısız — hiçbir şey değişmedi:", imp_unknown: "bu uygulamada yok", imp_unav_note: "Bulunmayan kartlar kenarda saklanır; o içerik sonradan eklenirse otomatik geri yüklenir.",
      reset_h: "İlerlemeyi sıfırla", reset_this: "Sadece bu kitap ({b})", reset_all: "Tüm kitaplar", reset_what: "Silinecek: {c} karttaki ilerleme ve {e} değerlendirme kaydı. Ayarlar korunur.", reset_export: "Önce yedek al", reset_type: "Onaylamak için {w} yaz", reset_word: "SIFIRLA", reset_go: "Sıfırla", reset_done: "İlerleme sıfırlandı",
      keys_h: "Klavye kısayolları", k_reveal: "Cevabı göster (Çalış)", k_grade: "Açılmış kartı değerlendir", k_undo: "Son değerlendirmeyi geri al", k_browse: "Önceki / sonraki kart (Oku)", k_search: "Kart araması", k_pal: "Komut paleti: ekranlar, formüller, kitaplar, ayarlar, kısa oturumlar", k_palnav: "Palette gezin ve aç", k_esc: "Paneli ya da pencereyi kapat", k_selftest: "Kendini testte göster/gizle",
      about_v: "Sürüm", about_store: "Depolama", about_mig: "Taşınan veri", about_none: "Temiz kurulum", about_content: "Paketteki içerik", about_content_v: "{b} kitap · {s} set · {c} kart · {d} diyagram", about_lic: "Yazılım lisansları", about_priv: "Kitap metinleri pakette yok; kartlar özetler ve sayfa verir. Özel dağıtım.",
      tour: "Kısa tur", tour_skip: "Geç", tour_next: "İleri", tour_done: "Tamam", tour_hi: "1.1'de yeni: daha sade bir çalışma akışı. 4 adımlık tura bakmak ister misin?",
      tour1: "Bugün ekranı sırada tam olarak kaç kart olduğunu ve nedenini gösterir. Tek tıkla başla ya da devam et.", tour2: "Çalış'ta önce hatırla, sonra aç. Dört değerlendirme düğmesi altta sabit durur ve sonraki aralığı gösterir.", tour3: "Oku'da takvimi değiştirmeden gezinip kendini test edebilirsin.", tour4: "Her yerden Ctrl+K ya da / ile iki dilde ara.",
      ai_open: "AI", offline: "Çevrimdışı",
    },
  };
  const L = () => G.lang;
  const t = (k, vars) => { let s = (T[L()] && T[L()][k] !== undefined) ? T[L()][k] : (T.en[k] !== undefined ? T.en[k] : k); if (vars) Object.keys(vars).forEach((v) => (s = s.split("{" + v + "}").join(vars[v]))); return s; };
  const loc = (o) => { if (!o) return ""; if (typeof o === "string") return o; const v = o[L()]; return v === null || v === undefined || v === "" ? o.tr || o.en || "" : v; };
  const plain = (h) => String(h || "").replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim();
  const nf = (n) => Number(n).toLocaleString(L() === "tr" ? "tr-TR" : "en-US");
  const chOf = (deck, no) => deck.chapters.find((c) => c.no === no);
  const chLabel = (no, deck) => { const ch = chOf(deck || DECK, no); if (ch && ch.label) return loc(ch.label); return no === 99 ? t("whole_book") : t("chapter") + " " + no; };
  const chTitle = (no, deck) => { const ch = chOf(deck || DECK, no); return ch ? loc(ch.title) : ""; };
  const typeLabel = (k, book) => { const ty = (book || BOOK).data.types[k]; return ty ? ty[L()] || ty.en : k; };
  const typeColor = (k, book) => { const ty = (book || BOOK).data.types[k]; return ty && ty.color ? ty.color : "var(--outline)"; };
  const typeTag = (k, book) => `<span class="tag" style="--c:${typeColor(k, book)}">${esc(typeLabel(k, book))}</span>`;
  const fmtTime = (ts) => new Date(ts).toLocaleString(L() === "tr" ? "tr-TR" : "en-GB", { weekday: "short", day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });

  // ---------- icons ----------
  const ICONS = {
    today: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/></svg>',
    study: '<svg viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="12" rx="2"/><path d="M8 21h8M12 17v4"/></svg>',
    read: '<svg viewBox="0 0 24 24"><path d="M4 5h6a3 3 0 0 1 3 3v12a2 2 0 0 0-2-2H4zM20 5h-6a3 3 0 0 0-3 3"/><path d="M20 5v13h-7"/></svg>',
    search: '<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/></svg>',
    stats: '<svg viewBox="0 0 24 24"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>',
    method: '<svg viewBox="0 0 24 24"><path d="M12 3l2.5 5.5L20 11l-5.5 2.5L12 19l-2.5-5.5L4 11l5.5-2.5z"/></svg>',
    settings: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19 12a7 7 0 0 0-.1-1.2l2-1.6-2-3.4-2.4 1a7 7 0 0 0-2-1.2L14 3h-4l-.5 2.6a7 7 0 0 0-2 1.2l-2.4-1-2 3.4 2 1.6A7 7 0 0 0 5 12c0 .4 0 .8.1 1.2l-2 1.6 2 3.4 2.4-1a7 7 0 0 0 2 1.2L10 21h4l.5-2.6a7 7 0 0 0 2-1.2l2.4 1 2-3.4-2-1.6c.1-.4.1-.8.1-1.2z"/></svg>',
    formulas: '<svg viewBox="0 0 24 24"><path d="M5 9c2-2 4-2 6 0s4 2 6 0M5 15c2-2 4-2 6 0s4 2 6 0"/><path d="M19 5v.01M19 19v.01"/></svg>',
    more: '<svg viewBox="0 0 24 24"><circle cx="5" cy="12" r="1.4"/><circle cx="12" cy="12" r="1.4"/><circle cx="19" cy="12" r="1.4"/></svg>',
    rail: '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16"/></svg>',
    book: '<svg viewBox="0 0 24 24"><path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z"/><path d="M5 17a3 3 0 0 1 3-3h11"/></svg>',
    library: '<svg viewBox="0 0 24 24"><path d="M4 4v15M8 4v15M12.5 5.2l4.3 14M3 20h18"/></svg>',
    concepts: '<svg viewBox="0 0 24 24"><circle cx="6" cy="7" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="12" cy="17" r="2.5"/><path d="M8.3 8.2l2.6 6.6M15.8 7.6l-2.7 7.1M8.5 7l7-.8"/></svg>',
    grab: '<svg viewBox="0 0 24 24"><path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3"/><path d="M9 10h6M9 14h4"/></svg>',
    notebook: '<svg viewBox="0 0 24 24"><path d="M6 3h11a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6z"/><path d="M9 3v18M12 8h4M12 12h4"/></svg>',
    chat: '<svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/></svg>',
    theme: '<svg viewBox="0 0 24 24"><path d="M12 3a9 9 0 1 0 9 9 7 7 0 0 1-9-9z"/></svg>',
    ai: '<svg viewBox="0 0 24 24"><path d="M12 3l1.8 4.2L18 9l-4.2 1.8L12 15l-1.8-4.2L6 9l4.2-1.8zM18 15l.9 2.1L21 18l-2.1.9L18 21l-.9-2.1L15 18l2.1-.9z"/></svg>',
    close: '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    expand: '<svg viewBox="0 0 24 24"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>',
  };
  const ico = (k) => `<span class="ico nav-ico" aria-hidden="true">${ICONS[k] || ""}</span>`;
  const ROUTES = ["today", "study", "library", "read", "search", "formulas", "concepts", "notebook", "stats", "chat", "method", "settings"];

  // ---------- toast ----------
  let toastTimer;
  function toast(msg, err) {
    const el = $("#toast"); el.textContent = msg; el.className = "toast" + (err ? " err" : ""); el.hidden = false;
    clearTimeout(toastTimer); toastTimer = setTimeout(() => (el.hidden = true), err ? 6000 : 2400);
  }

  // ---------- math ----------
  window.__ddMath = (n) => math(n); // test hook
  function math(node) {
    if (!node || !window.renderMathInElement) return;
    window.renderMathInElement(node, {
      delimiters: [{ left: "\\[", right: "\\]", display: true }, { left: "\\(", right: "\\)", display: false }],
      throwOnError: false, strict: "ignore",
      errorCallback: (msg) => { if (window.__ddMathErrors) window.__ddMathErrors.push(msg); },
    });
  }

  // ---------- theme / display ----------
  const mqDark = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;
  function applyDisplay() {
    const th = G.theme === "system" ? (mqDark && !mqDark.matches ? "light" : "dark") : G.theme;
    document.documentElement.dataset.theme = th;
    document.documentElement.lang = L();
    document.documentElement.style.setProperty("--fs", (16 * (G.fontScale || 100) / 100) + "px");
    const zf = (G.zoom || 100) / 100; // 1.8.3: whole-app zoom (layout heights divide by --zoom so the page still fits the window)
    document.documentElement.style.zoom = zf === 1 ? "" : String(zf); document.documentElement.style.setProperty("--zoom", String(zf));
    document.documentElement.classList.toggle("reduce-motion", G.motion === "reduce");
    document.documentElement.dataset.diag = G.diagDark === false ? "light" : "auto";
    $("#app").classList.toggle("rail", !!G.rail);
  }
  if (mqDark && mqDark.addEventListener) mqDark.addEventListener("change", () => { if (G.theme === "system") applyDisplay(); });
  const ZOOMS = [50, 67, 75, 80, 90, 100, 110, 125, 150, 175, 200];
  let zoomToastT = null;
  function setZoom(z, quiet) {
    z = Math.max(50, Math.min(200, Math.round(z))); if (z === (G.zoom || 100)) return;
    G.zoom = z; applyDisplay(); saveG();
    const zl = $("#zoomVal"); if (zl) zl.textContent = z + "%";
    if (!quiet) { clearTimeout(zoomToastT); zoomToastT = setTimeout(() => toast(t("zoom") + ": " + z + "%"), 60); }
    if (AI && AI.hideToolbar) AI.hideToolbar();
  }
  const zoomStep = (d) => { const z = G.zoom || 100; const next = d > 0 ? ZOOMS.find((x) => x > z) : [...ZOOMS].reverse().find((x) => x < z); setZoom(next || z); };
  // Ctrl + mouse wheel / trackpad pinch on desktop
  window.addEventListener("wheel", (e) => { if (!e.ctrlKey) return; e.preventDefault(); zoomStep(e.deltaY < 0 ? 1 : -1); }, { passive: false });
  // two-finger pinch on phones and tablets
  { let d0 = 0, z0 = 100, raf = 0, zn = 100;
    const dist = (t) => Math.hypot(t[0].clientX - t[1].clientX, t[0].clientY - t[1].clientY);
    document.addEventListener("touchstart", (e) => { if (e.touches.length === 2 && !e.target.closest(".dd-grab, .zoom-img, canvas")) { d0 = dist(e.touches); z0 = zn = G.zoom || 100; } }, { passive: true });
    document.addEventListener("touchmove", (e) => { if (!d0 || e.touches.length !== 2) return; e.preventDefault(); zn = Math.max(50, Math.min(200, Math.round(z0 * dist(e.touches) / d0 / 5) * 5)); if (!raf) raf = requestAnimationFrame(() => { raf = 0; setZoom(zn, true); }); }, { passive: false });
    document.addEventListener("touchend", (e) => { if (d0 && e.touches.length < 2) { d0 = 0; toast(t("zoom") + ": " + (G.zoom || 100) + "%"); } }, { passive: true });
  }

  // ---------- layer (dialogs / drawers) ----------
  const layers = [];
  function openLayer(opts) {
    // opts: {title, body(html|node), foot(html), cls:'drawer'|'bottom'|'', size:'narrow'|'full', onClose, init(root)}
    const prevFocus = document.activeElement;
    const ov = document.createElement("div");
    ov.className = "overlay " + (opts.cls || "");
    const id = "dlg" + Date.now();
    ov.innerHTML = `<div class="dialog ${opts.size || ""}" role="dialog" aria-modal="true" aria-labelledby="${id}">
      <div class="dlg-head"><h2 id="${id}">${esc(opts.title || "")}</h2><button class="icon-btn" data-close aria-label="${esc(t("close"))}">${ico("close")}</button></div>
      <div class="dlg-body"></div>${opts.foot ? `<div class="dlg-foot">${opts.foot}</div>` : ""}</div>`;
    const body = $(".dlg-body", ov);
    if (typeof opts.body === "string") body.innerHTML = opts.body; else if (opts.body) body.appendChild(opts.body);
    const layer = { ov, close: () => {
      const i = layers.indexOf(layer); if (i >= 0) layers.splice(i, 1);
      ov.remove(); if (opts.onClose) opts.onClose();
      if (prevFocus && prevFocus.focus && document.contains(prevFocus)) prevFocus.focus();
    } };
    ov.addEventListener("click", (e) => { if (e.target === ov || e.target.closest("[data-close]")) layer.close(); });
    ov.addEventListener("keydown", (e) => {
      if (e.key !== "Tab") return;
      const f = $$('button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])', ov).filter((x) => !x.disabled && x.offsetParent !== null);
      if (!f.length) return;
      if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    });
    $("#layer").appendChild(ov);
    layers.push(layer);
    if (opts.init) opts.init(ov, layer);
    math(ov);
    const first = $("[autofocus]", ov) || $(".dlg-body button, .dlg-body input, .dlg-body select", ov) || $("[data-close]", ov);
    if (first) first.focus();
    return layer;
  }
  const closeTop = () => { const l = layers[layers.length - 1]; if (l) { l.close(); return true; } return false; };
  function confirmDialog(title, text, okLabel, danger) {
    return new Promise((resolve) => {
      let ok = false;
      openLayer({ title, size: "narrow", body: `<p>${esc(text)}</p>`, foot: `<button class="btn" data-close>${esc(t("cancel"))}</button><button class="btn ${danger ? "danger" : "primary"}" data-ok autofocus>${esc(okLabel)}</button>`,
        init: (ov, layer) => { $("[data-ok]", ov).onclick = () => { ok = true; layer.close(); }; }, onClose: () => resolve(ok) });
    });
  }

  // ---------- navigation ----------
  let route = ROUTES.includes(UI.route) ? UI.route : "today";
  if (route === "study") route = "today"; // a reopened app lands on Today; "Resume Study" continues the saved card
  let fromSearch = false; let fromFormulas = false; let fromXref = null; let fromConcept = null;
  const history = [];
  function go(r, opts) {
    if (!ROUTES.includes(r)) r = "today";
    if (r !== route) history.push(route);
    if (history.length > 30) history.shift();
    route = r; UI.route = r; saveUI();
    fromSearch = !!(opts && opts.fromSearch); fromFormulas = !!(opts && opts.fromFormulas); fromXref = (opts && opts.fromXref) || null; fromConcept = (opts && opts.fromConcept) || null;
    render({ focusMain: !(opts && opts.keepFocus) });
  }

  // ---------- shell rendering ----------
  function renderShell() {
    // 1.5.0 TraderMath layout: Dashboard, Practice, Library (books, reading, formulas, search), Progress
    const NAV = [["today"], ["study"], ["grp", "library"], ["library", "books_h"], ["read"]].concat(FXM ? [["formulas"]] : []).concat(CONC_N ? [["concepts"]] : []).concat([["search"], ["grp", "nav_you"], ["stats"], ["notebook"]]).concat(AI ? [["chat"]] : []).concat([["sep"], ["method"], ["settings"]]);
    $("#nav").innerHTML = NAV.map(([r, lab]) => r === "sep" ? '<div class="nav-sep" role="separator"></div>' : r === "grp" ? `<div class="nav-group" role="presentation">${esc(t(lab))}</div>`
      : `<button class="nav-btn${lab ? " nav-sub" : ""}" data-go="${r}" ${route === r ? 'aria-current="page"' : ""} aria-label="${esc(t(lab || r))}" title="${esc(t(lab || r))}">${ico(r)}<span class="nav-l">${esc(t(lab || r))}</span></button>`).join("");
    const rb = $("#railBtn"); rb.innerHTML = `<span class="ico" aria-hidden="true">${ICONS.rail}</span>`; rb.setAttribute("aria-label", G.rail ? t("expand") : t("collapse")); rb.title = rb.getAttribute("aria-label"); rb.setAttribute("aria-pressed", G.rail ? "true" : "false");
    $("#skip").textContent = t("skip");
    $("#sideFoot").innerHTML = `<div class="muted small lbl" style="padding:0 8px">v${esc(P.appVersion())}${navigator.onLine === false ? " · " + esc(t("offline")) : ""}</div>`;
    const BN = ["today", "study", "library", "stats", "more"];
    const moreActive = ["read", "search", "formulas", "concepts", "notebook", "chat", "method", "settings"].includes(route);
    $("#bottomnav").innerHTML = BN.map((r) => `<button data-go="${r}" ${route === r || (r === "more" && moreActive) ? 'aria-current="page"' : ""} aria-label="${esc(t(r))}">${ico(r)}<span>${esc(t(r))}</span></button>`).join("");
    const sum = C.summary(DECK, S, now());
    const crumbs = [`<b>${esc(t(route))}</b>`];
    if ((route === "study" && curCard()) || route === "read") { const c = route === "study" ? curCard() : readCard(); if (c) crumbs.push(`<span>${esc(chLabel(c.ch))} · ${esc(chTitle(c.ch))}</span>`); }
    const showAI = AI && (route === "study" || route === "read");
    $("#topbar").innerHTML = `
      <button class="book-btn" id="bookBtn" aria-haspopup="dialog" aria-label="${esc(t("library"))}: ${esc(BOOK.meta.title)}">
        <span class="ico" aria-hidden="true" style="width:18px;height:18px;display:inline-flex">${ICONS.book}</span>
        <span style="min-width:0;display:flex;flex-direction:column;line-height:1.2"><span class="bt">${esc(BOOK.meta.title)}</span><span class="ba">${esc(BOOK.meta.author)}</span></span>
        <span class="tag st-rev count" title="${esc(t("due"))}">${nf(sum.learnDue + sum.queuedRev)}</span>
      </button>
      <nav class="crumbs" aria-label="breadcrumb">${crumbs.join('<span aria-hidden="true">›</span>')}</nav>
      <span class="top-sp"></span>
      ${route === "study" && curCard() ? `<button class="btn small session-exit" data-go="today" title="${esc(t("session_hint"))}">${esc(t("exit"))}</button>` : ""}
      <div class="zoom-ctl" role="group" aria-label="${esc(t("zoom"))}"><button class="icon-btn" id="zoomOut" aria-label="${esc(t("zoom_out"))} (Ctrl −)" title="${esc(t("zoom_out"))} (Ctrl −)">−</button><button class="zoom-val" id="zoomVal" title="${esc(t("zoom_reset"))} (Ctrl 0)">${G.zoom || 100}%</button><button class="icon-btn" id="zoomIn" aria-label="${esc(t("zoom_in"))} (Ctrl +)" title="${esc(t("zoom_in"))} (Ctrl +)">+</button></div>
      <button class="icon-btn" id="palBtn" aria-label="${esc(t("pal_h"))} (Ctrl+K)" title="${esc(t("pal_h"))} (Ctrl+K)"><span class="ico">${ICONS.search}</span><span class="top-wide"><kbd>Ctrl K</kbd></span></button>
      ${AI ? `<button class="icon-btn" id="grabBtn" aria-label="${esc(t("grab_btn"))}" title="${esc(t("grab_btn"))}"><span class="ico">${ICONS.grab}</span></button>` : ""}
      ${AI ? `<button class="icon-btn" id="aiJump" aria-label="${esc(t("ai_panel"))} (Ctrl+J)" title="${esc(t("ai_panel"))} (Ctrl+J)" aria-pressed="${!!(AI.panelOpen && AI.panelOpen())}"><span class="ico">${ICONS.ai}</span><span class="top-wide">AI</span></button>` : ""}
      <div class="seg" role="group" aria-label="${esc(t("lang"))}"><button data-lang="tr" aria-pressed="${L() === "tr"}">TR</button><button data-lang="en" aria-pressed="${L() === "en"}">EN</button></div>`;
    document.body.classList.toggle("in-session", route === "study" && !!curCard());
  }

  let firstRender = true;
  function render(opts) {
    const o = opts || {};
    applyDisplay();
    const main = $("#main");
    const keepScroll = o.keepScroll ? main.scrollTop : 0;
    const active = document.activeElement && document.activeElement.id;
    renderShell();
    main.innerHTML = "";
    main.setAttribute("aria-label", t(route));
    ({ today: viewToday, study: viewStudy, library: viewLibrary, concepts: viewConcepts, notebook: viewNotebook, chat: (m) => (AI ? AI.chatPage(m) : viewToday(m)), read: viewRead, search: viewSearch, formulas: viewFormulas, stats: viewStats, method: viewMethod, settings: viewSettings })[route](main);
    if (route === "study") renderShell(); // the study view may have picked the card just now: top bar needs its Exit button
    if (AI && AI.syncPanel) AI.syncPanel();
    document.body.classList.toggle("in-session", route === "study" && !!curCard() && !document.getElementById("goalDone"));
    if (o.keepScroll) main.scrollTop = keepScroll; else if (!o.noScroll) main.scrollTop = 0;
    if (o.keepFocus && active && document.getElementById(active)) document.getElementById(active).focus();
    else if (o.focusMain && !firstRender) main.focus({ preventScroll: true });
    firstRender = false;
  }

  // ---------- command palette (Ctrl+K) ----------
  // One box for every destination and action: screens, short sessions, books, formulas, display settings,
  // and a card search hand-off. Matching ignores case and Turkish/English diacritics.
  const pfold = (x) => String(x || "").toLocaleLowerCase("tr").replace(/ı/g, "i").normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  function paletteItems() {
    const items = [];
    const add = (group, label, run, kw) => items.push({ group, label, run, key: pfold(label + " " + (kw || "")) });
    ["today", "study", "library", "read", "search", "formulas", "concepts", "notebook", "stats", "chat", "method", "settings"].filter((r) => (r !== "formulas" || FXM) && (r !== "chat" || AI) && (r !== "concepts" || CONC_N)).forEach((r) => add(t("pal_go"), t(r), () => go(r), r));
    [5, 10, 15].forEach((m) => add(t("pal_act"), t("quick_h") + " · " + t("quick_n", { m }), () => { const sm = C.summary(DECK, effScopeState(), now()); const ss = ensureSession(); ss.goal = { n: quickCards(m, sm, paceOf(S)), done: 0, min: m }; saveSoon(); go("study"); }, "quick short session kısa oturum"));
    add(t("pal_go"), t("library") + " · " + t("books_h"), () => go("library"), "books kitaplar library kütüphane");
    add(t("pal_act"), t("books_switch"), openLibrary, "books kitaplar switch değiştir");
    add(t("pal_act"), t("zoom_in") + " (Ctrl +)", () => zoomStep(1), "zoom yakınlaştır büyüt");
    add(t("pal_act"), t("zoom_out") + " (Ctrl −)", () => zoomStep(-1), "zoom uzaklaştır küçült");
    add(t("pal_act"), t("zoom_reset") + " (Ctrl 0)", () => setZoom(100), "zoom 100");
    if (AI) add(t("pal_act"), t("ai_panel") + " (Ctrl+J)", () => AI.togglePanel(), "ai chat sohbet panel claude");
    ["tradermath", "system", "dark", "light", "contrast"].forEach((k) => add(t("pal_set"), t("theme") + ": " + t("th_" + k), () => { G.theme = k; saveG(); render({ keepScroll: true }); }, "theme tema"));
    [["tr", "Türkçe"], ["en", "English"]].forEach(([k, n]) => add(t("pal_set"), t("lang") + ": " + n, () => setLang(k), "language dil"));
    BOOKS.forEach((b) => add(t("pal_book"), b.meta.title, () => switchBook(b.code), b.meta.author + " " + b.code));
    if (FXM) (window.DD_FX.items || []).forEach((it) => add(t("formulas"), (it.n[L()] || it.n.en) + (it.k === "dirty" ? " ≈" : ""), () => FXM.open(it.id), (it.n.en || "") + " " + (it.n.tr || "") + " " + it.id + " " + it.f));
    Object.keys(CONC_CARDS).forEach((k) => add(t("concepts"), conceptName(k), () => { UI.concept = k; saveUI(); go("concepts"); }, (CONC[k] || []).slice(0, 2).join(" ")));
    return items;
  }
  function openPalette() {
    const all = paletteItems(); let sel = 0; let shown = [];
    openLayer({ title: t("pal_h"), size: "narrow", cls: "palette",
      body: `<input type="search" id="palQ" class="pal-q" placeholder="${esc(t("pal_ph"))}" aria-label="${esc(t("pal_h"))}" autocomplete="off" role="combobox" aria-expanded="true" aria-controls="palList">
        <div id="palList" class="pal-list" role="listbox" aria-label="${esc(t("pal_h"))}"></div><p class="muted small pal-hint">${esc(t("pal_hint"))}</p>`,
      init: (ov, layer) => {
        const q = $("#palQ", ov), list = $("#palList", ov);
        const paint = () => {
          const f = pfold(q.value.trim()); const words = f.split(/\s+/).filter(Boolean);
          shown = (words.length ? all.filter((x) => words.every((w) => x.key.includes(w))).sort((a, b) => (pfold(b.label).startsWith(words[0]) ? 1 : 0) - (pfold(a.label).startsWith(words[0]) ? 1 : 0)) : all.filter((x) => x.group !== t("formulas"))).slice(0, 40);
          if (q.value.trim().length >= 2) shown.push({ group: t("pal_cards"), label: t("pal_search", { q: q.value.trim() }), run: () => { UI.search.q = q.value.trim(); saveUI(); go("search"); } });
          sel = Math.min(sel, Math.max(0, shown.length - 1));
          let g = ""; list.innerHTML = shown.map((x, i) => { const h = x.group !== g ? `<div class="pal-g" role="presentation">${esc((g = x.group))}</div>` : ""; return h + `<button class="pal-i" role="option" id="pal-${i}" data-i="${i}" aria-selected="${i === sel}">${esc(x.label)}</button>`; }).join("") || `<p class="muted">${esc(t("s_none"))}</p>`;
          q.setAttribute("aria-activedescendant", shown.length ? "pal-" + sel : "");
          const el = $("#pal-" + sel, list); if (el) el.scrollIntoView({ block: "nearest" });
        };
        const runAt = (i) => { const x = shown[i]; if (!x) return; layer.close(); setTimeout(() => x.run(), 0); };
        q.addEventListener("input", () => { sel = 0; paint(); });
        q.addEventListener("keydown", (e) => {
          if (e.key === "ArrowDown") { e.preventDefault(); sel = Math.min(shown.length - 1, sel + 1); paint(); }
          else if (e.key === "ArrowUp") { e.preventDefault(); sel = Math.max(0, sel - 1); paint(); }
          else if (e.key === "Enter") { e.preventDefault(); runAt(sel); }
        });
        list.addEventListener("click", (e) => { const b = e.target.closest("[data-i]"); if (b) runAt(Number(b.dataset.i)); });
        paint(); setTimeout(() => q.focus(), 0);
      } });
  }

  // ---------- library ----------
  function openLibrary() {
    const rows = BOOKS.map((b) => {
      const st = bookState(b.code); const sm = C.summary(DECKS[b.code], st, now());
      return `<button class="lib-item" data-book="${b.code}" ${b === BOOK ? 'aria-current="true"' : ""}>
        <span class="lt">${esc(b.meta.title)}</span>
        <span class="la">${esc(b.meta.author)} · ${esc(loc(b.meta.edition))} · ${nf(DECKS[b.code].chapters.length)} ${esc(t("book_sets"))} · ${nf(DECKS[b.code].all.length)} ${esc(t("cards"))}</span>
        <span class="ld"><span class="tag st-rev">${nf(sm.learnDue + sm.queuedRev)} ${esc(t("due"))}</span><span class="tag st-new">${nf(sm.queuedNew)} ${esc(t("remain_new").toLowerCase())}</span></span></button>`;
    }).join("");
    openLayer({ title: t("books_h"), cls: window.innerWidth <= 760 ? "bottom" : "", body: `<div class="lib">${rows}</div>`,
      init: (ov, layer) => $$("[data-book]", ov).forEach((b) => (b.onclick = async () => { const code = b.dataset.book; layer.close(); await switchBook(code); })) });
  }
  async function switchBook(code) {
    if (code === BOOK.code) return;
    if (route === "study" && curCard()) {
      const ok = await confirmDialog(t("switch_q"), t("switch_p", { b: BOOK.meta.title }), t("switch_ok"));
      if (!ok) return;
    }
    await persist(BOOK.code).catch(() => {});
    BOOK = BOOKS.find((b) => b.code === code); DECK = DECKS[code]; S = bookState(code);
    G.book = code; saveG(); undoStack = [];
    render();
  }

  // ---------- TODAY ----------
  const effScopeState = () => (S.session && S.session.only ? Object.assign({}, S, { settings: Object.assign({}, S.settings, { only: S.session.only }) })
    : S.session && S.session.scopeOverride ? Object.assign({}, S, { settings: Object.assign({}, S.settings, { scope: S.session.scopeOverride }) }) : S);
  function viewToday(main) {
    const col = document.createElement("div"); col.className = "col"; main.appendChild(col);
    const n = now(); const ES = effScopeState(); const sm = C.summary(DECK, ES, n);
    const resumable = S.session && S.session.cur && DECK.byId[S.session.cur];
    const queued = sm.queued;
    col.className = "col wide tm-page";
    const top = document.createElement("header"); top.className = "tm-head";
    top.innerHTML = `<div class="tm-crumb lbl"><button class="linkish" data-go="library">${esc(t("library"))}</button> / ${esc(t("books_h"))}</div>
      <div class="tm-head-row">${coverSVG(BOOK.code, "tm-head-cover")}<div><h1>${esc(BOOK.meta.title)}</h1><div class="muted">${esc(BOOK.meta.author)} · ${esc(loc(BOOK.meta.edition))}</div></div></div>`;
    col.appendChild(top);
    const grid = document.createElement("div"); grid.className = "tm-game"; col.appendChild(grid);
    const setP = document.createElement("section"); setP.className = "panel tm-set"; setP.setAttribute("aria-label", t("tm_session"));
    setP.innerHTML = `<h2 class="panel-h">${esc(t("tm_session"))}</h2>`;
    const statP = document.createElement("section"); statP.className = "panel tm-stats";
    statP.innerHTML = `<h2 class="panel-h">${esc(t("tm_yourstats"))}</h2><div class="tm-streak"><span class="lbl">${esc(t("streak"))}</span><b class="tm-num">${nf(C.streak(S, n))}</b></div>`;
    const head = document.createElement("section"); head.className = "panel tm-how";
    const countsHTML = `
      <div class="counts" role="list">
        ${countBox("learning_now", sm.learnDue, "st-learn", sm.learnNow < sm.learnDue ? `${nf(sm.learnNow)} ${L() === "tr" ? "şimdi" : "now"}` : "")}
        ${countBox("reviews_due", sm.queuedRev, "st-rev", sm.revOverLimit ? `+${nf(sm.revOverLimit)} ${L() === "tr" ? "sınır üstü" : "over limit"}` : "")}
        ${countBox("new_avail", sm.queuedNew, "st-new", `${nf(sm.newEligible)} ${L() === "tr" ? "uygun" : "eligible"}`)}
        ${countBox("studied_today", sm.studiedToday, "", "")}
      </div>`;
    statP.insertAdjacentHTML("beforeend", countsHTML + bookProgressHTML(BOOK.code));
    head.innerHTML = `<h2 class="panel-h">${esc(t("tm_how"))}</h2><details class="tm-how-d"><summary>${esc(t("q_more"))}</summary></details>`;
    const startRow = document.createElement("div"); startRow.className = "row";
    if (queued > 0 || resumable) {
      const b = document.createElement("button"); b.className = "btn primary big"; b.id = "startBtn";
      b.innerHTML = `${esc(resumable ? t("resume") : t("start"))} <span class="tag plain" style="border-color:currentColor;color:inherit">${esc(t("cards_n", { n: nf(queued) }))}</span>`;
      b.onclick = () => go("study");
      startRow.appendChild(b); startRow.classList.add("tm-start");
    }
    if (queued > 0) {
      const pace = paceOf(S); const mins = Math.max(1, Math.round(estimateSec(sm, pace) / 60));
      const est = document.createElement("span"); est.className = "today-est muted"; est.id = "todayEst";
      est.textContent = t("est_min", { m: nf(mins) }) + (pace.measured ? "" : " · " + t("est_default"));
      startRow.appendChild(est);
      const quick = document.createElement("div"); quick.className = "row quick-row"; quick.setAttribute("role", "group"); quick.setAttribute("aria-label", t("quick_h"));
      quick.innerHTML = `<span class="lbl">${esc(t("quick_h"))}</span>` + [5, 10, 15].filter((m) => m < mins).map((m) => `<button class="btn small" data-quick="${m}">${esc(t("quick_n", { m }))}</button>`).join("");
      if (quick.querySelector("[data-quick]")) {
        $$("[data-quick]", quick).forEach((b) => (b.onclick = () => { const ss = ensureSession(); ss.goal = { n: quickCards(Number(b.dataset.quick), sm, pace), done: 0, min: Number(b.dataset.quick), t0: Date.now(), from: (S.log || []).length }; saveSoon(); countdown(() => go("study")); }));
        setP.appendChild(startRow); setP.appendChild(quick);
      } else setP.appendChild(startRow);
    } else setP.appendChild(startRow);
    const detail = document.createElement("ul"); detail.className = "queue-detail";
    const lines = [t("q_line", { n: nf(queued), l: nf(sm.learnDue), r: nf(sm.queuedRev), w: nf(sm.queuedNew) }),
      t("q_due", { n: nf(sm.revDue), q: nf(sm.queuedRev), lim: nf(S.settings.maxReviews) })];
    if (sm.revOverLimit) lines.push(t("q_over", { n: nf(sm.revOverLimit) }));
    lines.push(t("q_new", { e: nf(sm.newEligible), q: nf(sm.queuedNew), lim: nf(S.settings.newPerDay), d: nf(sm.studiedNew) }));
    if (sm.learnDue > sm.learnNow) lines.push(t("q_later", { n: nf(sm.learnDue - sm.learnNow) }));
    if (sm.nextDue) lines.push(t("q_next", { t: fmtTime(sm.nextDue) }));
    // 1.8.0: the one-line summary stays visible; the details fold away
    const lead = document.createElement("p"); lead.className = "queue-lead muted small"; lead.textContent = lines.shift(); head.insertBefore(lead, $("details", head));
    detail.innerHTML = lines.map((x) => `<li>${esc(x)}</li>`).join("");
    $("details", head).appendChild(detail);
    if (!queued && !resumable) setP.appendChild(emptyState(C.nextCard(DECK, ES, n, { seed: sessionSeed() })));
    if (S.session && S.session.scopeOverride) setP.appendChild(overrideBanner());
    if (S.session && S.session.only) setP.appendChild(onlyBanner());
    const sc = scopeSummary(); sc.classList.add("tm-scope"); setP.appendChild(sc);
    grid.appendChild(setP); grid.appendChild(statP);
    col.appendChild(head);
    col.appendChild(allBooksPanel());
    maybeTourHint(col);
  }
  // ---------- 1.5.0 Library (TraderMath layout): illustrated book cards, search, bookmarks, filters ----------
  const BOOK_CAT = { pfe: "fe", sot: "opt", ben: "opt", spot: "opt", tal: "opt", bou: "exo", edx: "exo", nefm: "math" };
  function hashN(s) { let h = 2166136261; for (const c of String(s)) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; }
  // Each cover is drawn here from the book's subject (payoff, smile, barrier, tree…), not copied from the real cover.
  function coverSVG(code, cls) {
    const W = 240, H = 150, ink = "var(--text)", acc = "var(--primary)", soft = "var(--outline)";
    let r = hashN(code); const rnd = () => ((r = Math.imul(r ^ (r >>> 15), 2246822507) ^ Math.imul(r ^ (r >>> 13), 3266489909)) >>> 0) / 4294967296;
    const walk = (n, x0, x1, y, amp) => { let p = `M${x0} ${y}`, v = y; for (let i = 1; i <= n; i++) { v += (rnd() - 0.5) * amp; v = Math.max(28, Math.min(H - 22, v)); p += ` L${(x0 + (x1 - x0) * i / n).toFixed(1)} ${v.toFixed(1)}`; } return p; };
    const axis = `<path d="M24 ${H - 22} H${W - 18} M24 ${H - 22} V20" stroke="${soft}" stroke-width="1.2" fill="none"/>`;
    const m = {
      pfe: `${[50, 82, 114, 146, 178, 210].map((x, i) => `<path d="M${x} ${H / 2} v${i % 2 ? 34 : -42}" stroke="${i % 2 ? ink : acc}" stroke-width="3" marker-end="url(#ah-${code})"/>`).join("")}<path d="M30 ${H / 2} H${W - 20}" stroke="${ink}" stroke-width="1.5"/>`,
      sot: `${axis}<path d="M24 ${H - 50} H120 L${W - 24} 26" stroke="${acc}" stroke-width="3.5" fill="none"/><path d="M24 ${H - 46} C90 ${H - 46} 110 ${H - 70} ${W - 24} 34" stroke="${ink}" stroke-width="1.5" stroke-dasharray="4 4" fill="none"/>`,
      ben: `${axis}<path d="M34 34 Q120 ${H - 30} ${W - 28} 44" stroke="${acc}" stroke-width="3.5" fill="none"/><path d="M34 54 Q120 ${H - 18} ${W - 28} 64" stroke="${ink}" stroke-width="1.5" fill="none" opacity=".55"/>`,
      spot: `${axis}<path d="M30 30 L120 ${H - 30} L${W - 26} 30" stroke="${acc}" stroke-width="3.5" fill="none"/><path d="M24 ${H - 50} H${W - 18}" stroke="${ink}" stroke-width="1" stroke-dasharray="3 4"/>`,
      bou: `${axis}<path d="M24 40 H${W - 18}" stroke="${acc}" stroke-width="2" stroke-dasharray="7 5"/><path d="${walk(40, 24, W - 30, 95, 18)}" stroke="${ink}" stroke-width="2" fill="none"/>`,
      edx: `${axis}${[0, 1, 2, 3, 4].map((i) => `<rect x="${40 + i * 38}" y="${H - 22 - 18 - i * 16}" width="26" height="${18 + i * 16}" fill="${i === 4 ? acc : soft}" opacity="${i === 4 ? 1 : 0.7}"/>`).join("")}`,
      tal: `${axis}<path d="${walk(60, 24, W - 24, 80, 22)}" stroke="${acc}" stroke-width="2.2" fill="none"/><path d="${walk(12, 24, W - 24, 80, 30)}" stroke="${ink}" stroke-width="1.4" fill="none" opacity=".6"/>`,
      nefm: (() => { let p = ""; const lv = 4; for (let i = 0; i < lv; i++) for (let j = 0; j <= i; j++) { const x = 40 + i * 48, y = H / 2 + (j - i / 2) * 26; p += `<path d="M${x} ${y} L${x + 48} ${y - 13} M${x} ${y} L${x + 48} ${y + 13}" stroke="${ink}" stroke-width="1.4"/><circle cx="${x}" cy="${y}" r="4" fill="${i === 0 ? acc : "var(--surface)"}" stroke="${ink}" stroke-width="1.4"/>`; } return p; })(),
    };
    return `<svg class="tm-cover-svg ${cls || ""}" viewBox="0 0 ${W} ${H}" role="img" aria-hidden="true" focusable="false"><defs><marker id="ah-${code}" markerUnits="userSpaceOnUse" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="${ink}"/></marker><marker id="unused-${code}"><path d="M0 0 L8 4 L0 8 z" fill="${ink}"/></marker></defs>
      <rect width="${W}" height="${H}" fill="var(--inset)"/>${m[code] || axis}<text x="${W - 14}" y="${H - 8}" text-anchor="end" class="tm-cover-code">${esc(code.toUpperCase())}</text></svg>`;
  }
  function bookProgress(code) {
    const st = code === BOOK.code ? S : bookState(code); const act = C.activeFn(st);
    const pool = (DECKS[code].pool || DECKS[code].all).filter(act);
    const seen = pool.filter((c) => st.cards[c.id]).length;
    const mature = pool.filter((c) => st.cards[c.id] && st.cards[c.id].ivl >= 21).length;
    return { total: pool.length, seen, mature, st };
  }
  function bookProgressHTML(code) {
    const p = bookProgress(code); const pc = p.total ? (100 * p.seen) / p.total : 0;
    return `<div class="tm-progress"><div class="row between small"><span class="lbl">${esc(t("tm_studied"))}</span><span class="tm-num">${nf(p.seen)} / ${nf(p.total)}</span></div>
      <div class="tm-bar" role="progressbar" aria-valuemin="0" aria-valuemax="${p.total}" aria-valuenow="${p.seen}" aria-label="${esc(t("tm_studied"))}"><span style="width:${pc.toFixed(1)}%"></span></div>
      <div class="row between small muted"><span>${esc(t("tm_mature"))}</span><span class="tm-num">${nf(p.mature)}</span></div></div>`;
  }
  let libQ = "";
  function viewLibrary(main) {
    const col = document.createElement("div"); col.className = "col wide tm-page tm-lib"; main.appendChild(col);
    const marks = new Set(G.libMarks || []); const cat = G.libCat || "all";
    const cats = [["all", "tm_all"], ["marked", "tm_marked"], ["opt", "cat_opt"], ["exo", "cat_exo"], ["fe", "cat_fe"], ["math", "cat_math"]];
    const totalCards = BOOKS.reduce((a, b) => a + DECKS[b.code].all.length, 0);
    col.innerHTML = `<header class="tm-head"><div class="tm-crumb lbl">${esc(t("library"))}</div><h1>${esc(t("books_h"))}</h1>
        <p class="muted">${esc(t("tm_lib_sub", { b: nf(BOOKS.length), c: nf(totalCards), f: nf(FXM ? FXM.count : 0) }))}</p></header>
      <div class="tm-lib-bar"><input type="search" id="libQ" value="${esc(libQ)}" placeholder="${esc(t("tm_lib_ph"))}" aria-label="${esc(t("tm_lib_ph"))}">
        <div class="tm-chips" role="group" aria-label="${esc(t("tm_filter"))}">${cats.map(([k, l]) => `<button class="chip" data-cat="${k}" aria-pressed="${cat === k}">${esc(t(l))}${k === "marked" ? ` <span class="tm-num">${marks.size}</span>` : ""}</button>`).join("")}</div></div>
      <div class="tm-grid" id="libGrid"></div>
      <h2 class="tm-sec">${esc(t("tm_tools"))}</h2><div class="tm-grid tm-tools" id="libTools"></div>`;
    const grid = $("#libGrid", col);
    const paint = () => {
      const w = pfold(libQ).split(/\s+/).filter(Boolean);
      const list = BOOKS.filter((b) => (cat === "all" || (cat === "marked" ? marks.has(b.code) : BOOK_CAT[b.code] === cat)) && w.every((x) => pfold(b.meta.title + " " + b.meta.author + " " + b.code).includes(x)));
      grid.innerHTML = list.map((b) => {
        const p = bookProgress(b.code); const sm = C.summary(DECKS[b.code], p.st, now()); const pc = p.total ? (100 * p.seen) / p.total : 0;
        return `<article class="tm-card${b === BOOK ? " cur" : ""}">
          <button class="tm-cover" data-open="${b.code}" aria-label="${esc(t("tm_open", { b: b.meta.title }))}">${coverSVG(b.code)}</button>
          <div class="tm-card-b"><div class="tm-card-t"><h3 class="tm-serif">${esc(b.meta.title)}</h3>
            <button class="tm-mark" data-mark="${b.code}" aria-pressed="${marks.has(b.code)}" aria-label="${esc(t("tm_mark"))}" title="${esc(t("tm_mark"))}">${marks.has(b.code) ? "★" : "☆"}</button></div>
            <div class="muted small">${esc(b.meta.author)} · ${esc(t(("cat_" + BOOK_CAT[b.code])))}</div>
            <div class="tm-bar" aria-hidden="true"><span style="width:${pc.toFixed(1)}%"></span></div>
            <div class="row between small"><span class="tm-num">${nf(p.seen)} / ${nf(p.total)}</span><span><span class="tag st-rev">${nf(sm.learnDue + sm.queuedRev)} ${esc(t("due"))}</span> <span class="tag st-new">${nf(sm.queuedNew)} ${esc(t("remain_new").toLowerCase())}</span></span></div>
          </div></article>`;
      }).join("") || `<p class="muted">${esc(t("s_none"))}</p>`;
    };
    paint();
    const tools = [["formulas", "catalog", "tm_t_fx", "tm_t_fx_p"], ["formulas", "quiz", "tm_t_quiz", "tm_t_quiz_p"], ["formulas", "lab", "tm_t_lab", "tm_t_lab_p"], ["formulas", "sym", "tm_t_sym", "tm_t_sym_p"], ["read", "", "tm_t_read", "tm_t_read_p"], ["search", "", "tm_t_search", "tm_t_search_p"]].filter((x) => x[0] !== "formulas" || FXM);
    $("#libTools", col).innerHTML = tools.map(([r, tab, h, p]) => `<button class="tm-tool" data-tool="${r}" data-tab="${tab}"><span class="tm-tool-ico" aria-hidden="true">${ico(r)}</span><span><b class="tm-serif">${esc(t(h))}</b><span class="muted small">${esc(t(p))}</span></span></button>`).join("");
    $("#libQ", col).addEventListener("input", (e) => { libQ = e.target.value; paint(); });
    col.addEventListener("click", async (e) => {
      const c = e.target.closest("[data-cat]"); if (c) { G.libCat = c.dataset.cat; saveG(); return render({ keepScroll: true }); }
      const mk = e.target.closest("[data-mark]"); if (mk) { const k = mk.dataset.mark; marks.has(k) ? marks.delete(k) : marks.add(k); G.libMarks = [...marks]; saveG(); return render({ keepScroll: true }); }
      const o = e.target.closest("[data-open]"); if (o) { if (o.dataset.open !== BOOK.code) await switchBook(o.dataset.open); return go("today"); }
      const tl = e.target.closest("[data-tool]"); if (tl) { if (tl.dataset.tab && FXM && FXM.tab) FXM.tab(tl.dataset.tab); return go(tl.dataset.tool); }
    });
  }
  // TraderMath-style 3-2-1 before a round; any key or click skips it; off in Settings or with reduced motion
  function countdown(next) {
    const reduce = G.motion === "reduce" || (G.motion !== "full" && window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches);
    if (G.countdown === false || reduce) return next();
    const ov = document.createElement("div"); ov.className = "tm-count"; ov.setAttribute("role", "status"); ov.setAttribute("aria-live", "assertive");
    document.body.appendChild(ov); let n = 3, done = false;
    const end = () => { if (done) return; done = true; clearInterval(tm); ov.remove(); removeEventListener("keydown", skip, true); next(); };
    const skip = (e) => { e.preventDefault(); e.stopPropagation(); end(); };
    const show = () => { ov.innerHTML = `<div class="tm-count-n">${n}</div><div class="tm-count-h">${esc(t("tm_skip"))}</div>`; };
    show(); const tm = setInterval(() => { n -= 1; if (n <= 0) end(); else show(); }, 650);
    addEventListener("keydown", skip, true); ov.addEventListener("click", end);
  }
  window.DDCountdown = countdown;
  // TraderMath-style results: score first, then the numbers behind it, from the review log since the round began
  function resultsHTML(from, t0) {
    const ev = (S.log || []).slice(from || 0); const n = ev.length;
    if (!n) return "";
    const g = [0, 0, 0, 0, 0]; ev.forEach((e) => g[e.g]++);
    const recalled = n - g[1]; const pc = Math.round((100 * recalled) / n);
    const mins = Math.max(1, Math.round((ev[n - 1].t - (t0 || ev[0].t)) / 60000));
    const nw = ev.filter((e) => e.k === "new").length;
    const row = (k, v) => `<div class="tm-res-i"><span class="lbl">${esc(t(k))}</span><b class="tm-num">${v}</b></div>`;
    return `<div class="tm-res"><div class="tm-res-score"><b class="tm-num">${pc}%</b><span class="lbl">${esc(t("tm_recalled"))}</span></div>
      <div class="tm-res-grid">${row("tm_cards", nf(n))}${row("tm_new", nf(nw))}${row("tm_time", t("est_min", { m: nf(mins) }).replace("≈ ", ""))}${row("tm_per", nf(Math.round((mins * 60) / n)) + " s")}</div>
      <div class="tm-res-grades">${[1, 2, 3, 4].map((k) => `<div class="tm-gr g${k}"><span class="lbl">${esc(t(["", "again", "hard", "good", "easy"][k]))}</span><div class="tm-bar"><span style="width:${((100 * g[k]) / n).toFixed(1)}%"></span></div><b class="tm-num">${g[k]}</b></div>`).join("")}</div></div>`;
  }
  // Seconds per card from this book's own review history: median gap between consecutive ratings
  // in the same sitting (gaps over 5 minutes are breaks). Falls back to stated defaults until 30 gaps exist.
  function paceOf(st) {
    const log = (st.log || []).slice(-600); const by = { new: [], learn: [], review: [] };
    for (let i = 1; i < log.length; i++) {
      const gap = (log[i].t - log[i - 1].t) / 1000; if (gap <= 2 || gap > 300) continue;
      const k = log[i].k === "new" ? "new" : log[i].k === "review" ? "review" : "learn"; by[k].push(gap);
    }
    const med = (a, d) => { if (a.length < 10) return d; const b = a.slice().sort((x, y) => x - y); return b[b.length >> 1]; };
    const all = by.new.length + by.learn.length + by.review.length;
    return { measured: all >= 30, new: med(by.new, 40), learn: med(by.learn, 15), review: med(by.review, 20) };
  }
  // a new card is seen once as new and, on average, about twice more in learning steps today
  function estimateSec(sm, p) { return sm.queuedNew * (p.new + 2 * p.learn) + sm.learnDue * p.learn + sm.queuedRev * p.review; }
  function quickCards(min, sm, p) { const per = estimateSec(sm, p) / Math.max(1, sm.queued); return Math.max(3, Math.round(min * 60 / Math.max(5, per))); }
  function allBooksPanel() {
    const box = document.createElement("section"); box.className = "panel all-books";
    const rows = BOOKS.map((b) => {
      const st = b === BOOK ? S : bookState(b.code); const sm = C.summary(DECKS[b.code], st, now());
      const due = sm.learnDue + sm.queuedRev; const mins = sm.queued ? Math.max(1, Math.round(estimateSec(sm, paceOf(st)) / 60)) : 0;
      return { b, due, nw: sm.queuedNew, mins, cur: b === BOOK };
    });
    const tot = rows.reduce((a, r) => a + r.mins, 0);
    box.innerHTML = `<div class="row between"><h2>${esc(t("all_books"))}</h2><span class="muted small">${esc(t("est_total", { m: nf(tot) }))}</span></div>
      <div class="ab-list">${rows.map((r) => `<button class="ab-row" data-ab="${r.b.code}" ${r.cur ? 'aria-current="true"' : ""}>
        <span class="ab-t">${esc(r.b.meta.title)}<small>${esc(r.b.meta.author)}</small></span>
        <span class="tag st-rev">${nf(r.due)} ${esc(t("due"))}</span><span class="tag st-new">${nf(r.nw)} ${esc(t("remain_new").toLowerCase())}</span>
        <span class="ab-m muted small">${r.mins ? esc(t("est_min", { m: nf(r.mins) })) : "—"}</span></button>`).join("")}</div>`;
    $$("[data-ab]", box).forEach((x) => (x.onclick = async () => { if (x.dataset.ab !== BOOK.code) await switchBook(x.dataset.ab); else window.scrollTo(0, 0); }));
    return box;
  }
  function countBox(k, v, cls, sub) {
    return `<div class="count ${cls}" role="listitem" style="--c:var(${cls === "st-learn" ? "--learn" : cls === "st-rev" ? "--rev" : cls === "st-new" ? "--new" : "--outline"})"><div class="v">${nf(v)}</div><div class="l">${esc(t(k))}</div>${sub ? `<div class="s">${esc(sub)}</div>` : ""}</div>`;
  }
  function emptyState(nx) {
    const box = document.createElement("div"); box.className = "empty";
    const why = { "empty-scope": "empty_scope", "new-limit": "empty_new_limit", "review-limit": "empty_rev_limit", "all-seen": "empty_all" }[nx.reason] || "empty_done";
    box.innerHTML = `<h2>${esc(t(why))}</h2>${nx.nextDue ? `<p class="why">${esc(t("q_next", { t: fmtTime(nx.nextDue) }))}</p>` : ""}${nx.waitUntil ? `<p class="why">${esc(t("q_next", { t: fmtTime(nx.waitUntil) }))}</p>` : ""}`;
    const row = document.createElement("div"); row.className = "row"; row.style.justifyContent = "center";
    const add = (label, fn, primary) => { const b = document.createElement("button"); b.className = "btn" + (primary ? " primary" : ""); b.textContent = label; b.onclick = fn; row.appendChild(b); };
    if (nx.reason !== "empty-scope") add(t("act_extra"), () => { S.session = Object.assign({}, S.session || {}, { extraNew: true, day: SRS.dayKey(now()) }); saveSoon(); go("study"); }, nx.reason === "new-limit");
    add(t("act_scope"), openScope, nx.reason === "empty-scope");
    add(t("act_read"), () => go("read"));
    add(t("act_search"), () => go("search"));
    box.appendChild(row);
    return box;
  }
  function onlyBanner() {
    const b = document.createElement("div"); b.className = "banner only-banner"; b.style.setProperty("--c", "var(--primary)");
    b.innerHTML = `<div class="row between"><span>${esc(t("c_only", { c: conceptName(S.session.onlyC || "") }))}</span><button class="btn small">${esc(t("c_clear"))}</button></div>`;
    $("button", b).onclick = () => { S.session.only = null; S.session.onlyC = null; S.session.extraNew = false; S.session.cur = null; S.session.shown = false; saveSoon(); render({ keepScroll: true }); };
    return b;
  }
  function overrideBanner() {
    const b = document.createElement("div"); b.className = "banner"; b.style.setProperty("--c", "var(--note)");
    const chs = S.session.scopeOverride.map((no) => chLabel(no)).join(", ");
    b.innerHTML = `<div class="row between"><span>${esc(t("scope_override", { c: chs }))}</span><button class="btn small">${esc(t("clear_override"))}</button></div>`;
    $("button", b).onclick = () => { S.session.scopeOverride = null; S.session.cur = null; S.session.shown = false; saveSoon(); render({ keepScroll: true }); };
    return b;
  }
  function scopeSummary() {
    const p = document.createElement("section"); p.className = "panel";
    const all = DECK.chapters.length; const sel = S.settings.scope.length;
    const bw = DECK.chapters.some((c) => c.no === 99);
    const what = sel === all ? t("scope_all") : t("scope_sel", { n: nf(sel), m: nf(all) });
    const ty = S.settings.types.length === DECK.types.length ? t("types_all") : t("types_some", { n: S.settings.types.length, m: DECK.types.length });
    p.innerHTML = `<h2>${esc(t("scope_h"))}</h2><div class="scope-sum"><span class="what">${esc(what)}</span>${bw && S.settings.scope.includes(99) ? `<span class="tag st-note">${esc(t("scope_bw"))}</span>` : ""}<span class="muted small">${esc(ty)}</span>
      <span class="top-sp"></span><button class="btn" id="scopeBtn">${esc(t("scope_change"))}</button></div>
      <p class="muted small" style="margin:8px 0 0">${esc(S.settings.interleave ? t("scope_order_i") : t("scope_order_b"))}</p>`;
    $("#scopeBtn", p).onclick = openScope;
    return p;
  }
  function openScope() {
    const n = now();
    const body = document.createElement("div");
    const sel = new Set(S.settings.scope), types = new Set(S.settings.types);
    function rows(filter) {
      const f = (filter || "").toLocaleLowerCase(L());
      return DECK.chapters.filter((ch) => !f || (chLabel(ch.no) + " " + loc(ch.title) + " " + (ch.title.en || "") + " " + (ch.title.tr || "")).toLocaleLowerCase(L()).includes(f)).map((ch) => {
        const sm = C.summary(DECK, S, n, (c) => c.ch === ch.no && types.has(c.t));
        const id = "sc-" + String(ch.no);
        return `<label class="ch-row" for="${id}"><input type="checkbox" id="${id}" data-ch="${ch.no}" ${sel.has(ch.no) ? "checked" : ""}>
          <span class="no">${ch.no === 99 ? "★" : ch.no}</span><span class="tt">${esc(loc(ch.title))}<small>${esc(chLabel(ch.no))}${ch.pages ? " · " + esc(t("pages")) + " " + esc(ch.pages) : ""} · ${nf(ch.cards.length)} ${esc(t("cards"))}</small></span>
          <span class="cc"><span class="tag st-new">${nf(sm.newEligible)} ${esc(t("remain_new").toLowerCase())}</span><span class="tag st-rev">${nf(sm.learnDue + sm.revDue)} ${esc(t("due"))}</span></span></label>`;
      }).join("");
    }
    body.innerHTML = `<div class="row" style="margin-bottom:8px"><input type="search" id="chFind" placeholder="${esc(t("scope_find"))}" aria-label="${esc(t("scope_find"))}" style="flex:1"><button class="btn small" id="chAll">${esc(t("all"))}</button><button class="btn small" id="chNone">${esc(t("none"))}</button></div>
      <div class="ch-list" id="chList" role="group" aria-label="${esc(t("chapter"))}">${rows("")}</div>
      <h3>${esc(t("card_types"))}</h3><div class="type-chips">${DECK.types.map((k) => `<button class="type-chip" data-type="${k}" aria-pressed="${types.has(k)}">${esc(typeLabel(k))}</button>`).join("")}</div>
      <label class="check" style="margin-top:12px"><input type="checkbox" id="chInter" ${S.settings.interleave ? "checked" : ""}><span>${esc(t("interleave"))}</span></label>`;
    const commit = () => { S.settings.scope = DECK.chapters.map((c) => c.no).filter((x) => sel.has(x)); S.settings.types = DECK.types.filter((x) => types.has(x)); if (S.session) { S.session.cur = null; S.session.shown = false; } saveSoon(); };
    openLayer({ title: t("scope_h"), body, foot: `<button class="btn primary" data-close>${esc(t("done"))}</button>`, onClose: () => render({ keepScroll: true }),
      init: (ov) => {
        const list = $("#chList", ov);
        const bindRows = () => $$("input[data-ch]", list).forEach((cb) => (cb.onchange = () => { const no = Number(cb.dataset.ch); cb.checked ? sel.add(no) : sel.delete(no); commit(); }));
        bindRows();
        $("#chFind", ov).oninput = (e) => { list.innerHTML = rows(e.target.value); bindRows(); };
        $("#chAll", ov).onclick = () => { DECK.chapters.forEach((c) => sel.add(c.no)); commit(); list.innerHTML = rows($("#chFind", ov).value); bindRows(); };
        $("#chNone", ov).onclick = () => { sel.clear(); commit(); list.innerHTML = rows($("#chFind", ov).value); bindRows(); };
        $$("[data-type]", ov).forEach((b) => (b.onclick = () => { const k = b.dataset.type; types.has(k) ? types.delete(k) : types.add(k); b.setAttribute("aria-pressed", types.has(k)); commit(); list.innerHTML = rows($("#chFind", ov).value); bindRows(); }));
        $("#chInter", ov).onchange = (e) => { S.settings.interleave = e.target.checked; commit(); };
      } });
  }

  // ---------- STUDY ----------
  let undoStack = [];
  let committing = false;
  function sessionSeed() {
    const day = SRS.dayKey(now());
    if (!S.session || S.session.day !== day) return SRS.unit(BOOK.code + "|" + day) * 1e9 >>> 0;
    return S.session.seed;
  }
  function ensureSession() {
    const day = SRS.dayKey(now());
    if (!S.session || S.session.day !== day) S.session = { day, seed: sessionSeed(), cur: null, shown: false, extraNew: false, scopeOverride: S.session ? S.session.scopeOverride || null : null, t0: Date.now(), from: (S.log || []).length };
    if (S.session.from === undefined) { S.session.from = (S.log || []).length; S.session.t0 = Date.now(); } // sessions saved by 1.4.0
    return S.session;
  }
  function curCard() { return S.session && S.session.cur ? DECK.byId[S.session.cur] || null : null; }
  function pickNext() {
    const ss = ensureSession();
    const nx = C.nextCard(DECK, effScopeState(), now(), { seed: ss.seed, extraNew: ss.extraNew });
    ss.cur = nx.card ? nx.card.id : null; ss.shown = false; ss.kind = nx.kind || null;
    return nx;
  }
  function viewStudy(main) {
    const ss = ensureSession();
    let nx = null;
    if (!ss.cur || !DECK.byId[ss.cur]) { nx = pickNext(); saveSoon(); }
    const card = curCard();
    const col = document.createElement("div"); col.className = "col"; main.appendChild(col);
    if (ss.scopeOverride) col.appendChild(overrideBanner());
    if (ss.only) col.appendChild(onlyBanner());
    if (ss.fxq && FXM && window.DDFxQuiz && window.DDFxQuiz.mini) {
      const box = document.createElement("section"); box.className = "panel fxq-panel"; box.id = "fxqPanel"; col.appendChild(box);
      const ok = window.DDFxQuiz.mini(box, ss.fxq, FXM.api, () => { ss.fxq = null; saveSoon(); render({ focusMain: false }); const rb = $("#revealBtn"); if (rb) rb.focus({ preventScroll: true }); });
      if (ok) { renderShell(); return; }
      box.remove(); ss.fxq = null; saveSoon();
    }
    if (ss.goal && ss.goal.done >= ss.goal.n && card && !ss.shown) {
      const p = document.createElement("section"); p.className = "panel goal-done tm-results"; p.id = "goalDone";
      p.innerHTML = `<h2>${esc(t("quick_done", { n: nf(ss.goal.done) }))}</h2>${resultsHTML(ss.goal.from, ss.goal.t0)}<p class="muted">${esc(t("quick_done_p"))}</p><div class="row"><button class="btn primary" id="goalMore">${esc(t("quick_more"))}</button><button class="btn" data-go="today">${esc(t("today"))}</button></div>`;
      col.appendChild(p); renderShell(); document.body.classList.remove("in-session");
      $("#goalMore", p).onclick = () => { delete ss.goal; saveSoon(); render(); };
      return;
    }
    if (!card) {
      if ((S.log || []).length > (ss.from || 0)) {
        const r = document.createElement("section"); r.className = "panel tm-results"; r.id = "sessResults";
        r.innerHTML = `<h2>${esc(t("tm_sess_done"))}</h2>${resultsHTML(ss.from, ss.t0)}`; col.appendChild(r);
      }
      const p = document.createElement("section"); p.className = "panel";
      p.appendChild(emptyState(nx || C.nextCard(DECK, effScopeState(), now(), { seed: ss.seed })));
      if (nx && nx.waitUntil) setTimeout(() => { if (route === "study" && !curCard()) render({ keepScroll: true }); }, Math.min(10 * 60 * 1000, Math.max(1000, nx.waitUntil - now() + 500)));
      col.appendChild(p);
      if (undoStack.length) { const u = document.createElement("button"); u.className = "btn"; u.textContent = t("undo") + " (Ctrl+Z)"; u.onclick = undo; col.appendChild(u); }
      renderShell();
      return;
    }
    const sm = C.summary(DECK, effScopeState(), now());
    const top = document.createElement("div"); top.className = "study-top";
    top.innerHTML = `<span>${esc(BOOK.meta.title)}</span><span aria-hidden="true">›</span><span>${esc(chLabel(card.ch))} · ${esc(chTitle(card.ch))}</span><span aria-hidden="true">›</span>${typeTag(card.t)}
      ${ss.goal ? `<span class="tag st-note goal-tag">${esc(t("quick_prog", { d: nf(ss.goal.done), n: nf(ss.goal.n) }))}</span>` : ""}
      <span class="remain" aria-label="${esc(t("remaining"))}"><span class="tag st-new">${esc(t("remain_new"))} ${nf(sm.queuedNew)}</span><span class="tag st-learn">${esc(t("remain_learn"))} ${nf(sm.learnDue)}</span><span class="tag st-rev">${esc(t("remain_rev"))} ${nf(sm.queuedRev)}</span></span>`;
    col.appendChild(top);
    { // thin progress bar for the round: short session → its card count; otherwise rated so far vs still queued
      const done = ss.goal ? ss.goal.done : Math.max(0, (S.log || []).length - (ss.from || 0)); const tot = ss.goal ? ss.goal.n : done + sm.queued;
      const bar = document.createElement("div"); bar.className = "tm-bar tm-sess"; bar.setAttribute("role", "progressbar"); bar.setAttribute("aria-label", t("tm_round"));
      bar.setAttribute("aria-valuemin", "0"); bar.setAttribute("aria-valuemax", String(tot)); bar.setAttribute("aria-valuenow", String(done));
      bar.innerHTML = `<span style="width:${tot ? ((100 * done) / tot).toFixed(1) : 0}%"></span>`; col.appendChild(bar);
    }
    const art = document.createElement("article"); art.className = "card"; art.setAttribute("aria-label", typeLabel(card.t));
    art.innerHTML = cardHead(card) + `<div class="question" id="qText">${loc(card.q)}</div>`;
    if (!ss.shown && card.t === "diyagram") art.appendChild(sketchBlock());
    if (!ss.shown && G.recall !== false) {
      const rc = document.createElement("div"); rc.className = "recall";
      rc.innerHTML = `<label class="sr-only" for="recallIn">${esc(t("recall_lbl"))}</label><textarea id="recallIn" rows="2" placeholder="${esc(t("recall_ph"))}">${esc(ss.recall && ss.recall.id === card.id ? ss.recall.text : "")}</textarea>`;
      const ta = $("textarea", rc);
      ta.oninput = () => { ss.recall = { id: card.id, text: ta.value }; saveSoon(); ta.style.height = "auto"; ta.style.height = Math.min(320, ta.scrollHeight + 2) + "px"; };
      ta.onkeydown = (e) => { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); ss.recall = { id: card.id, text: ta.value }; reveal(); } };
      art.appendChild(rc);
    }
    if (ss.shown) art.appendChild(answerBlock(card, { ai: true, session: true }));
    col.appendChild(art);
    col.appendChild(studyDock(card, ss.shown));
    math(art);
    if (AI && ss.shown) { AI.mount(art); if (AI.onReveal) AI.onReveal(card); }
  }
  function cardHead(c) {
    return `<div class="card-head">${typeTag(c.t)}${c.cloze ? `<span class="tag st-note" title="${esc(t("cloze_tip"))}">${esc(t("cloze_tag", { k: c.cloze.k, n: c.cloze.n }))}</span>` : ""}<span>${esc(chLabel(c.ch))} · ${esc(chTitle(c.ch))}</span><span aria-hidden="true">·</span><span>${esc(loc(c.src))}</span></div>`;
  }
  function sketchBlock() {
    const w = document.createElement("div");
    w.innerHTML = `<div class="sketch-hint"><span>${esc(t("sketch"))}</span><button class="btn small" aria-expanded="false" id="scratchBtn">${esc(t("scratch"))}</button></div>`;
    $("#scratchBtn", w).onclick = (e) => {
      const ex = $(".scratch", w);
      if (ex) { ex.remove(); e.target.setAttribute("aria-expanded", "false"); return; }
      e.target.setAttribute("aria-expanded", "true");
      const box = document.createElement("div"); box.className = "scratch";
      box.innerHTML = `<canvas aria-label="${esc(t("scratch"))}"></canvas><div class="row"><span class="muted small">${esc(t("scratch_note"))}</span><button class="btn small">${esc(t("clear"))}</button></div>`;
      w.appendChild(box);
      const cv = $("canvas", box); const r = cv.getBoundingClientRect(); const dpr = window.devicePixelRatio || 1;
      cv.width = r.width * dpr; cv.height = 260 * dpr; const g = cv.getContext("2d"); g.scale(dpr, dpr);
      g.strokeStyle = getComputedStyle(document.documentElement).getPropertyValue("--text"); g.lineWidth = 2; g.lineCap = "round";
      let draw = false;
      const pos = (ev) => { const b = cv.getBoundingClientRect(); return [ev.clientX - b.left, ev.clientY - b.top]; };
      cv.onpointerdown = (ev) => { draw = true; cv.setPointerCapture(ev.pointerId); const [x, y] = pos(ev); g.beginPath(); g.moveTo(x, y); };
      cv.onpointermove = (ev) => { if (!draw) return; const [x, y] = pos(ev); g.lineTo(x, y); g.stroke(); };
      cv.onpointerup = () => (draw = false);
      $("button", box).onclick = () => g.clearRect(0, 0, cv.width, cv.height);
    };
    return w;
  }
  // ---------- 1.7.0: the same topic in other books (tools/build_xref.js) ----------
  const XREF = window.DD_XREF || {}; const CONC = window.DD_CONCEPTS || {};
  const CONC_CARDS = window.DD_CONCEPT_CARDS || {}; const CONC_N = Object.keys(CONC_CARDS).length;
  let XCARD = null;
  function xcard(code, id) {
    if (!XCARD) { XCARD = {}; BOOKS.forEach((b) => { const m = {}; b.data.chapters.forEach((ch) => ch.cards.forEach((c) => (m[c.id] = { c, ch }))); XCARD[b.code] = m; }); }
    return XCARD[code] && XCARD[code][id];
  }
  const baseId = (id) => String(id).split("~")[0];
  function xrefs(c, code) { return (XREF[(code || BOOK.code) + ":" + baseId(c.id)] || []).filter(([bk, id]) => xcard(bk, id)); }
  const conceptName = (k) => { const n = CONC[k] ? (L() === "tr" ? CONC[k][1] : CONC[k][0]) : k; return n.charAt(0).toLocaleUpperCase(L() === "tr" ? "tr" : "en") + n.slice(1); };
  function xrefHTML(c, canOpen) {
    const xs = xrefs(c); if (!xs.length) return "";
    const items = xs.map(([bk, id, , ks]) => {
      const { c: o, ch } = xcard(bk, id); const b = BOOKS.find((x) => x.code === bk);
      const where = `${esc(b.short)} · ${esc(chLabel(ch.no, b.data))}${ch.title ? " · " + esc(loc(ch.title)) : ""}`;
      const tags = ks.map((k) => CONC_CARDS[k] ? `<button class="chip xref-chip" data-concept="${esc(k)}" title="${esc(t("c_page"))}">${esc(conceptName(k))}</button>` : `<span class="chip xref-chip">${esc(conceptName(k))}</span>`).join("");
      return `<details class="xref-it" data-xb="${esc(bk)}" data-xi="${esc(id)}"><summary><span class="xref-where">${where}</span><span class="xref-q">${loc(o.q)}</span><span class="xref-tags" title="${esc(t("xref_shared"))}">${tags}</span></summary>
        <div class="xref-body"><div class="answer">${loc(o.a)}</div><div class="src">${esc(t("source"))}: ${esc(b.cite || b.short)}, ${esc(loc(o.src))}</div>
        ${canOpen ? `<div class="row"><button class="btn small" data-xopen="${esc(bk)}|${esc(id)}">${esc(t("xref_open"))} →</button></div>` : ""}</div></details>`;
    }).join("");
    return `<section class="xref" aria-label="${esc(t("xref_h"))}"><div class="xref-head"><h3>${esc(t("xref_h"))}</h3><span class="hint small">${esc(t("xref_sub"))}</span></div>${items}</section>`;
  }
  async function openXref(code, id, from) {
    if (code !== BOOK.code) await switchBook(code);
    if (BOOK.code !== code) return;
    const c = DECK.byId[id]; if (!c) return;
    const ch = chOf(DECK, c.ch);
    S.learnPos.test = false; setReadPos(ch, c.idx);
    go("read", from ? { fromXref: from } : {});
  }
  const DEEP_KEYS = ["intu", "simple", "sym", "steps", "real", "use", "hook"];
  // ---------- 1.8.0: concept pages ----------
  function conceptCards(k) { return (CONC_CARDS[k] || []).map((x) => { const i = x.indexOf(":"); return [x.slice(0, i), x.slice(i + 1)]; }).filter(([bk, id]) => xcard(bk, id)); }
  function viewConcepts(main) {
    const col = document.createElement("div"); col.className = "col wide concepts"; main.appendChild(col);
    const k = UI.concept && CONC_CARDS[UI.concept] ? UI.concept : null;
    if (!k) {
      const q = (UI.cq || "").toLowerCase();
      const groups = {}; Object.keys(CONC_CARDS).forEach((id) => { const c = CONC[id]; if (!c) return; if (q && !(c[0] + " " + c[1]).toLowerCase().includes(q)) return; const g = L() === "tr" ? c[3] || c[2] : c[2]; (groups[g] = groups[g] || []).push(id); });
      const gs = Object.keys(groups);
      col.innerHTML = `<header class="page-h"><h1>${esc(t("concepts"))}</h1><p class="muted">${esc(t("concepts_sub", { n: nf(CONC_N) }))}</p></header>
        <input type="search" id="cFind" class="c-find" placeholder="${esc(t("c_find"))}" value="${esc(UI.cq || "")}" aria-label="${esc(t("c_find"))}">
        ${gs.length ? gs.map((g) => `<section class="c-group"><h2 class="lbl">${esc(g)}</h2><div class="c-grid">${groups[g].sort((a, b) => conceptName(a).localeCompare(conceptName(b), L())).map((id) => { const cs = conceptCards(id); const nb = new Set(cs.map((x) => x[0])).size; return `<button class="c-item" data-c="${esc(id)}"><span class="c-name">${esc(conceptName(id))}</span><span class="c-meta">${esc(t("c_cards", { n: nf(cs.length), b: nf(nb) }))}</span></button>`; }).join("")}</div></section>`).join("") : `<p class="muted">${esc(t("c_none"))}</p>`}`;
      const f = $("#cFind", col); let tm; f.oninput = () => { clearTimeout(tm); tm = setTimeout(() => { UI.cq = f.value; saveUI(); const pos = f.selectionStart; render({ keepScroll: true }); const nf2 = $("#cFind"); if (nf2) { nf2.focus(); try { nf2.setSelectionRange(pos, pos); } catch (e) {} } }, 200); };
      $$("[data-c]", col).forEach((b) => (b.onclick = () => { UI.concept = b.dataset.c; saveUI(); render(); }));
      return;
    }
    const cs = conceptCards(k); const byBook = {}; cs.forEach(([bk, id]) => (byBook[bk] = byBook[bk] || []).push(id));
    const books = BOOKS.filter((b) => byBook[b.code]);
    col.innerHTML = `<button class="btn small" id="cBack">← ${esc(t("c_back"))}</button>
      <header class="page-h"><h1>${esc(conceptName(k))}</h1><p class="muted">${esc(t("c_cards", { n: nf(cs.length), b: nf(books.length) }))}</p></header>
      ${books.map((b) => `<section class="panel c-book"><div class="c-book-h"><div><h2>${esc(b.meta.title)}</h2><span class="muted small">${esc(b.meta.author)}</span></div><button class="btn primary small" data-cstudy="${esc(b.code)}">${esc(t("c_study", { n: nf(byBook[b.code].length) }))}</button></div>
        ${byBook[b.code].map((id) => { const { c: o, ch } = xcard(b.code, id); return `<details class="xref-it c-card"><summary><span class="xref-where">${esc(chLabel(ch.no, b.data))}${ch.title ? " · " + esc(loc(ch.title)) : ""} · ${esc(loc(o.src))}</span><span class="xref-q">${loc(o.q)}</span></summary><div class="xref-body"><div class="answer">${bulletize(loc(o.a))}</div><div class="row"><button class="btn small" data-copen="${esc(b.code)}|${esc(id)}">${esc(t("xref_open"))} →</button></div></div></details>`; }).join("")}</section>`).join("")}`;
    math(col);
    $("#cBack", col).onclick = () => { UI.concept = null; saveUI(); render(); };
    $$("[data-copen]", col).forEach((b) => (b.onclick = async () => { const [bk, id] = b.dataset.copen.split("|"); if (bk !== BOOK.code) await switchBook(bk); if (BOOK.code !== bk || !DECK.byId[id]) return; const c = DECK.byId[id]; S.learnPos.test = false; setReadPos(chOf(DECK, c.ch), c.idx); go("read", { fromConcept: k }); }));
    $$("[data-cstudy]", col).forEach((b) => (b.onclick = async () => { const bk = b.dataset.cstudy; if (bk !== BOOK.code) await switchBook(bk); if (BOOK.code !== bk) return; const ss = ensureSession(); Object.assign(ss, { only: byBook[bk].slice(), onlyC: k, extraNew: true, scopeOverride: null, cur: null, shown: false }); saveSoon(); go("study"); }));
  }
  // ---------- 1.8.0: notebook ("Defter") and copy for OneNote ----------
  const NB = () => { let x = Store.get("nb"); if (!x || !Array.isArray(x.items)) x = { items: [] }; return x; };
  const saveNb = (x) => Store.put("nb", x).catch(() => toast(t("save_err"), true));
  const nbKey = (kind, ref) => kind + ":" + (kind === "ai" ? ref : BOOK.code + ":" + baseId(ref));
  function nbButtonsHTML(kind, ref) {
    const has = NB().items.some((x) => x.key === nbKey(kind, ref));
    return `<button class="btn small ghost nb-save" data-nb="${esc(kind)}|${esc(ref)}" aria-pressed="${has}">📓 ${esc(t(has ? "nb_already" : "nb_save"))}</button><button class="btn small ghost nb-on" data-on="${esc(kind)}|${esc(ref)}">⧉ ${esc(t("nb_on"))}</button>`;
  }
  // a snapshot of what is saved, so the notebook keeps it even if the AI thread is cleared later
  function nbEntry(kind, ref, c) {
    const base = { key: nbKey(kind, ref), kind, book: BOOK.code, at: Date.now() };
    if (kind === "card") { const card = DECK.byId[ref] || c; if (!card) return null; const ch = chOf(DECK, card.ch); return Object.assign(base, { ref: baseId(card.id), title: plain(loc(card.q)), html: loc(card.a), src: `${BOOK.meta.title} — ${chLabel(card.ch)}${ch && ch.title ? " (" + loc(ch.title) + ")" : ""}, ${loc(card.src)}` }); }
    if (kind === "fx") { const it = (window.DD_FX.items || []).find((x) => x.id === ref); if (!it) return null; const b = BOOKS.find((x) => x.code === it.b); return Object.assign(base, { ref, book: it.b, title: loc(it.n), html: `<p>\\[${esc(it.f)}\\]</p>${it.fx ? `<p><b>${esc(t("fx_exact"))}:</b> \\[${esc(it.fx)}\\]</p>` : ""}${it.w ? `<p>${esc(fxText(it.w))}</p>` : ""}${it.x ? `<p>${esc(fxText(it.x))}</p>` : ""}`, src: `${b ? b.meta.title + " — " + chLabel(it.ch, b.data) : it.b + " — " + it.ch}, ${it.pg}` }); }
    if (kind === "ai") { const a = AI && AI.itemFor ? AI.itemFor(ref) : null; if (!a) return null; return Object.assign(base, { ref, card: a.cid, title: a.title, html: a.html, src: a.src }); }
    return null;
  }
  function pickTag(cb) {
    openLayer({ title: t("nb_pick"), body: `<div class="seg nb-tags" role="group">${[["imp", "nb_imp"], ["meth", "nb_meth"], ["", "nb_plain"]].map(([k, l], i) => `<button data-tag="${k}" aria-pressed="${i === 0}">${esc(t(l))}</button>`).join("")}</div><label class="field" style="margin-top:12px"><span>${esc(t("nb_mynote"))}</span><textarea id="nbNote" rows="3"></textarea></label>`,
      foot: `<button class="btn" data-close>${esc(t("cancel"))}</button><button class="btn primary" id="nbOk">${esc(t("nb_save"))}</button>`,
      init: (ov, layer) => { let tag = "imp"; $$("[data-tag]", ov).forEach((b) => (b.onclick = () => { tag = b.dataset.tag; $$("[data-tag]", ov).forEach((x) => x.setAttribute("aria-pressed", String(x === b))); })); $("#nbOk", ov).onclick = () => { const note = $("#nbNote", ov).value.trim(); layer.close(); cb(tag, note); }; } });
  }
  function nbSave(kind, ref, c, btn) {
    const nb = NB(); const key = nbKey(kind, ref);
    if (nb.items.some((x) => x.key === key)) { toast(t("nb_already")); return; }
    const e = nbEntry(kind, ref, c); if (!e) return;
    pickTag((tag, note) => { e.tag = tag; if (note) e.note = note; e.id = "n" + e.at.toString(36) + Math.random().toString(36).slice(2, 6); nb.items.unshift(e); saveNb(nb); toast(t("nb_saved")); if (btn && document.contains(btn)) { btn.setAttribute("aria-pressed", "true"); btn.textContent = "📓 " + t("nb_already"); } });
  }
  const TAGN = { imp: "nb_imp", meth: "nb_meth", "": "nb_plain" };
  // one block per entry: bold title, grey source line, your note, then the content — no empty lines in between
  function entryHTML(e) {
    return `<p><b>${esc(e.title)}</b></p><p style="color:#7f7f7f;font-size:9pt">${esc(t("nb_kind_" + e.kind))}${e.tag !== undefined ? " · " + esc(t(TAGN[e.tag || ""])) : ""} · ${esc(e.src || "")}</p>${e.note ? `<p><b>${esc(t("nb_mynote"))}:</b> ${esc(e.note)}</p>` : ""}${e.html}`;
  }
  async function copyHTML(html) {
    try { const how = await window.DDOffice.copy(html); toast(t(how === "rich" ? "nb_copied" : "nb_copied_txt"), false, 5000); }
    catch (e) { toast(t("save_err") + " " + (e && e.message ? e.message : ""), true); }
  }
  const copyOneNote = (list) => copyHTML(list.map(entryHTML).join("<hr>"));
  // 1.8.1: a part of the page picked with S (or a text selection) → OneNote / notebook
  function copySel(info) { if (info && info.html) copyHTML(info.html); }
  function saveSel(info) {
    if (!info || !info.html) return;
    const card = DECK.byId[info.cid]; const ch = card ? chOf(DECK, card.ch) : null;
    const e = { key: "sel:" + Date.now().toString(36), kind: "sel", book: BOOK.code, at: Date.now(), ref: card ? baseId(card.id) : null,
      title: String(info.text || "").replace(/\$+/g, "").replace(/\s+/g, " ").trim().slice(0, 90) + (String(info.text || "").length > 90 ? " …" : ""), html: info.html,
      src: card ? `${BOOK.meta.title} — ${chLabel(card.ch)}${ch && ch.title ? " (" + loc(ch.title) + ")" : ""}, ${loc(card.src)}` : BOOK.meta.title };
    pickTag((tag, note) => { const nb = NB(); e.tag = tag; if (note) e.note = note; e.id = "n" + e.at.toString(36) + Math.random().toString(36).slice(2, 6); nb.items.unshift(e); saveNb(nb); toast(t("nb_saved")); });
  }
  function bindNb() {} // buttons are handled by one delegated listener (AI answers repaint while streaming)
  document.addEventListener("click", (ev) => {
    const b = ev.target.closest && ev.target.closest("[data-nb], [data-on]"); if (!b) return;
    ev.preventDefault(); ev.stopPropagation();
    const [kind, ref] = (b.dataset.nb || b.dataset.on).split(/\|(.*)/s);
    if (b.dataset.nb) return nbSave(kind, ref, null, b);
    const saved = NB().items.find((x) => x.key === nbKey(kind, ref)); const e = saved || nbEntry(kind, ref, null); if (e) copyOneNote([e]);
  }, true);
  function viewNotebook(main) {
    const col = document.createElement("div"); col.className = "col wide notebook"; main.appendChild(col);
    const nb = NB(); const f = UI.nbf || ""; const q = (UI.nbq || "").toLowerCase();
    const list = nb.items.filter((e) => (f === "" || (f === "plain" ? !e.tag : e.tag === f)) && (!q || (e.title + " " + plain(e.html) + " " + (e.note || "")).toLowerCase().includes(q)));
    const count = (k) => nb.items.filter((e) => (k === "plain" ? !e.tag : e.tag === k)).length;
    col.innerHTML = `<header class="page-h"><h1>${esc(t("notebook"))}</h1><p class="muted">${esc(t("nb_sub"))}</p></header>
      <div class="nb-bar"><div class="seg" role="group">${[["", "nb_all", nb.items.length], ["imp", "nb_imp", count("imp")], ["meth", "nb_meth", count("meth")], ["plain", "nb_plain", count("plain")]].map(([k, l, n]) => `<button data-nbf="${k}" aria-pressed="${f === k}">${esc(t(l))} <span class="muted">${nf(n)}</span></button>`).join("")}</div>
        <input type="search" id="nbFind" placeholder="${esc(t("nb_find"))}" value="${esc(UI.nbq || "")}" aria-label="${esc(t("nb_find"))}">
        <span class="top-sp"></span>${list.length ? `<button class="btn small" id="nbAll">⧉ ${esc(t("nb_on_all"))}</button><button class="btn small ghost" id="nbMd">${esc(t("nb_md"))}</button>` : ""}</div>
      ${list.length ? list.map((e) => { const b = BOOKS.find((x) => x.code === e.book); return `<article class="panel nb-item" data-id="${esc(e.id)}"><div class="nb-h"><span class="tag ${e.tag === "imp" ? "st-learn" : e.tag === "meth" ? "st-rev" : "st-note"}">${esc(t(TAGN[e.tag || ""]))}</span><span class="muted small">${esc(t("nb_kind_" + e.kind))} · ${esc(b ? b.short : e.book)} · ${esc(fmtTime(e.at))}</span></div>
        <h3>${esc(e.title)}</h3>${e.note ? `<p class="nb-note">${esc(e.note)}</p>` : ""}<div class="answer nb-body ai-md">${e.html}</div><div class="src">${esc(e.src || "")}</div>
        <div class="row"><button class="btn small" data-on1="${esc(e.id)}">⧉ ${esc(t("nb_on"))}</button>${(e.kind !== "ai" || e.card) && (e.kind !== "sel" || e.ref) ? `<button class="btn small ghost" data-nbopen="${esc(e.id)}">${esc(t(e.kind === "fx" ? "fx_open" : "nb_open"))} →</button>` : ""}<select data-nbtag="${esc(e.id)}" aria-label="${esc(t("nb_tag"))}">${[["imp", "nb_imp"], ["meth", "nb_meth"], ["", "nb_plain"]].map(([k, l]) => `<option value="${k}" ${(e.tag || "") === k ? "selected" : ""}>${esc(t(l))}</option>`).join("")}</select><button class="btn small ghost danger" data-nbdel="${esc(e.id)}">${esc(t("nb_del"))}</button></div></article>`; }).join("") : `<p class="muted nb-empty">${esc(t("nb_empty"))}</p>`}`;
    math(col);
    $$("[data-nbf]", col).forEach((b) => (b.onclick = () => { UI.nbf = b.dataset.nbf; saveUI(); render({ keepScroll: true }); }));
    const fi = $("#nbFind", col); let tm; fi.oninput = () => { clearTimeout(tm); tm = setTimeout(() => { UI.nbq = fi.value; saveUI(); const pos = fi.selectionStart; render({ keepScroll: true }); const n2 = $("#nbFind"); if (n2) { n2.focus(); try { n2.setSelectionRange(pos, pos); } catch (e) {} } }, 200); };
    const byId = (id) => nb.items.find((x) => x.id === id);
    const all = $("#nbAll", col); if (all) all.onclick = () => copyOneNote(list);
    const md = $("#nbMd", col); if (md) md.onclick = async () => { const out = list.map((e) => `## ${e.title}\n\n*${t("nb_kind_" + e.kind)} · ${t(TAGN[e.tag || ""])} · ${e.src || ""}*\n\n${e.note ? "> " + e.note + "\n\n" : ""}${window.DDOffice.toPlain(e.html)}\n`).join("\n---\n\n"); try { const r = await P.saveFile(`delta-deck-defter-${SRS.dayKey(now())}.md`, `# ${t("notebook")}\n\n` + out); if (r && r.ok !== false) toast(t("exp_done") + (r.where ? ": " + r.where : "")); } catch (e) { toast(t("save_err") + " " + e.message, true); } };
    $$("[data-on1]", col).forEach((b) => (b.onclick = () => copyOneNote([byId(b.dataset.on1)])));
    $$("[data-nbtag]", col).forEach((sel) => (sel.onchange = () => { const e = byId(sel.dataset.nbtag); e.tag = sel.value; saveNb(nb); render({ keepScroll: true }); }));
    $$("[data-nbdel]", col).forEach((b) => (b.onclick = async () => { const ok = await confirmDialog(t("nb_del"), t("nb_del_q"), t("nb_del"), true); if (!ok) return; nb.items = nb.items.filter((x) => x.id !== b.dataset.nbdel); saveNb(nb); render({ keepScroll: true }); }));
    $$("[data-nbopen]", col).forEach((b) => (b.onclick = async () => { const e = byId(b.dataset.nbopen); if (e.kind === "fx") { if (FXM) FXM.open(e.ref); return; } const id = e.kind === "ai" ? String(e.card).split(":").pop() : e.ref; const bk = e.kind === "ai" && String(e.card).includes(":") ? String(e.card).split(":")[0] : e.book; if (bk && bk !== "fx" && bk !== "chat") openXref(bk, id, null); }));
  }
  // 1.8.0: a long one-paragraph answer is shown as bullet points (display only; the card text is unchanged)
  const ABBR = /(?:\b(?:e\.g|i\.e|vs|etc|cf|approx|örn|bkz|vb|vd|yy|yak|s|ss|p|pp|no|nr|dr|mr|ms|inc|ltd|co|corp|st|fig|eq|ch|bl|sec|vol|max|min)|\b[A-Z]|\d)\.$/i;
  function bulletize(html) {
    if (G.bullets === false || !html) return html;
    let h = String(html).trim();
    if (/<(ul|ol|table|pre|br|figure|div|h\d|blockquote|img|svg)\b/i.test(h) || /\\\[|\$\$/.test(h)) return html;
    if ((h.match(/<p\b/gi) || []).length > 1) return html;
    h = h.replace(/^<p[^>]*>/i, "").replace(/<\/p>$/i, "");
    if (plain(h).length < 220) return html;
    const keep = [];
    const prot = h.replace(/\\\([\s\S]*?\\\)|<(b|i|em|strong|a|span|sup|sub|code|u|mark|small)\b[^>]*>[\s\S]*?<\/\1>|<[^>]+>|\([^()]*\)|"[^"]*"|“[^”]*”/g, (m) => { keep.push(m); return "\u0000" + (keep.length - 1) + "\u0001"; });
    const raw = prot.split(/(?<=[.!?;])\s+(?=[A-ZÇĞİÖŞÜ0-9'‘\u0000])/);
    const segs = [];
    raw.forEach((x) => { const prev = segs[segs.length - 1]; if (prev !== undefined && (ABBR.test(prev) || plain(x.replace(/\u0000\d+\u0001/g, "x")).length < 14)) segs[segs.length - 1] = prev + " " + x; else segs.push(x); });
    if (segs.length < 3) return html;
    const back = (x) => x.replace(/\u0000(\d+)\u0001/g, (_, i) => keep[Number(i)]).replace(/;\s*$/, "");
    let lead = "";
    if (/:\s*$/.test(segs[0])) lead = `<p class="ans-lead">${back(segs.shift())}</p>`;
    return lead + `<ul class="ans-list">${segs.map((x) => `<li>${back(x)}</li>`).join("")}</ul>`;
  }
  let FXBYCARD = null;
  function fxFor(c) {
    if (!FXM || !window.DD_FX || !c || c.fx || c.chat) return [];
    if (!FXBYCARD) { FXBYCARD = {}; (window.DD_FX.items || []).forEach((it) => (it.cards || []).forEach((id) => { const k = it.b + ":" + id; (FXBYCARD[k] = FXBYCARD[k] || []).push(it); })); }
    return FXBYCARD[BOOK.code + ":" + baseId(c.id)] || [];
  }
  const fxText = (x) => String(x ? loc(x) : "").replace(/^\[book\]\s*/, "");
  function fxBoxHTML(c) {
    const xs = fxFor(c).slice(0, 3); if (!xs.length) return "";
    return `<section class="fxbox" aria-label="${esc(t(xs.length > 1 ? "fx_hn" : "fx_h"))}"><h3 class="fxbox-h">${esc(t(xs.length > 1 ? "fx_hn" : "fx_h"))}</h3>${xs.map((it) => `<div class="fxbox-it">
        <div class="fxbox-top"><b>${esc(loc(it.n))}</b><span class="tag ${it.k === "dirty" ? "st-learn" : "st-rev"}">${esc(t(it.k === "dirty" ? "fx_dirty" : "fx_exactk"))}</span></div>
        <div class="fx-formula sm">\\[${esc(it.f)}\\]</div>
        ${it.k === "dirty" && it.fx ? `<div class="fxbox-ex"><span class="lbl">${esc(t("fx_exact"))}</span><div class="fx-formula sm">\\[${esc(it.fx)}\\]</div></div>` : ""}
        ${it.w ? `<p class="small fxbox-w">${esc(fxText(it.w))}</p>` : ""}
        <div class="row"><button class="btn small" data-fxopen="${esc(it.id)}">${esc(t("fx_open"))} →</button>${nbButtonsHTML("fx", it.id)}</div></div>`).join("")}</section>`;
  }
  // the formula entries in words, for the AI's context
  function fxForAI(c) {
    return fxFor(c).slice(0, 3).map((it) => [`${it.n.en} (${it.k === "dirty" ? "dirty approximation" : "exact calculation formula"})`, "Formula: " + it.f, it.fx ? "Exact form: " + it.fx : "", it.w ? "What it shows: " + plain(it.w.en || "") : "", it.x ? "When it breaks: " + plain(it.x.en || "") : ""].filter(Boolean).join("\n"));
  }
  function answerBlock(c, o) {
    const wrap = document.createElement("div"); wrap.className = "answer-wrap";
    const ss = o && o.session ? S.session : null;
    const mine = ss && ss.recall && ss.recall.id === c.id && ss.recall.text.trim() ? ss.recall.text.trim() : "";
    const lapsed = !!(ss && ss.lapsed && ss.lapsed[c.id]);
    let html = mine ? `<div class="recall-show"><div class="lbl">${esc(t("recall_lbl"))}</div><div class="recall-txt">${esc(mine)}</div>${AI ? `<button class="btn small" data-cmp>✦ ${esc(t("recall_cmp"))}</button>` : ""}</div>` : "";
    html += `<div class="answer">${bulletize(loc(c.a))}</div>`;
    if (o && o.ai && AI && AI.explain) { const has = AI.hasLogic && AI.hasLogic(c); html += `<div class="logic-row"><button class="btn logic-btn" data-logic>✦ ${esc(t(has ? "logic_show" : "logic_btn"))}</button><span class="muted small">${esc(t("logic_sub"))}</span></div>`; }
    html += `<div class="nb-row">${nbButtonsHTML("card", c.id)}</div>`;
    if (c.img) html += figureHTML(c);
    html += fxBoxHTML(c);
    if (lapsed) html += `<div class="banner lapse-note" style="--c:var(--learn, var(--note))">${esc(t("lapse_note"))}</div>`;
    const d = c.d && (c.d[L()] || c.d.tr || c.d.en);
    if (d) {
      const parts = DEEP_KEYS.filter((k) => d[k] && d[k].length).map((k) => {
        let body;
        if (k === "sym") body = `<ul class="sym">${d.sym.map((x) => `<li><span class="sym-s">\\(${x[0]}\\)</span><span>${x[1]}</span></li>`).join("")}</ul>`;
        else if (k === "steps") body = `<ol>${d.steps.map((x) => `<li>${x}</li>`).join("")}</ol>`;
        else body = `<p>${d[k]}</p>` + (k === "hook" ? `<div class="cond">${esc(t("hook_cond"))}</div>` : "");
        const open = S.settings.deepOpen !== false || (lapsed && (k === "intu" || k === "simple"));
        return `<details class="deep-sec deep-${k}" ${open ? "open" : ""}><summary>${esc(t("d_" + k))}</summary><div class="deep-body">${body}</div></details>`;
      });
      if (parts.length) html += `<section class="deep" aria-label="${esc(t("deep"))}"><div class="deep-head"><h3>${esc(t("deep"))}</h3><span class="top-sp"></span><button class="btn small ghost" data-deep="open">${esc(t("expand_all"))}</button><button class="btn small ghost" data-deep="close">${esc(t("collapse_all"))}</button></div>${parts.join("")}</section>`;
    }
    const ex = loc(c.ex);
    if (ex) html += `<details class="note-panel" style="--c:var(--note)" open><summary><span class="tag st-note">${esc(t("note_h"))}</span></summary><div class="nb">${ex}</div></details>`;
    const ch = chOf(DECK, c.ch);
    html += `<div class="src">${esc(t("source"))}: ${esc(BOOK.meta.author)}, <i>${esc(BOOK.meta.title)}</i>, ${esc(loc(BOOK.meta.edition))} — ${esc(chLabel(c.ch))}${ch && ch.title ? " (" + esc(loc(ch.title)) + ")" : ""}, ${esc(loc(c.src))}</div>`;
    html += xrefHTML(c, !(o && o.session));
    if (o && o.ai && AI) html += AI.block(c);
    wrap.innerHTML = html;
    $$(".xref-it", wrap).forEach((d) => d.addEventListener("toggle", () => { if (d.open && !d.dataset.m) { d.dataset.m = "1"; math(d.querySelector(".xref-body")); } }));
    $$("[data-xopen]", wrap).forEach((b) => (b.onclick = () => { const [bk, id] = b.dataset.xopen.split("|"); openXref(bk, id, { code: BOOK.code, id: baseId(c.id) }); }));
    $$("[data-concept]", wrap).forEach((b) => (b.onclick = (e) => { e.preventDefault(); e.stopPropagation(); UI.concept = b.dataset.concept; saveUI(); go("concepts"); }));
    $$("[data-fxopen]", wrap).forEach((b) => (b.onclick = () => FXM.open(b.dataset.fxopen)));
    const lb = $("[data-logic]", wrap); if (lb) lb.onclick = () => { AI.explain(c); lb.textContent = "✦ " + t("logic_show"); };
    bindNb(wrap, c);
    const cb = $("[data-cmp]", wrap); if (cb) cb.onclick = () => AI.compare(c, mine);
    $$("[data-deep]", wrap).forEach((b) => (b.onclick = () => { const open = b.dataset.deep === "open"; $$(".deep-sec", wrap).forEach((x) => (x.open = open)); S.settings.deepOpen = open; saveSoon(); }));
    $$(".fig-expand", wrap).forEach((b) => (b.onclick = () => expandFigure(c, b)));
    $$(".fig-table", wrap).forEach((b) => (b.onclick = () => { const tb = b.closest("figure").querySelector(".fig-vals"); tb.hidden = !tb.hidden; b.textContent = tb.hidden ? t("show_table") : t("hide_table"); b.setAttribute("aria-expanded", String(!tb.hidden)); }));
    return wrap;
  }
  function figMeta(c) { return (META.figures && META.figures[c.img]) || null; }
  function figTable(fm) {
    if (!fm || !fm.table) return "";
    const tw = (x) => (L() === "tr" && fm.table.trWords && fm.table.trWords[x]) || x;
    return `<table class="tbl fig-vals" hidden><thead><tr>${loc(fm.table.head).map((h) => `<th>${esc(h)}</th>`).join("")}</tr></thead><tbody>${fm.table.rows.map((r) => `<tr>${r.map((x) => `<td>${esc(tw(x))}</td>`).join("")}</tr>`).join("")}</tbody></table>`;
  }
  function figureHTML(c) {
    const fm = figMeta(c);
    const alt = fm && fm.alt ? loc(fm.alt) : `${t("fig_h")}: ${plain(loc(c.q)).slice(0, 180)}`;
    return `<figure class="figure"><div class="fig-img"><img src="assets/img/${esc(c.img)}" alt="${esc(alt)}" loading="lazy"><button class="icon-btn expand fig-expand" aria-label="${esc(t("expand_fig"))}" title="${esc(t("expand_fig"))}"><span class="ico">${ICONS.expand}</span></button></div>
      ${fm && fm.cap ? `<figcaption>${esc(loc(fm.cap))}</figcaption>` : ""}
      ${fm && fm.table ? `<button class="btn small fig-table" aria-expanded="false" style="margin-top:6px">${esc(t("show_table"))}</button>${figTable(fm)}` : ""}</figure>`;
  }
  function expandFigure(c, trigger) {
    const fm = figMeta(c);
    const alt = fm && fm.alt ? loc(fm.alt) : t("fig_h");
    const sc = $("#main").scrollTop;
    openLayer({ title: t("fig_h"), size: "full", body: `<div class="zoom-img"><img src="assets/img/${esc(c.img)}" alt="${esc(alt)}"></div>${fm && fm.cap ? `<p class="muted small" style="margin-top:8px">${esc(loc(fm.cap))}</p>` : ""}${figTable(fm).replace(" hidden", "")}`,
      foot: `<button class="btn" id="zoomBtn">+ / −</button><button class="btn primary" data-close>${esc(t("close"))}</button>`,
      init: (ov) => { $("#zoomBtn", ov).onclick = () => $(".zoom-img", ov).classList.toggle("z2"); },
      onClose: () => { $("#main").scrollTop = sc; if (trigger && document.contains(trigger)) trigger.focus(); } });
  }
  function studyDock(card, shown) {
    const dock = document.createElement("div"); dock.className = "dock"; dock.setAttribute("role", "region"); dock.setAttribute("aria-label", t("study"));
    const inner = document.createElement("div"); inner.className = "dock-inner" + (shown ? " grades" : "");
    if (!shown) {
      const b = document.createElement("button"); b.className = "btn primary big reveal"; b.id = "revealBtn";
      b.innerHTML = `${esc(t("reveal"))} <kbd>Space</kbd>`;
      b.onclick = reveal; inner.appendChild(b);
    } else {
      const st = S.cards[card.id] || SRS.newState();
      const pv = SRS.preview(st, now(), null, card.id);
      const ivs = SRS.fmtAll(pv, L());
      [[1, "again"], [2, "hard"], [3, "good"], [4, "easy"]].forEach(([g, k]) => {
        const b = document.createElement("button"); b.className = "grade"; b.dataset.grade = g;
        const iv = ivs[g];
        b.setAttribute("aria-label", `${t(k)} — ${t("next_due")} ${iv} (${g})`);
        b.innerHTML = `<span class="gl"><kbd>${g}</kbd>${esc(t(k))}</span><span class="gi">${esc(L() === "tr" ? iv + " sonra" : "in " + iv)}</span>`;
        b.onclick = () => grade(g);
        inner.appendChild(b);
      });
    }
    dock.appendChild(inner);
    const meta = document.createElement("div"); meta.className = "dock-meta";
    meta.innerHTML = `<span>${shown ? esc(t("dock_note")) : ""}</span>`;
    if (undoStack.length) { const u = document.createElement("button"); u.className = "btn small ghost"; u.textContent = `${t("undo")} (Ctrl+Z)`; u.onclick = undo; meta.appendChild(u); }
    dock.appendChild(meta);
    return dock;
  }
  function reveal() {
    const ss = S.session; if (!ss || !curCard() || ss.shown) return;
    ss.shown = true; saveSoon();
    render({ keepScroll: true, noScroll: true });
    // focus the answer (not a rating button) so no grade looks pre-selected; 1–4 still work
    const aw = $(".answer-wrap"); if (aw) { aw.setAttribute("tabindex", "-1"); aw.focus({ preventScroll: true }); }
  }
  async function grade(g) {
    if (committing) return; // block rapid duplicate input while the rating commits
    const card = curCard(); if (!card || !S.session.shown) return;
    committing = true;
    $$(".grade").forEach((b) => (b.disabled = true));
    const n = now();
    const { state, undo: u } = C.applyGrade(S, card.id, g, n);
    const extra = { cur: null, shown: false, recall: null };
    if (g === 1) extra.lapsed = Object.assign({}, S.session.lapsed || {}, { [card.id]: 1 });
    if (G.fxq !== false && FXM && window.DDFxQuiz && window.DDFxQuiz.mini) { // a formula question at most every 4th card, each formula once a session
      const asked = S.session.fxAsked || []; const cand = fxFor(card).filter((it) => !asked.includes(it.id)); const since = (S.session.fxSince || 0) + 1;
      if (cand.length && since >= 4) Object.assign(extra, { fxq: cand[0].id, fxSince: 0, fxAsked: asked.concat(cand[0].id) }); else extra.fxSince = since;
    }
    const next = Object.assign({}, state, { session: Object.assign({}, S.session, extra, S.session.goal ? { goal: Object.assign({}, S.session.goal, { done: S.session.goal.done + 1 }) } : {}) });
    try {
      await persist(BOOK.code, next); // one atomic write: card state + event + day counter + cursor
      STATES[BOOK.code] = S = next;
      undoStack.push(u); if (undoStack.length > 100) undoStack.shift();
      pickNext(); saveSoon();
      render({ focusMain: false });
      const rb = $("#revealBtn"); if (rb) rb.focus({ preventScroll: true });
    } catch (e) {
      toast(t("grade_err") + " (" + (e && e.message) + ")", true);
      $$(".grade").forEach((b) => (b.disabled = false));
    } finally { committing = false; }
  }
  async function undo() {
    if (committing) return;
    const u = undoStack.pop(); if (!u) return;
    const back = C.applyUndo(S, u);
    back.session = Object.assign({}, S.session || ensureSession(), u.session || {}, { cur: u.id, shown: false });
    // the undo snapshot (u.session) already holds the short-session count from before this rating
    try { await persist(BOOK.code, back); STATES[BOOK.code] = S = back; go("study"); }
    catch (e) { undoStack.push(u); toast(t("save_err") + " " + e.message, true); }
  }

  // ---------- READ ----------
  function readChapter() { const no = S.learnPos && S.learnPos.ch !== undefined ? S.learnPos.ch : DECK.chapters[0].no; return chOf(DECK, Number(no)) || DECK.chapters[0]; }
  function readCard() { const ch = readChapter(); const i = Math.max(0, Math.min((S.readPos[ch.no] !== undefined ? S.readPos[ch.no] : (S.learnPos.i || 0)), ch.cards.length - 1)); return ch.cards[i]; }
  function setReadPos(ch, i) { S.learnPos.ch = ch.no; S.learnPos.i = i; S.readPos[ch.no] = i; S.learnPos.revealed = false; saveSoon(); }
  function viewRead(main) {
    const col = document.createElement("div"); col.className = "col"; main.appendChild(col);
    const ch = readChapter(); const card = readCard(); const i = card.idx;
    const bar = document.createElement("div"); bar.className = "read-bar";
    bar.innerHTML = `<label class="sr-only" for="chSel">${esc(t("sel_ch"))}</label><select id="chSel">${DECK.chapters.map((c) => `<option value="${c.no}" ${c.no === ch.no ? "selected" : ""}>${esc(chLabel(c.no))} · ${esc(loc(c.title))}</option>`).join("")}</select>
      <label class="row small" style="gap:6px">${esc(t("jump"))} <input type="number" id="jumpIn" class="jump" min="1" max="${ch.cards.length}" value="${i + 1}" aria-label="${esc(t("jump"))}"></label>
      <label class="check small"><input type="checkbox" id="stToggle" ${S.learnPos.test ? "checked" : ""}><span>${esc(t("selftest"))}</span></label>
      <span class="top-sp"></span><button class="btn small" id="studyCh">${esc(t("study_ch"))}</button>`;
    col.appendChild(bar);
    if (fromSearch) { const b = document.createElement("button"); b.className = "btn small"; b.style.marginBottom = "8px"; b.textContent = "← " + t("back_search"); b.onclick = () => go("search", { keepFocus: true }); col.appendChild(b); }
    if (fromFormulas) { const b = document.createElement("button"); b.className = "btn small"; b.style.marginBottom = "8px"; b.textContent = "← " + t("back_formulas"); b.onclick = () => go("formulas"); col.appendChild(b); }
    if (fromConcept) { const k = fromConcept; const b = document.createElement("button"); b.className = "btn small c-back"; b.style.marginBottom = "8px"; b.textContent = "← " + t("c_back_to") + ": " + conceptName(k); b.onclick = () => { UI.concept = k; saveUI(); go("concepts"); }; col.appendChild(b); }
    if (fromXref) { const bk = BOOKS.find((x) => x.code === fromXref.code); const back = fromXref; const b = document.createElement("button"); b.className = "btn small xref-back"; b.style.marginBottom = "8px"; b.textContent = "← " + t("xref_back") + " " + (bk ? bk.short : back.code); b.onclick = () => openXref(back.code, back.id, null); col.appendChild(b); }
    const hidden = S.learnPos.test && !S.learnPos.revealed;
    if (S.learnPos.test) { const bn = document.createElement("div"); bn.className = "banner"; bn.style.setProperty("--c", "var(--note)"); bn.textContent = t("selftest_on"); col.appendChild(bn); }
    const art = document.createElement("article"); art.className = "card" + (S.learnPos.test ? " selftest" : "");
    art.innerHTML = cardHead(card) + `<div class="question">${loc(card.q)}</div>`;
    if (!hidden) art.appendChild(answerBlock(card, { ai: true }));
    col.appendChild(art);
    const nav = document.createElement("div"); nav.className = "read-nav";
    nav.innerHTML = `<button class="btn" id="prevBtn" ${i === 0 ? "disabled" : ""}>← ${esc(t("prev"))}</button><span class="muted tnum" aria-live="polite">${esc(t("position", { i: nf(i + 1), n: nf(ch.cards.length) }))}</span>
      ${S.learnPos.test ? `<button class="btn" id="revealNg">${esc(hidden ? t("reveal_ng") : t("hide"))}</button>` : ""}<button class="btn primary" id="nextBtn" ${i >= ch.cards.length - 1 ? "disabled" : ""}>${esc(t("next"))} →</button>`;
    col.appendChild(nav);
    $("#chSel", bar).onchange = (e) => { const c2 = chOf(DECK, Number(e.target.value)); setReadPos(c2, S.readPos[c2.no] || 0); render({ keepFocus: true }); };
    $("#jumpIn", bar).onchange = (e) => { const v = Math.max(1, Math.min(ch.cards.length, parseInt(e.target.value || "1", 10))); setReadPos(ch, v - 1); render({ keepFocus: true }); };
    $("#stToggle", bar).onchange = (e) => { S.learnPos.test = e.target.checked; S.learnPos.revealed = false; saveSoon(); render({ keepFocus: true }); };
    $("#studyCh", bar).onclick = async () => {
      const ok = await confirmDialog(t("study_ch_q", { c: chLabel(ch.no) }), t("study_ch_p"), t("study_ok"));
      if (!ok) return;
      const ss = ensureSession(); ss.scopeOverride = [ch.no]; ss.cur = null; ss.shown = false; saveSoon(); go("study");
    };
    $("#prevBtn", nav).onclick = () => readStep(-1);
    $("#nextBtn", nav).onclick = () => readStep(1);
    if ($("#revealNg", nav)) $("#revealNg", nav).onclick = () => { S.learnPos.revealed = !S.learnPos.revealed; saveSoon(); render({ keepScroll: true, keepFocus: true }); };
    math(art);
    if (AI && !hidden) AI.mount(art);
  }
  function readStep(d) {
    const ch = readChapter(); const i = readCard().idx + d;
    if (i < 0 || i >= ch.cards.length) return;
    setReadPos(ch, i); render({ keepFocus: true });
  }

  // ---------- SEARCH ----------
  const FOLD = { "ı": "i", "İ": "i", "ş": "s", "Ş": "s", "ğ": "g", "Ğ": "g", "ü": "u", "Ü": "u", "ö": "o", "Ö": "o", "ç": "c", "Ç": "c", "â": "a", "î": "i", "û": "u" };
  const ALIASES = [["σ", "sigma"], ["δ", "delta"], ["δ", "Δ"], ["γ", "gamma"], ["γ", "Γ"], ["ν", "vega"], ["θ", "theta"], ["ρ", "rho"], ["λ", "lambda"], ["μ", "mu"], ["κ", "kappa"], ["α", "alpha"], ["β", "beta"], ["π", "pi"], ["φ", "phi"], ["ξ", "xi"],
    ["\\sigma", "sigma"], ["\\delta", "delta"], ["\\gamma", "gamma"], ["\\theta", "theta"], ["\\lambda", "lambda"], ["\\kappa", "kappa"], ["\\alpha", "alpha"], ["\\mu", "mu"], ["\\rho", "rho"],
    ["put-call", "put call"], ["putcall", "put call"], ["libor", "libor"], ["fra", "fra"], ["cds", "cds"], ["irs", "interest rate swap"], ["vol", "volatility"], ["volatilite", "volatility"], ["opsiyon", "option"], ["vadeli", "forward"], ["takas", "settlement"], ["faiz", "rate"], ["tahvil", "bond"]];
  const fold = (s) => String(s || "").replace(/[ıİşŞğĞüÜöÖçÇâîû]/g, (c) => FOLD[c]).toLowerCase();
  const searchIndex = {};
  function indexBook(code) {
    if (searchIndex[code]) return searchIndex[code];
    const b = BOOKS.find((x) => x.code === code); const deck = DECKS[code];
    searchIndex[code] = deck.all.map((c) => {
      const ch = chOf(deck, c.ch);
      const deep = c.d ? fold(plain(JSON.stringify(c.d).replace(/\\\\/g, "\\"))) : "";
      return { c, book: b, f: { q: fold(plain((c.q.tr || "") + " " + (c.q.en || ""))), a: fold(plain((c.a.tr || "") + " " + (c.a.en || ""))), d: deep, n: fold(plain(((c.ex && c.ex.tr) || "") + " " + ((c.ex && c.ex.en) || ""))),
        c: fold((ch ? (ch.title.tr || "") + " " + (ch.title.en || "") : "") + " chapter bölüm " + c.ch), t: fold((b.data.types[c.t].tr || "") + " " + (b.data.types[c.t].en || "")), s: fold(((c.src && c.src.tr) || "") + " " + ((c.src && c.src.en) || "")) } };
    });
    return searchIndex[code];
  }
  function expandQuery(q) {
    const f = fold(q.trim());
    const alts = new Set([f]);
    ALIASES.forEach(([a, b]) => { const fa = fold(a), fb = fold(b); if (f.includes(fa)) alts.add(f.split(fa).join(fb)); if (f.includes(fb)) alts.add(f.split(fb).join(fa)); });
    return Array.from(alts).filter((x) => x.length >= 2 || /[\u0370-\u03ff]/.test(x));
  }
  function snippet(html, q) {
    const p = plain(html); const fp = fold(p); let i = -1; let len = 0;
    for (const a of q) { const j = fp.indexOf(a); if (j >= 0 && (i < 0 || j < i)) { i = j; len = a.length; } }
    if (i < 0) return esc(p.slice(0, 160)) + (p.length > 160 ? "…" : "");
    const s = Math.max(0, i - 60), e = Math.min(p.length, i + len + 90);
    return (s ? "…" : "") + esc(p.slice(s, i)) + "<mark>" + esc(p.slice(i, i + len)) + "</mark>" + esc(p.slice(i + len, e)) + (e < p.length ? "…" : "");
  }
  let searchTimer = null; let kbIdx = -1;
  function viewSearch(main) {
    const st = UI.search;
    const col = document.createElement("div"); col.className = "col"; main.appendChild(col);
    col.innerHTML = `<h1 class="sr-only">${esc(t("search"))}</h1>
      <div class="search-bar" role="search"><input type="search" id="sq" value="${esc(st.q)}" placeholder="${esc(t("s_ph"))}" aria-label="${esc(t("search"))}" autocomplete="off">
        <div class="seg" role="group" aria-label="${esc(t("st_scope"))}"><button data-sc="book" aria-pressed="${st.scope === "book"}">${esc(t("s_this"))}</button><button data-sc="all" aria-pressed="${st.scope === "all"}">${esc(t("s_all"))}</button></div></div>
      <div class="filters">
        <label class="sr-only" for="sfCh">${esc(t("chapter"))}</label><select id="sfCh" ${st.scope === "all" ? "disabled" : ""}><option value="">${esc(t("s_any_ch"))}</option>${DECK.chapters.map((c) => `<option value="${c.no}" ${String(st.ch) === String(c.no) ? "selected" : ""}>${esc(chLabel(c.no))} · ${esc(loc(c.title)).slice(0, 50)}</option>`).join("")}</select>
        <label class="sr-only" for="sfType">${esc(t("card_types"))}</label><select id="sfType"><option value="">${esc(t("s_any_type"))}</option>${Object.keys(META.types || BOOK.data.types).map((k) => `<option value="${k}" ${st.type === k ? "selected" : ""}>${esc(typeLabel(k))}</option>`).join("")}</select>
        <label class="check"><input type="checkbox" id="sfFig" ${st.fig ? "checked" : ""}><span>${esc(t("s_fig"))}</span></label>
        <label class="check"><input type="checkbox" id="sfNote" ${st.note ? "checked" : ""}><span>${esc(t("s_note"))}</span></label>
      </div>
      <div class="muted small" id="sCount" aria-live="polite"></div><div class="results" id="sRes" role="listbox" aria-label="${esc(t("search"))}"></div>`;
    const inp = $("#sq", col);
    const run = () => {
      const res = $("#sRes", col); const cnt = $("#sCount", col);
      const q = st.q.trim(); kbIdx = -1;
      if (q.length < 2 && !/[\u0370-\u03ff]/.test(q)) { res.innerHTML = ""; cnt.textContent = t("s_empty"); return; }
      const alts = expandQuery(q);
      const codes = st.scope === "all" ? BOOKS.map((b) => b.code) : [BOOK.code];
      const hits = [];
      for (const code of codes) for (const it of indexBook(code)) {
        const c = it.c;
        if (st.scope !== "all" && st.ch !== "" && String(c.ch) !== String(st.ch)) continue;
        if (st.type && c.t !== st.type) continue;
        if (st.fig && !c.img) continue;
        if (st.note && !(c.ex && (c.ex.tr || c.ex.en))) continue;
        const where = Object.keys(it.f).filter((k) => alts.some((a) => it.f[k].includes(a)));
        if (where.length) hits.push({ it, where, score: (where.includes("q") ? 4 : 0) + (where.includes("a") ? 2 : 0) + where.length });
      }
      hits.sort((a, b) => b.score - a.score || (a.it.book === BOOK ? -1 : 0) || a.it.c.ord - b.it.c.ord);
      cnt.textContent = t("s_results", { n: nf(hits.length) }) + (hits.length > 120 ? " · " + t("s_more", { n: 120 }) : "");
      if (!hits.length) { res.innerHTML = `<p class="muted">${esc(t("s_none"))}</p>`; return; }
      const wName = { q: t("m_q"), a: t("m_a"), d: t("m_d"), n: t("m_n"), c: t("m_c"), t: t("m_t"), s: t("m_s") };
      res.innerHTML = hits.slice(0, 120).map((h, j) => {
        const c = h.it.c, b = h.it.book, deck = DECKS[b.code];
        const showSnip = h.where.includes("a") ? snippet(loc(c.a), alts) : h.where.includes("n") ? snippet(loc(c.ex), alts) : h.where.includes("d") ? snippet(JSON.stringify(c.d[L()] || c.d.tr || {}).replace(/[{}"\[\]]/g, " "), alts) : "";
        return `<button class="result" role="option" data-i="${j}" data-book="${b.code}" data-id="${esc(c.id)}">
          <div class="rh">${typeTag(c.t, b)}${st.scope === "all" ? `<span>${esc(b.meta.title)}</span>` : ""}<span>${esc(chLabel(c.ch, deck))} · ${esc(loc(c.src))}</span><span>· ${esc(t("s_in"))}: ${h.where.map((w) => esc(wName[w])).join(", ")}</span></div>
          <div class="rq">${h.where.includes("q") ? snippet(loc(c.q), alts) : esc(plain(loc(c.q)).slice(0, 220))}</div>${showSnip ? `<div class="rs">${showSnip}</div>` : ""}</button>`;
      }).join("");
      $$(".result", res).forEach((r) => (r.onclick = () => openResult(r.dataset.book, r.dataset.id)));
    };
    inp.oninput = () => { st.q = inp.value; saveUI(); clearTimeout(searchTimer); searchTimer = setTimeout(run, 160); };
    inp.onkeydown = (e) => {
      const rs = $$(".result", col);
      if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); if (!rs.length) return; kbIdx = Math.max(0, Math.min(rs.length - 1, kbIdx + (e.key === "ArrowDown" ? 1 : -1))); rs.forEach((x, j) => { x.classList.toggle("kb", j === kbIdx); x.setAttribute("aria-selected", String(j === kbIdx)); }); rs[kbIdx].scrollIntoView({ block: "nearest" }); }
      if (e.key === "Enter" && kbIdx >= 0 && rs[kbIdx]) { e.preventDefault(); rs[kbIdx].click(); }
    };
    $$("[data-sc]", col).forEach((b) => (b.onclick = () => { st.scope = b.dataset.sc; saveUI(); render({ keepFocus: true }); }));
    $("#sfCh", col).onchange = (e) => { st.ch = e.target.value; saveUI(); run(); };
    $("#sfType", col).onchange = (e) => { st.type = e.target.value; saveUI(); run(); };
    $("#sfFig", col).onchange = (e) => { st.fig = e.target.checked; saveUI(); run(); };
    $("#sfNote", col).onchange = (e) => { st.note = e.target.checked; saveUI(); run(); };
    run();
    requestAnimationFrame(() => { main.scrollTop = st.scroll || 0; if (!st.fromResult) inp.focus(); st.fromResult = false; });
    main.onscroll = () => { if (route === "search") st.scroll = main.scrollTop; };
  }
  async function openResult(code, id) {
    UI.search.fromResult = true; saveUI();
    if (code !== BOOK.code) await switchBook(code);
    const c = DECK.byId[id]; if (!c) return;
    const ch = chOf(DECK, c.ch);
    S.learnPos.test = false; setReadPos(ch, c.idx);
    go("read", { fromSearch: true });
  }

  // ---------- DIRTY FORMULAS (fx.js) ----------
  function viewFormulas(main) { if (FXM) FXM.view(main); }
  // open a source card from a formula: switch book if needed, show it in Read, keep a way back
  async function openCardFromFormula(code, id) {
    if (!KNOWN[code] || !KNOWN[code].has(id)) return;
    if (code !== BOOK.code) await switchBook(code);
    if (BOOK.code !== code) return;
    const c = DECK.byId[id]; if (!c) return;
    const ch = chOf(DECK, c.ch);
    S.learnPos.test = false; setReadPos(ch, c.idx);
    go("read", { fromFormulas: true });
  }

  // ---------- STATS ----------
  let statsScope = "book"; let statsTable = false;
  function viewStats(main) {
    const col = document.createElement("div"); col.className = "col wide"; main.appendChild(col);
    const n = now(); const eod = SRS.endOfDay(n); const sod = SRS.startOfDay(n);
    const codes = statsScope === "all" ? BOOKS.map((b) => b.code) : [BOOK.code];
    let neu = 0, learn = 0, revDue = 0, revLater = 0, mature = 0, total = 0;
    const fc = new Array(7).fill(0); const evs = new Array(14).fill(0); const dist = Array.from({ length: 14 }, () => new Set());
    const keys14 = []; for (let d = 13; d >= 0; d--) keys14.push(SRS.dayKey(SRS.dueAfterDays(n, -d)));
    let recent = 0, recentOk = 0;
    codes.forEach((code) => {
      const st = bookState(code); const deck = DECKS[code]; const act = C.activeFn(st);
      (deck.pool || deck.all).filter(act).forEach((c) => {
        total++; const s = st.cards[c.id]; const cls = SRS.classify(s);
        if (cls === "new") neu++;
        else if (cls === "learning") learn++;
        else { if (s.due <= eod) revDue++; else revLater++; if (s.ivl >= 21) mature++; }
        if (cls !== "new") for (let d = 0; d < 7; d++) { const lo = d === 0 ? -Infinity : SRS.dueAfterDays(n, d), hi = SRS.dueAfterDays(n, d + 1); if (s.due >= lo && s.due < hi) { fc[d]++; break; } }
      });
      st.log.forEach((e) => {
        const k = SRS.dayKey(e.t); const j = keys14.indexOf(k);
        if (j >= 0) { evs[j]++; dist[j].add(code + ":" + e.id); }
        if (e.t > n - 30 * SRS.DAY && e.k === "review") { recent++; if (e.g > 1) recentOk++; }
      });
    });
    // recall rate on scheduled reviews in the last 30 days, with its sample size; below 20 reviews it is not shown (audit A-11)
    const ret = recent >= 20 ? Math.round((100 * recentOk) / recent) + "%" : "—";
    const retSub = recent >= 20 ? t("st_ret_n", { ok: nf(recentOk), n: nf(recent) }) : t("st_ret_few", { n: nf(recent) });
    const head = document.createElement("section"); head.className = "panel";
    head.innerHTML = `<div class="row between"><h1 style="margin:0">${esc(t("stats"))}</h1><div class="seg" role="group" aria-label="${esc(t("st_scope"))}"><button data-ss="book" aria-pressed="${statsScope === "book"}">${esc(t("st_book"))}</button><button data-ss="all" aria-pressed="${statsScope === "all"}">${esc(t("st_all"))}</button></div></div>
      <p class="muted small" style="margin:6px 0 0">${esc(statsScope === "all" ? t("st_all") + " · " + nf(BOOKS.length) : BOOK.meta.title)} · ${nf(total)} ${esc(t("cards"))}</p>
      <div class="counts" style="grid-template-columns:repeat(auto-fit,minmax(140px,1fr))">${countBox("st_new", neu, "st-new", "")}${countBox("st_learn", learn, "st-learn", "")}${countBox("st_rev_due", revDue, "st-rev", "")}${countBox("st_rev_later", revLater, "st-rev", "")}${countBox("st_mature", mature, "", "")}
        <div class="count"><div class="v">${esc(ret)}</div><div class="l">${esc(t("st_ret"))}</div><div class="l small muted">${esc(retSub)}</div></div></div>`;
    col.appendChild(head);
    $$("[data-ss]", head).forEach((b) => (b.onclick = () => { statsScope = b.dataset.ss; render({ keepFocus: true }); }));
    const ch = document.createElement("section"); ch.className = "panel";
    const fcLab = fc.map((_, i) => (i === 0 ? (L() === "tr" ? "bugün" : "today") : "+" + i));
    const evLab = keys14.map((k, i) => (i === 13 ? (L() === "tr" ? "bugün" : "today") : "−" + (13 - i)));
    const chart = (arr, labels, cls) => { const mx = Math.max(1, ...arr); return `<div class="chart" aria-hidden="true">${arr.map((v, i) => `<div class="bc"><div class="bv">${v}</div><div class="b ${cls}" style="height:${((100 * v) / mx).toFixed(0)}%"></div><div class="bl">${labels[i]}</div></div>`).join("")}</div>`; };
    const table = (cols, rows) => `<table class="tbl"><thead><tr>${cols.map((c, i) => `<th class="${i ? "n" : ""}">${esc(c)}</th>`).join("")}</tr></thead><tbody>${rows.map((r) => `<tr>${r.map((x, i) => `<td class="${i ? "n" : ""}">${esc(x)}</td>`).join("")}</tr>`).join("")}</tbody></table>`;
    ch.innerHTML = `<div class="row between"><span></span><button class="btn small" id="stTbl" aria-pressed="${statsTable}">${esc(statsTable ? t("st_chart") : t("st_table"))}</button></div>
      <div class="grid2"><div><h2>${esc(t("st_7"))}</h2>${statsTable ? "" : chart(fc, fcLab, "sched")}${table([t("day"), t("count")], fc.map((v, i) => [fcLab[i], nf(v)])).replace("<table", statsTable ? "<table" : '<table class="sr-only"')}</div>
      <div><h2>${esc(t("st_14"))}</h2>${statsTable ? "" : chart(evs, evLab, "actual")}${table([t("day"), t("st_events"), t("st_distinct")], evs.map((v, i) => [evLab[i] + " (" + keys14[i] + ")", nf(v), nf(dist[i].size)])).replace("<table", statsTable ? "<table" : '<table class="sr-only"')}
      <p class="muted small">${esc(t("st_events"))}: ${nf(evs.reduce((a, b) => a + b, 0))} · ${esc(t("st_distinct"))}: ${nf(new Set(dist.flatMap((s) => Array.from(s))).size)}</p></div></div>`;
    col.appendChild(ch);
    $("#stTbl", ch).onclick = () => { statsTable = !statsTable; render({ keepScroll: true, keepFocus: true }); };
    if (statsScope === "book") {
      const tb = document.createElement("section"); tb.className = "panel";
      const rows = DECK.chapters.map((c) => {
        let nn = 0, l = 0, d = 0, seen = 0;
        c.cards.forEach((x) => { const s = S.cards[x.id]; const cls = SRS.classify(s); if (cls === "new") nn++; else { seen++; if (cls === "learning") l++; if (s.due <= eod) d++; } });
        return `<tr><td>${esc(chLabel(c.no))}</td><td>${esc(loc(c.title))}</td><td class="n">${nf(c.cards.length)}</td><td class="n">${nf(nn)}</td><td class="n">${nf(l)}</td><td class="n">${nf(d)}</td><td style="min-width:110px"><div class="progress" role="progressbar" aria-valuemin="0" aria-valuemax="${c.cards.length}" aria-valuenow="${seen}" aria-label="${esc(t("st_prog"))}"><span style="width:${((100 * seen) / c.cards.length).toFixed(0)}%"></span></div><span class="muted small">${nf(seen)}/${nf(c.cards.length)}</span></td></tr>`;
      }).join("");
      tb.innerHTML = `<h2>${esc(t("st_ch"))}</h2><div style="overflow-x:auto"><table class="tbl"><thead><tr><th>${esc(t("chapter"))}</th><th></th><th class="n">${esc(t("st_total"))}</th><th class="n">${esc(t("st_new"))}</th><th class="n">${esc(t("st_learn"))}</th><th class="n">${esc(t("st_due"))}</th><th>${esc(t("st_prog"))}</th></tr></thead><tbody>${rows}</tbody></table></div>`;
      col.appendChild(tb);
    }
    const defs = document.createElement("section"); defs.className = "panel flat";
    defs.innerHTML = `<h2>${esc(t("st_defs"))}</h2><dl class="defs"><dt>${esc(t("st_new"))}</dt><dd>${esc(t("def_new"))}</dd><dt>${esc(t("st_learn"))}</dt><dd>${esc(t("def_learn"))}</dd><dt>${esc(t("remain_rev"))}</dt><dd>${esc(t("def_rev"))}</dd><dt>${esc(t("st_mature"))}</dt><dd>${esc(t("def_mature"))}</dd><dt>${esc(t("day"))}</dt><dd>${esc(t("def_day"))}</dd></dl>`;
    col.appendChild(defs);
  }

  // ---------- METHOD ----------
  function viewMethod(main) {
    const col = document.createElement("div"); col.className = "col prose"; main.appendChild(col);
    const tr = L() === "tr";
    const d0 = 1765530000000; // fixed example time for illustrative intervals
    const pvNew = SRS.preview(SRS.newState(), d0, null, "example");
    const revEx = { type: "review", step: 0, due: d0, ivl: 10, ease: 2.5, reps: 4, lapses: 0, last: d0 - 10 * SRS.DAY };
    const pvRev = SRS.preview(revEx, d0, null, "example");
    const f = (ms) => SRS.fmt(ms, L());
    const ex = [["pfe", "c05-017"], ["pfe", "c05-018"], ["pfe", "c05-033"], ["pfe", "c05-054"]].filter(([b, id]) => DECKS[b] && DECKS[b].byId[id]);
    const exLinks = ex.map(([b, id], i) => { const c = DECKS[b].byId[id]; return `<li><b>${i + 1}. ${esc(typeLabel(c.t, BOOKS.find((x) => x.code === b)))}</b> — ${esc(plain(loc(c.q)).slice(0, 140))} <button class="btn small" data-open="${b}|${id}">${esc(tr ? "Kartı aç" : "Open card")}</button></li>`; }).join("");
    col.innerHTML = tr ? `
      <section class="panel"><h1>Yöntem</h1>
      <p><b>Kısaca:</b> Her gün 15–25 dakika. Bugün'den çalışmaya başla, cevabı açmadan önce hatırla (sesli ya da kâğıda), sonra karşılaştır ve dürüstçe değerlendir. Uygulama her kartı tam unutmak üzereyken geri getirir.</p>
      <p class="row"><button class="btn primary" id="tourBtn">${esc(t("tour"))}</button></p></section>
      <section class="panel"><h2>Günlük rutin (15–25 dk)</h2><ol><li>Kitapta bir bölüm oku; sonra <b>Oku</b>'da kartları geç (istersen kendini test et — takvim değişmez).</li><li><b>Bugün › Çalışmaya başla</b>. Boşluk'a basmadan önce cevabı kur.</li><li>Değerlendir: 1 Tekrar, 2 Zor, 3 İyi, 4 Kolay. Ctrl+Z son değerlendirmeyi geri alır.</li><li>Uygulama kartlarını haftada bir yazılı yap.</li></ol></section>
      <section class="panel"><h2>Aralıklı tekrar — gerçek kurallar</h2><p>Yeni kart: Tekrar <b>${f(pvNew[1])}</b> · Zor <b>${f(pvNew[2])}</b> · İyi <b>${f(pvNew[3])}</b> (ikinci adım) · Kolay <b>${f(pvNew[4])}</b>. İkinci adımda İyi kartı mezun eder: ertesi gün 04:00. Unutulan tekrar kartı 10 dakikada döner ve aralığı yarıya iner.</p>
      <p>Örnek: 10 günlük aralıktaki bir tekrar kartında Tekrar <b>${f(pvRev[1])}</b> · Zor <b>${f(pvRev[2])}</b> · İyi <b>${f(pvRev[3])}</b> · Kolay <b>${f(pvRev[4])}</b>. Düğmelerdeki süreler, kaydedilen sürelerin aynısıdır. Çalışma günü 04:00'te döner.</p>
      <p><b>Hangisini seçmeli?</b> Tekrar: hatırlayamadın ya da önemli bir hata yaptın (bir başarısızlık değil, sadece bir planlama tercihi). Zor: zorlanarak, eksik hatırladın. İyi: doğru ve makul sürede. Kolay: anında ve eksiksiz.</p></section>
      <section class="panel"><h2>Aktif hatırlama</h2><p>Cevabı açmadan önce kafanda ya da kâğıtta yeniden kur. Tanımaya değil, üretmeye çalış; formülü yaz, diyagramı çiz.</p></section>
      <section class="panel"><h2>Karıştırma (interleaving)</h2><p>Tüm bölümler seçiliyken yeni kartlar kitabın tamamından karışık gelir. Bu, sorunun hangi aracı gerektirdiğini tanımaya zorlar. Belirli bir bölüme odaklanmak için Oku › Bu bölümü çalış.</p></section>
      <section class="panel"><h2>Diyagram pratiği</h2><p>Kör diyagram kartlarında önce nakit akışını ya da payoff'u çiz: yukarı ok = giriş (+), aşağı ok = çıkış (−), kimin bakış açısından olduğunu yaz. Karalama alanı çevrimdışıdır, kaydedilmez ve notu etkilemez.</p></section>
      <section class="panel"><h2>Türetmeler ve varyasyonlar</h2><p>Formülü türet kartlarında ilk prensiplerden kur; varyasyonlarda bir girdiyi değiştirip sonucu yeniden türet. Hatırlamak yetmez: yeniden kurabilmelisin.</p>
      <h3>Örnek zincir: atomik kart → diyagram → türetme → varyasyon</h3><ol class="steps-ex">${exLinks}</ol></section>`
      : `
      <section class="panel"><h1>Method</h1>
      <p><b>In short:</b> 15–25 minutes a day. Start from Today, recall the answer before revealing it (aloud or on paper), compare, and rate honestly. The app brings each card back just before you would forget it.</p>
      <p class="row"><button class="btn primary" id="tourBtn">${esc(t("tour"))}</button></p></section>
      <section class="panel"><h2>Daily routine (15–25 min)</h2><ol><li>Read a chapter in the book; then step through its cards in <b>Read</b> (self-test if you like — the schedule doesn't change).</li><li><b>Today › Start Study</b>. Build the answer before pressing Space.</li><li>Rate: 1 Again, 2 Hard, 3 Good, 4 Easy. Ctrl+Z undoes the last rating.</li><li>Do the Application cards in writing once a week.</li></ol></section>
      <section class="panel"><h2>Spaced repetition — the actual rules</h2><p>New card: Again <b>${f(pvNew[1])}</b> · Hard <b>${f(pvNew[2])}</b> · Good <b>${f(pvNew[3])}</b> (second step) · Easy <b>${f(pvNew[4])}</b>. Good on the second step graduates the card: due at 04:00 the next day. A forgotten review card returns in 10 minutes and its interval is halved.</p>
      <p>Example: a review card with a 10-day interval — Again <b>${f(pvRev[1])}</b> · Hard <b>${f(pvRev[2])}</b> · Good <b>${f(pvRev[3])}</b> · Easy <b>${f(pvRev[4])}</b>. The intervals on the buttons are exactly what gets saved. The study day rolls over at 04:00.</p>
      <p><b>Which to choose?</b> Again: you couldn't recall it or made a material error (a scheduling choice, not a failure). Hard: recalled with effort or partly. Good: correct in reasonable time. Easy: instant and complete.</p></section>
      <section class="panel"><h2>Active recall</h2><p>Rebuild the answer in your head or on paper before revealing it. Aim to produce, not to recognise: write the formula, draw the diagram.</p></section>
      <section class="panel"><h2>Interleaving</h2><p>With all chapters selected, new cards come mixed from the whole book. That trains you to recognise which tool a problem needs. To focus on one chapter use Read › Study this chapter.</p></section>
      <section class="panel"><h2>Diagram practice</h2><p>On Blind Diagram cards draw the cash flows or payoff first: up arrow = receipt (+), down arrow = payment (−), and note whose perspective it is. The scratchpad works offline, isn't saved and doesn't affect the rating.</p></section>
      <section class="panel"><h2>Derivations and variations</h2><p>On Derive the Formula cards rebuild from first principles; on Variations change one input and re-derive. Remembering isn't enough: you should be able to rebuild it.</p>
      <h3>Worked chain: atomic card → diagram → derivation → variation</h3><ol class="steps-ex">${exLinks}</ol></section>`;
    $("#tourBtn", col).onclick = () => startTour(0);
    $$("[data-open]", col).forEach((b) => (b.onclick = () => { const [code, id] = b.dataset.open.split("|"); openResult(code, id); }));
    math(col);
  }

  // ---------- tour ----------
  function maybeTourHint(col) {
    if (G.tourSeen) return;
    const b = document.createElement("div"); b.className = "banner"; b.style.setProperty("--c", "var(--primary)");
    b.innerHTML = `<div class="row between"><span>${esc(t("tour_hi"))}</span><span class="row"><button class="btn small primary" id="tourGo">${esc(t("tour"))}</button><button class="btn small" id="tourNo">${esc(t("tour_skip"))}</button></span></div>`;
    col.appendChild(b);
    $("#tourGo", b).onclick = () => { G.tourSeen = true; saveG(); startTour(0); };
    $("#tourNo", b).onclick = () => { G.tourSeen = true; saveG(); b.remove(); };
  }
  function startTour(i) {
    const steps = [["today", "tour1"], ["study", "tour2"], ["read", "tour3"], ["search", "tour4"]];
    if (i >= steps.length) return;
    go(steps[i][0]);
    const last = i === steps.length - 1;
    openLayer({ title: `${t("tour")} ${i + 1}/${steps.length}`, size: "narrow", cls: "", body: `<p>${esc(t(steps[i][1]))}</p>`,
      foot: `<button class="btn" data-close>${esc(t("tour_skip"))}</button><button class="btn primary" data-next autofocus>${esc(last ? t("tour_done") : t("tour_next"))}</button>`,
      init: (ov, layer) => { $("[data-next]", ov).onclick = () => { layer.close(); if (!last) startTour(i + 1); }; } });
  }

  // ---------- SETTINGS ----------
  let setTab = "general";
  function viewSettings(main) {
    const col = document.createElement("div"); col.className = "col"; main.appendChild(col);
    const TABS = ["general", "display", "study", "data", "ai", "keys", "about"];
    col.innerHTML = `<h1>${esc(t("settings"))}</h1><div class="tabs" role="tablist">${TABS.map((k) => `<button class="tab" role="tab" id="tab-${k}" aria-selected="${setTab === k}" aria-controls="tp" tabindex="${setTab === k ? 0 : -1}" data-tab="${k}">${esc(t("set_" + k))}</button>`).join("")}</div><section class="panel" id="tp" role="tabpanel" aria-labelledby="tab-${setTab}"></section>`;
    $$("[data-tab]", col).forEach((b) => (b.onclick = () => { setTab = b.dataset.tab; render({ keepFocus: true }); }));
    $(".tabs", col).onkeydown = (e) => { if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return; const i = TABS.indexOf(setTab) + (e.key === "ArrowRight" ? 1 : -1); setTab = TABS[(i + TABS.length) % TABS.length]; render(); $("#tab-" + setTab).focus(); };
    const tp = $("#tp", col);
    if (setTab === "general") {
      tp.innerHTML = `<div class="field"><span>${esc(t("lang"))}</span><div class="seg" role="group"><button data-lang="tr" aria-pressed="${L() === "tr"}">Türkçe</button><button data-lang="en" aria-pressed="${L() === "en"}">English</button></div></div>
        <div class="field"><span>${esc(t("library"))}</span><span><button class="btn" id="libBtn">${esc(BOOK.meta.title)}</button></span></div>`;
      $("#libBtn", tp).onclick = openLibrary;
    } else if (setTab === "display") {
      tp.innerHTML = `<div class="field"><span>${esc(t("theme"))}</span><div class="seg" role="group">${["tradermath", "system", "dark", "light", "contrast"].map((k) => `<button data-theme-set="${k}" aria-pressed="${G.theme === k}">${esc(t("th_" + k))}</button>`).join("")}</div></div>
        <div class="field"><span>${esc(t("zoom"))}</span><div class="zoom-set"><button class="btn small" id="zSetOut" aria-label="${esc(t("zoom_out"))}">−</button><input type="range" id="zSet" min="50" max="200" step="5" value="${G.zoom || 100}" aria-label="${esc(t("zoom"))}"><button class="btn small" id="zSetIn" aria-label="${esc(t("zoom_in"))}">+</button><b id="zSetV">${G.zoom || 100}%</b><button class="btn small ghost" id="zSetR">${esc(t("zoom_reset"))}</button></div></div>
        <p class="hint small">${esc(t("zoom_hint"))}</p>
        <div class="field"><span>${esc(t("font"))}</span><div class="seg" role="group">${[100, 112, 125, 140].map((k) => `<button data-font="${k}" aria-pressed="${G.fontScale === k}">${k}%</button>`).join("")}</div></div>
        <div class="field"><span>${esc(t("motion"))}</span><div class="seg" role="group"><button data-motion="system" aria-pressed="${G.motion !== "reduce"}">${esc(t("motion_sys"))}</button><button data-motion="reduce" aria-pressed="${G.motion === "reduce"}">${esc(t("motion_red"))}</button></div></div>
        <label class="check"><input type="checkbox" id="cdChk" ${G.countdown !== false ? "checked" : ""}><span>${esc(t("countdown_lbl"))}</span></label>
        <label class="check"><input type="checkbox" id="diagChk" ${G.diagDark !== false ? "checked" : ""}><span>${esc(t("diag_dark"))}</span></label>
        <label class="check"><input type="checkbox" id="railChk" ${G.rail ? "checked" : ""}><span>${esc(t("rail"))}</span></label>`;
      $$("[data-theme-set]", tp).forEach((b) => (b.onclick = () => { G.theme = b.dataset.themeSet; saveG(); render({ keepFocus: true, keepScroll: true }); }));
      const zs = $("#zSet", tp); const zv = () => { zs.value = G.zoom || 100; $("#zSetV", tp).textContent = (G.zoom || 100) + "%"; };
      zs.oninput = () => { setZoom(Number(zs.value), true); $("#zSetV", tp).textContent = zs.value + "%"; };
      $("#zSetOut", tp).onclick = () => { zoomStep(-1); zv(); }; $("#zSetIn", tp).onclick = () => { zoomStep(1); zv(); }; $("#zSetR", tp).onclick = () => { setZoom(100); zv(); };
      $$("[data-font]", tp).forEach((b) => (b.onclick = () => { G.fontScale = Number(b.dataset.font); saveG(); render({ keepFocus: true, keepScroll: true }); }));
      $$("[data-motion]", tp).forEach((b) => (b.onclick = () => { G.motion = b.dataset.motion; saveG(); render({ keepFocus: true, keepScroll: true }); }));
      $("#diagChk", tp).onchange = (e) => { G.diagDark = e.target.checked; saveG(); applyDisplay(); };
      $("#cdChk", tp).onchange = (e) => { G.countdown = e.target.checked; saveG(); };
      $("#railChk", tp).onchange = (e) => { G.rail = e.target.checked; saveG(); render({ keepFocus: true }); };
    } else if (setTab === "study") {
      tp.innerHTML = `<p class="hint">${esc(t("book_note", { b: BOOK.meta.title }))}</p>
        <div class="field"><label for="sNew">${esc(t("new_per_day"))}</label><input id="sNew" type="number" min="0" max="500" value="${S.settings.newPerDay}"></div>
        <div class="field"><label for="sRev">${esc(t("max_rev"))}</label><input id="sRev" type="number" min="0" max="5000" value="${S.settings.maxReviews}"></div>
        <label class="check"><input type="checkbox" id="sInt" ${S.settings.interleave ? "checked" : ""}><span>${esc(t("interleave"))}</span></label>
        <label class="check"><input type="checkbox" id="sSplit" ${S.settings.split !== false ? "checked" : ""}><span>${esc(t("split_lbl"))}</span></label>
        <label class="check"><input type="checkbox" id="sDeep" ${S.settings.deepOpen !== false ? "checked" : ""}><span>${esc(t("deep_open"))}</span></label>
        <label class="check"><input type="checkbox" id="sBul" ${G.bullets !== false ? "checked" : ""}><span>${esc(t("bullets_lbl"))}</span></label>
        <label class="check"><input type="checkbox" id="sRec" ${G.recall !== false ? "checked" : ""}><span>${esc(t("recall_set"))}</span></label>
        ${FXM ? `<label class="check"><input type="checkbox" id="sFxq" ${G.fxq !== false ? "checked" : ""}><span>${esc(t("fxq_set"))}</span></label>` : ""}`;
      const num = (id, k) => ($(id, tp).onchange = (e) => { S.settings[k] = Math.max(0, parseInt(e.target.value || "0", 10)); saveSoon(); toast(t("saved")); });
      num("#sNew", "newPerDay"); num("#sRev", "maxReviews");
      $("#sSplit", tp).onchange = (e) => { S.settings.split = e.target.checked; if (S.session && !S.session.shown) S.session.cur = null; saveSoon(); };
      $("#sInt", tp).onchange = (e) => { S.settings.interleave = e.target.checked; if (S.session) S.session.cur = S.session.shown ? S.session.cur : null; saveSoon(); toast(t("saved")); };
      $("#sDeep", tp).onchange = (e) => { S.settings.deepOpen = e.target.checked; saveSoon(); toast(t("saved")); };
      $("#sBul", tp).onchange = (e) => { G.bullets = e.target.checked; saveG(); toast(t("saved")); };
      $("#sRec", tp).onchange = (e) => { G.recall = e.target.checked; saveG(); toast(t("saved")); };
      const fq = $("#sFxq", tp); if (fq) fq.onchange = (e) => { G.fxq = e.target.checked; saveG(); toast(t("saved")); };
    } else if (setTab === "data") {
      tp.innerHTML = `<div class="row"><button class="btn primary" id="expAll">${esc(t("exp_all"))}</button><button class="btn" id="expBook">${esc(t("exp_book"))}</button><button class="btn" id="impBtn">${esc(t("imp"))}</button><button class="btn danger" id="resetBtn">${esc(t("reset"))}</button></div>
        <h3>${esc(t("transfer_h"))}</h3><p class="hint">${esc(t("transfer_p"))}</p>
        ${Store.get("preimport") ? `<h3>${esc(t("undo_imp_h"))}</h3><p class="hint">${esc(t("undo_imp_p", { at: fmtTime(Store.get("preimport").at), f: Store.get("preimport").file || "" }))}</p><button class="btn" id="undoImp">${esc(t("undo_imp"))}</button>` : ""}`;
      const ui = $("#undoImp", tp); if (ui) ui.onclick = restorePreImport;
      $("#expAll", tp).onclick = () => exportBackup(BOOKS.map((b) => b.code));
      $("#expBook", tp).onclick = () => exportBackup([BOOK.code]);
      $("#impBtn", tp).onclick = importBackup;
      $("#resetBtn", tp).onclick = resetDialog;
    } else if (setTab === "ai") {
      if (AI) { tp.innerHTML = AI.settingsHTML(); AI.bindSettings(tp); } else tp.innerHTML = "<p>AI unavailable</p>";
    } else if (setTab === "keys") {
      const K = [["Space", "k_reveal"], ["1 · 2 · 3 · 4", "k_grade"], ["Ctrl + Z", "k_undo"], ["← / →", "k_browse"], ["Space", "k_selftest"], ["Ctrl + K", "k_pal"], ["S", "grab_btn"], ["Ctrl + / Ctrl − / Ctrl 0", "zoom"], ["Ctrl + J", "ai_panel"], ["/", "k_search"], ["↑ ↓ · Enter", "k_palnav"], ["Esc", "k_esc"]];
      tp.innerHTML = `<h2>${esc(t("keys_h"))}</h2><table class="tbl"><tbody>${K.map(([k, d]) => `<tr><td style="white-space:nowrap"><kbd>${esc(k)}</kbd></td><td>${esc(t(d))}</td></tr>`).join("")}</tbody></table>`;
    } else if (setTab === "about") {
      const tot = BOOKS.reduce((a, b) => ({ s: a.s + DECKS[b.code].chapters.length, c: a.c + DECKS[b.code].all.length, d: a.d + DECKS[b.code].all.filter((x) => x.img).length }), { s: 0, c: 0, d: 0 });
      const mig = storeInfo.meta && storeInfo.meta.migratedFrom;
      tp.innerHTML = `<dl class="kv"><dt>${esc(t("about_v"))}</dt><dd>Delta Deck ${esc(P.appVersion())} (${esc(P.kind)})</dd>
        <dt>${esc(t("about_store"))}</dt><dd>${esc(Store.mode())}</dd>
        <dt>${esc(t("about_mig"))}</dt><dd>${mig ? esc(mig.source) + " — " + esc(mig.keys.join(", ")) + " (" + esc(new Date(mig.at).toLocaleString()) + ")" : esc(t("about_none"))}</dd>
        <dt>${esc(t("about_content"))}</dt><dd>${esc(t("about_content_v", { b: BOOKS.length, s: nf(tot.s), c: nf(tot.c), d: nf(tot.d) }))}</dd>
        <dt>${esc(t("about_lic"))}</dt><dd>KaTeX (MIT) · Electron (MIT) · Capacitor (MIT)</dd></dl><p class="hint" style="margin-top:12px">${esc(t("about_priv"))}</p>`;
    }
    $$("[data-lang]", tp).forEach((b) => (b.onclick = () => setLang(b.dataset.lang)));
  }
  async function exportBackup(codes) {
    const books = {}; codes.forEach((c) => (books[c] = bookState(c)));
    const aiState = AI && AI.exportState ? AI.exportState() : null;
    const fxUser = FXM && FXM.exportUser ? FXM.exportUser() : null;
    const nbS = Store.get("nb");
    const obj = C.makeBackup(books, G, aiState || fxUser || nbS ? { ai: aiState, fx: fxUser, nb: nbS } : null, P.appVersion(), now());
    const name = `delta-deck-backup-${codes.length === 1 ? codes[0] + "-" : ""}${SRS.dayKey(now())}.json`;
    try { const r = await P.saveFile(name, JSON.stringify(obj, null, 1)); if (r && r.ok !== false) toast(t("exp_done") + (r.where ? ": " + r.where : "")); }
    catch (e) { toast(t("save_err") + " " + e.message, true); }
  }
  async function importBackup() {
    const f = await P.pickFile(); if (!f) return;
    let parsed;
    try { parsed = C.parseBackup(JSON.parse(f.text), KNOWN, BOOK.code); } catch (e) { toast(t("imp_fail") + " " + e.message, true); return; }
    const current = {}; Object.keys(parsed.books).forEach((c) => { if (DECKS[c]) current[c] = Store.get("book:" + c) ? bookState(c) : undefined; });
    const plan = C.planImport(current, parsed, KNOWN, DECKS);
    const rows = Object.entries(plan.report).map(([code, r]) => { const b = BOOKS.find((x) => x.code === code); return `<tr><td>${esc(b ? b.meta.title : code + " (" + t("imp_unknown") + ")")}</td><td class="n">${r.added}</td><td class="n">${r.updated}</td><td class="n">${r.unchanged}</td><td class="n">${r.keptLocal}</td><td class="n">${r.unavailable}</td><td class="n">${r.invalid}</td><td class="n">${r.eventsAdded}</td><td class="n">${r.eventsDuplicate}</td></tr>`; }).join("");
    const anyUnav = Object.values(plan.report).some((r) => r.unavailable);
    openLayer({ title: t("imp_h"), size: "full", body: `<p class="muted small">${esc(t("imp_file"))}: ${esc(f.name || "")} · ${esc(parsed.legacy ? t("imp_kind_v1") : t("imp_kind_v2"))}</p>
      <div style="overflow-x:auto"><table class="tbl"><thead><tr><th>${esc(t("i_book"))}</th><th class="n">${esc(t("i_add"))}</th><th class="n">${esc(t("i_upd"))}</th><th class="n">${esc(t("i_same"))}</th><th class="n">${esc(t("i_keep"))}</th><th class="n">${esc(t("i_unav"))}</th><th class="n">${esc(t("i_bad"))}</th><th class="n">${esc(t("i_ev"))}</th><th class="n">${esc(t("i_dup"))}</th></tr></thead><tbody>${rows}</tbody></table></div>
      ${anyUnav ? `<p class="hint">${esc(t("imp_unav_note"))}</p>` : ""}`,
      foot: `<button class="btn" data-close>${esc(t("cancel"))}</button><button class="btn primary" data-go-imp>${esc(t("imp_go"))}</button>`,
      init: (ov, layer) => {
        $("[data-go-imp]", ov).onclick = async (e) => {
          e.target.classList.add("pending"); e.target.disabled = true;
          const put = {}; Object.entries(plan.result).forEach(([code, st]) => (put["book:" + code] = st));
          if (parsed.ai && AI && AI.importState) put.ai = AI.importState(parsed.ai);
          if (parsed.fx && FXM && FXM.importUser) put.fxuser = FXM.importUser(parsed.fx);
          if (parsed.nb) put.nb = C.mergeNotebook(Store.get("nb"), parsed.nb);
          // restore point (audit A-12): the previous value of every key this import writes, in the same transaction
          const prev = {}; Object.keys(put).forEach((k) => { const v = Store.get(k); prev[k] = v === undefined ? null : v; });
          put.preimport = { at: now(), file: f.name || "", prev };
          try {
            await Store.putMany(put); // one transaction: all books or none
            Object.entries(plan.result).forEach(([code, st]) => (STATES[code] = st));
            S = bookState(BOOK.code); undoStack = [];
            layer.close(); toast(t("imp_done")); render();
          } catch (err) { e.target.classList.remove("pending"); e.target.disabled = false; toast(t("imp_fail") + " " + err.message, true); }
        };
      } });
  }
  async function restorePreImport() {
    const pi = Store.get("preimport"); if (!pi) return;
    const ok = await confirmDialog(t("undo_imp_h"), t("undo_imp_q", { at: fmtTime(pi.at) }), t("undo_imp"), true); if (!ok) return;
    const put = {}, gone = [];
    Object.entries(pi.prev || {}).forEach(([k, v]) => { if (v === null) gone.push(k); else put[k] = v; });
    try {
      if (Object.keys(put).length) await Store.putMany(put);
      await Store.del(gone.concat(["preimport"]));
      Object.keys(STATES).forEach((c) => delete STATES[c]);
      toast(t("undo_imp_done")); setTimeout(() => location.reload(), 600);
    } catch (e) { toast(t("save_err") + " " + e.message, true); }
  }
  function resetDialog() {
    let scope = "book";
    const counts = (sc) => { const codes = sc === "all" ? BOOKS.map((b) => b.code) : [BOOK.code]; let c = 0, e = 0; codes.forEach((k) => { const st = bookState(k); c += Object.keys(st.cards).length; e += st.log.length; }); return { c, e, codes }; };
    const word = t("reset_word");
    openLayer({ title: t("reset_h"), size: "narrow", body: `<div role="radiogroup"><label class="check"><input type="radio" name="rs" value="book" checked><span>${esc(t("reset_this", { b: BOOK.meta.title }))}</span></label><label class="check"><input type="radio" name="rs" value="all"><span>${esc(t("reset_all"))}</span></label></div>
      <p class="banner" style="--c:var(--error)" id="rsWhat"></p><p><button class="btn" id="rsExp">${esc(t("reset_export"))}</button></p>
      <label class="stack small"><span>${esc(t("reset_type", { w: word }))}</span><input type="text" id="rsWord" autocomplete="off"></label>`,
      foot: `<button class="btn" data-close>${esc(t("cancel"))}</button><button class="btn danger" id="rsGo" disabled>${esc(t("reset_go"))}</button>`,
      init: (ov, layer) => {
        const paint = () => { const k = counts(scope); $("#rsWhat", ov).textContent = t("reset_what", { c: nf(k.c), e: nf(k.e) }); };
        paint();
        $$("input[name=rs]", ov).forEach((r) => (r.onchange = () => { scope = r.value; paint(); }));
        $("#rsExp", ov).onclick = () => exportBackup(counts(scope).codes);
        $("#rsWord", ov).oninput = (e) => { $("#rsGo", ov).disabled = e.target.value.trim().toLocaleUpperCase(L()) !== word; };
        $("#rsGo", ov).onclick = async () => {
          const k = counts(scope); const put = {};
          k.codes.forEach((code) => { const old = bookState(code); const fresh = C.defaultBookState(DECKS[code]); fresh.settings = old.settings; put["book:" + code] = fresh; });
          try { await Store.putMany(put); Object.entries(put).forEach(([key, st]) => (STATES[key.slice(5)] = st)); S = bookState(BOOK.code); undoStack = []; layer.close(); toast(t("reset_done")); render(); }
          catch (err) { toast(t("save_err") + " " + err.message, true); }
        };
      } });
  }

  // ---------- global events ----------
  function setLang(l) { G.lang = l; saveG(); render({ keepScroll: true, keepFocus: true, noScroll: true }); }
  document.addEventListener("click", (e) => {
    const g = e.target.closest("[data-go]");
    if (g) {
      e.preventDefault();
      if (g.dataset.go === "more") return openMore();
      return go(g.dataset.go);
    }
    const lb = e.target.closest("#topbar [data-lang]"); if (lb) return setLang(lb.dataset.lang);
    if (e.target.closest("#palBtn")) return openPalette();
    if (e.target.closest("#zoomIn")) return zoomStep(1);
    if (e.target.closest("#zoomOut")) return zoomStep(-1);
    if (e.target.closest("#zoomVal")) return setZoom(100);
    if (e.target.closest("#bookBtn")) return openLibrary();
    if (e.target.closest("#railBtn")) { G.rail = !G.rail; saveG(); render({ keepScroll: true, keepFocus: true, noScroll: true }); return; }
    if (e.target.closest("#grabBtn")) { if (AI && AI.grab) AI.grab(); return; }
    if (e.target.closest("#aiJump")) { if (AI && AI.togglePanel) { AI.togglePanel(); return; } }
    if (e.target.closest("#aiJump")) { const a = $(".ai"); if (a) { a.open = true; a.scrollIntoView({ block: "start", behavior: "smooth" }); const f = $("button, textarea", a); if (f) f.focus({ preventScroll: true }); } else if (route === "study") toast(L() === "tr" ? "AI, cevap açıldıktan sonra kullanılabilir." : "AI is available after the answer is revealed."); }
  });
  document.addEventListener("change", (e) => { if (e.target && e.target.id === "themeSel") { G.theme = e.target.value; saveG(); render({ keepScroll: true, keepFocus: true, noScroll: true }); } });
  function openMore() {
    const items = ["read", "search"].concat(FXM ? ["formulas"] : []).concat(CONC_N ? ["concepts"] : []).concat(["notebook"]).concat(AI ? ["chat"] : []).concat(["method", "settings"]).map((r) => `<button class="lib-item" data-go="${r}" style="grid-template-columns:auto 1fr">${ico(r)}<span class="lt">${esc(t(r))}</span></button>`).join("") +
      `<button class="lib-item" id="moreLib" style="grid-template-columns:auto 1fr">${ico("book")}<span class="lt">${esc(t("library"))}</span></button>`;
    openLayer({ title: t("more"), cls: "bottom", body: `<div class="lib">${items}</div>`, init: (ov, layer) => { $$("[data-go]", ov).forEach((b) => b.addEventListener("click", () => layer.close())); $("#moreLib", ov).onclick = () => { layer.close(); openLibrary(); }; } });
  }
  const typing = (el) => el && (el.tagName === "INPUT" || el.tagName === "TEXTAREA" || el.tagName === "SELECT" || el.isContentEditable);
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") { if (closeTop()) { e.preventDefault(); return; } if (typing(e.target)) { e.target.blur(); return; } }
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); if (!layers.length) openPalette(); return; }
    if ((e.ctrlKey || e.metaKey) && !e.altKey && ["=", "+", "-", "_", "0"].includes(e.key)) { e.preventDefault(); if (e.key === "0") setZoom(100); else zoomStep(e.key === "-" || e.key === "_" ? -1 : 1); return; }
    if (layers.length || typing(e.target) || e.isComposing) return;
    if (e.target && e.target.closest && e.target.closest(".ai")) return; // AI composer and controls keep their keys
    const sel = window.getSelection ? String(window.getSelection()) : "";
    if (e.key === "/" && !e.ctrlKey && !e.metaKey) { e.preventDefault(); go("search"); return; }
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "z") { if (undoStack.length) { e.preventDefault(); undo(); } return; }
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    if ((e.key === "s" || e.key === "S") && AI && AI.grab) { e.preventDefault(); AI.grab(); return; }
    if (route === "study" && S.session && S.session.fxq && $("#fxqPanel")) return; // the formula check handles 1–4 and Enter itself
    if (route === "study" && curCard()) {
      if (!S.session.shown && (e.code === "Space" || e.key === "Enter") && !sel) { if (e.target.tagName === "BUTTON" && e.target.id !== "revealBtn" && e.key === "Enter") return; e.preventDefault(); reveal(); return; }
      if (S.session.shown && ["1", "2", "3", "4"].includes(e.key)) { e.preventDefault(); grade(Number(e.key)); return; }
    }
    if (route === "read") {
      if (e.key === "ArrowRight") { e.preventDefault(); readStep(1); }
      else if (e.key === "ArrowLeft") { e.preventDefault(); readStep(-1); }
      else if (e.code === "Space" && S.learnPos.test && !sel && e.target.tagName !== "BUTTON") { e.preventDefault(); S.learnPos.revealed = !S.learnPos.revealed; saveSoon(); render({ keepScroll: true }); }
    }
  });
  P.onBack(() => {
    if (closeTop()) return true;
    if (route === "read" && fromSearch) { go("search"); return true; }
    if (route === "read" && fromFormulas) { go("formulas"); return true; }
    if (route === "formulas" && FXM && FXM.back()) return true;
    if (route !== "today") { go("today"); return true; }
    return false;
  });
  // keep a focused text field (AI composer, search, settings) above the on-screen keyboard
  document.addEventListener("focusin", (e) => { if (typing(e.target) && P.kind === "android") setTimeout(() => e.target.scrollIntoView({ block: "center" }), 300); });
  window.addEventListener("online", () => renderShell());
  window.addEventListener("offline", () => renderShell());
  const flush = () => { persist(BOOK.code).catch(() => {}); Store.put("ui", UI).catch(() => {}); };
  document.addEventListener("visibilitychange", () => { if (document.visibilityState === "hidden") flush(); });
  window.addEventListener("pagehide", flush);

  // test hooks (no effect in normal use)
  window.__dd = { state: () => S, deck: () => DECK, book: () => BOOK.code, route: () => route, go, switchBook, undoDepth: () => undoStack.length, persist: () => persist(BOOK.code), openCard: (code, id) => openXref(code, id, null), xrefs: (id) => xrefs({ id }), bulletize: (h) => bulletize(h), fxFor: (id) => fxFor({ id }).map((x) => x.id), nb: () => NB() };

  if (FXM) FXM.init({ L, UI: () => UI, saveUI, route: () => route, go, rerender: (o) => render(Object.assign({ keepScroll: true, keepFocus: true, noScroll: true }, o || {})), math, toast, BOOKS: () => BOOKS, BOOK: () => BOOK, AI: () => AI, openCard: openCardFromFormula, storeGet: Store.get, storePut: Store.put, platform: P.kind, saveFile: P.saveFile, esc });
  const aiReady = AI ? AI.init({ L, t, loc, DATA: BOOK.data, bookByCode: (code) => BOOKS.find((b) => b.code === code), fxFor: (c) => fxForAI(c), copySel: (info) => copySel(info), saveSel: (info) => saveSel(info), nbButtons: (cid, i) => nbButtonsHTML("ai", cid + "#" + i), bindNb: (root, c) => bindNb(root, c), xrefs: (c) => (c && !c.fx && !c.chat ? xrefs(c) : []).map(([bk, id, , ks]) => { const { c: o, ch } = xcard(bk, id); const b = BOOKS.find((x) => x.code === bk); return { book: b.short, where: chLabel(ch.no, b.data) + (ch.title ? " · " + loc(ch.title) : ""), shared: ks.map(conceptName).join(", "), q: loc(o.q), a: loc(o.a) }; }), get BOOK() { return BOOK; }, get DECK() { return DECK; }, BY_ID: () => DECK.byId, chTitle, chLabel, math, toast, esc, confirmDialog, goSettings: () => { setTab = "ai"; go("settings"); }, goChat: () => go("chat"), rerender: () => render({ keepScroll: true }),
    subject: () => (route === "formulas" && FXM && FXM.openId && FXM.openId() ? "fx:" + FXM.openId() : route === "study" && S.session && S.session.cur && curCard() ? S.session.cur : route === "read" ? readCard().id : null),
    booksList: () => BOOKS.map((b) => `${b.meta.author}, ${b.meta.title}`).join("; "), switchBook: (code) => switchBook(code), cardIn: (code, id) => (DECKS[code] ? DECKS[code].byId[id] : null), typeOf: (c) => c.t, storeGet: Store.get, storePut: Store.put, META, bookOf: (id) => { const b = BOOKS.find((x) => KNOWN[x.code].has(id)); return b ? b.code : null; } }) : null;
  if (AI && AI.setOpenCard) AI.setOpenCard((id) => openResult(BOOK.code, id));
  render();
  if (aiReady) aiReady.then(() => { if (route === "study" || route === "read" || route === "settings" || route === "formulas") render({ keepScroll: true, keepFocus: true, noScroll: true }); });
})();
