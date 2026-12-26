/* Delta Deck — Dirty Formulas module.
   Catalog of calculation formulas and dirty approximations from the eight books (app/data/fx.js, built from tools/fx_src),
   grouped by asset class × purpose, with deep-dive guides, calculators, source links into the cards and the AI panel.
   Depends on: window.DD_FX, window.FXCalc, helpers passed by app.js through init(). Stores only UI state (UI.fx). */
(function () {
  "use strict";
  const FX = window.DD_FX || { items: [], assets: {}, purposes: {}, kinds: {}, guides: {} };
  const Calc = window.FXCalc;
  let H = null;
  const BY = {}; FX.items.forEach((it) => (BY[it.id] = it));
  const ORD = (o) => Object.keys(o).sort((a, b) => (o[a].order || 0) - (o[b].order || 0));
  const ASSETS = ORD(FX.assets), PURPOSES = ORD(FX.purposes);

  const S = {
    en: {
      title: "Dirty Formulas", sub: "{n} formulas · {d} dirty approximations · {c} calculators · from 8 books",
      catalog: "Catalog", index: "Book index", search_ph: "Search formulas, symbols, ideas… (e.g. vega, √T, carry, kelly)",
      asset: "Asset class", purpose: "Purpose", kind: "Kind", book: "Book", group: "Group by", all: "All", all_assets: "All asset classes", all_purposes: "All purposes", all_books: "All books",
      g_asset: "Asset class → purpose", g_purpose: "Purpose", g_book: "Book → asset class",
      dirty: "≈ Dirty", exact: "= Exact", dirty_l: "Dirty approximation", exact_l: "Calculation formula",
      guide: "Deep dive", guide_asset: "Overview", none: "No formula matches these filters.", clear: "Clear filters", results: "{n} formulas",
      back: "Back to the catalog", exact_form: "Exact form it approximates", vars: "Symbols",
      filters: "Filters", w: "What it shows", u: "What it is for", i: "Intuition", h: "How to use it", e: "Worked example", r: "Real-life example", x: "When it breaks / limits",
      from_book: "Book's own numbers", illus: "Illustrative", calc: "Try it", calc_reset: "Reset", calc_nan: "not a number (use 1.5 or 1,5)", calc_undef: "Not defined under these inputs", calc_na: "not defined", calc_nodef: "Not defined under these inputs.", j_h: "Jump to section", lab: "Workbench", dt: "Data table", sym: "Symbols", sym_p: "{n} symbols defined in the catalog; {m} of them mean different things in different formulas or books.", sym_ph: "Symbol or meaning (e.g. lambda, decay, σ)", sym_multi: "{n} meanings", side_h: "Formulas", side_n: "{n} of {t} (catalog filters apply)", side_ph: "Filter this list", j_calc: "Calculator", j_chart: "Chart", j_vars: "Variables", j_mean: "Meaning & use", j_ex: "Examples", j_src: "Source", j_ai: "Ask AI", calc_overflow: "Too large to represent — the inputs are far outside realistic ranges.", source: "Source", also: "Also in", open_card: "Open card", related: "Same purpose", copy_tex: "Copy LaTeX", copied: "Copied",
      idx_h: "Every formula in the book's cards, chapter by chapter", idx_ph: "Filter the book index…", idx_n: "{n} cards with formulas", idx_more: "+{n} more",
      ch: "Ch.", p: "p.", fx_of: "{n} formulas", in_book: "in this book", also_tag: "also",
      cmp_h: "Dirty vs exact", cmp_err: "Error of the shortcut (% of exact)", cmp_none: "This shortcut has no closed-form exact counterpart (it needs a model or data), so there is no dirty-vs-exact chart; use the sensitivity chart instead.",
      fav: "Favourites", fav_add: "Add to favourites", fav_rm: "Remove from favourites", fav_only: "★ Favourites only", fav_none: "No favourites yet. Open a formula and tap ☆ to add it — your cheat sheet is built from them.",
      cheat_h: "Your cheat sheet", cheat_sub: "{n} favourite formulas, grouped by asset class and purpose, with your notes.", print: "Print / save as PDF", save_md: "Save as Markdown", saved_to: "Saved",
      note_h: "My note", note_add: "Add a note", note_edit: "Edit note", note_del: "Delete note", note_ph: "Your own words: how you remember it, a desk example, a pitfall… Markdown and LaTeX (\\( … \\)) work.", note_saved: "Note saved", note_deleted: "Note deleted", has_note: "has your note", save: "Save", cancel: "Cancel",
      sens_h: "Sensitivity chart", sens_x: "Vary", sens_y: "Show", sens_from: "from", sens_to: "to", now: "current input", dirty_line: "Dirty", exact_line: "Exact",
    },
    tr: {
      title: "Dirty Formulas", sub: "{n} formül · {d} kirli yaklaşım · {c} hesaplayıcı · 8 kitaptan",
      catalog: "Katalog", index: "Kitap dizini", search_ph: "Formül, sembol, fikir ara… (ör. vega, √T, carry, kelly)",
      asset: "Varlık sınıfı", purpose: "Amaç", kind: "Tür", book: "Kitap", group: "Gruplama", all: "Tümü", all_assets: "Tüm varlık sınıfları", all_purposes: "Tüm amaçlar", all_books: "Tüm kitaplar",
      g_asset: "Varlık sınıfı → amaç", g_purpose: "Amaç", g_book: "Kitap → varlık sınıfı",
      dirty: "≈ Kirli", exact: "= Tam", dirty_l: "Kirli yaklaşım", exact_l: "Hesaplama formülü",
      guide: "Derin anlatım", guide_asset: "Genel bakış", none: "Bu filtrelere uyan formül yok.", clear: "Filtreleri temizle", results: "{n} formül",
      back: "Kataloğa dön", exact_form: "Yaklaştırdığı tam form", vars: "Semboller",
      filters: "Filtreler", w: "Ne gösterir", u: "Ne işe yarar", i: "Sezgi", h: "Nasıl kullanılır", e: "Çözümlü örnek", r: "Gerçek hayat örneği", x: "Ne zaman bozulur / sınırlar",
      from_book: "Kitabın kendi rakamları", illus: "Temsili", calc: "Dene", calc_reset: "Sıfırla", calc_nan: "sayı değil (1,5 ya da 1.5 yaz)", calc_undef: "Bu girdilerle tanımlı değil", calc_na: "tanımsız", calc_nodef: "Bu girdilerle tanımlı değil.", j_h: "Bölüme git", lab: "Atölye", dt: "Veri tablosu", sym: "Semboller", sym_p: "Katalogda tanımlı {n} sembol; {m} tanesi farklı formüllerde ya da kitaplarda farklı anlamlara geliyor.", sym_ph: "Sembol ya da anlam (ör. lambda, sönüm, σ)", sym_multi: "{n} anlam", side_h: "Formüller", side_n: "{t} formülden {n} (katalog filtreleri geçerli)", side_ph: "Bu listeyi süz", j_calc: "Hesapla", j_chart: "Grafik", j_vars: "Değişkenler", j_mean: "Anlam & kullanım", j_ex: "Örnekler", j_src: "Kaynak", j_ai: "AI'ya sor", calc_overflow: "Gösterilemeyecek kadar büyük — girdiler gerçekçi aralığın çok dışında.", source: "Kaynak", also: "Ayrıca", open_card: "Kartı aç", related: "Aynı amaç", copy_tex: "LaTeX kopyala", copied: "Kopyalandı",
      idx_h: "Kitabın kartlarındaki tüm formüller, bölüm bölüm", idx_ph: "Kitap dizininde ara…", idx_n: "Formül içeren {n} kart", idx_more: "+{n} daha",
      ch: "Bl.", p: "s.", fx_of: "{n} formül", in_book: "bu kitapta", also_tag: "ayrıca",
      cmp_h: "Kirli ↔ tam", cmp_err: "Kısayolun hatası (tamın %'si)", cmp_none: "Bu kısayolun kapalı formda tam karşılığı yok (model ya da veri gerektiriyor), o yüzden kirli ↔ tam grafiği yok; duyarlılık grafiğini kullan.",
      fav: "Favoriler", fav_add: "Favorilere ekle", fav_rm: "Favorilerden çıkar", fav_only: "★ Sadece favoriler", fav_none: "Henüz favori yok. Bir formülü açıp ☆'a dokun — kopya kâğıdın onlardan oluşur.",
      cheat_h: "Kopya kâğıdın", cheat_sub: "{n} favori formül; varlık sınıfı ve amaca göre, notlarınla birlikte.", print: "Yazdır / PDF kaydet", save_md: "Markdown olarak kaydet", saved_to: "Kaydedildi",
      note_h: "Notum", note_add: "Not ekle", note_edit: "Notu düzenle", note_del: "Notu sil", note_ph: "Kendi cümlelerinle: nasıl hatırlıyorsun, masadan bir örnek, bir tuzak… Markdown ve LaTeX (\\( … \\)) çalışır.", note_saved: "Not kaydedildi", note_deleted: "Not silindi", has_note: "notun var", save: "Kaydet", cancel: "Vazgeç",
      sens_h: "Duyarlılık grafiği", sens_x: "Değiştir", sens_y: "Göster", sens_from: "başlangıç", sens_to: "bitiş", now: "mevcut girdi", dirty_line: "Kirli", exact_line: "Tam",
    },
  };
  const L = () => (H ? H.L() : "tr");
  const tx = (k, v) => { let s = (S[L()] && S[L()][k]) || S.en[k] || k; if (v) Object.keys(v).forEach((x) => (s = s.split("{" + x + "}").join(v[x]))); return s; };
  const lo = (o) => (o ? o[L()] || o.en || "" : "");
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  // ---------- personal data: favourites + notes (own store key "fxuser"; never touches study data) ----------
  let USER = null;
  const user = () => { if (!USER) { const u = (H.storeGet && H.storeGet("fxuser")) || {}; USER = { fav: u.fav || {}, notes: u.notes || {} }; } return USER; };
  const saveUser = () => { if (H.storePut) H.storePut("fxuser", user()); };
  const isFav = (id) => !!user().fav[id];
  const noteOf = (id) => user().notes[id] || null;
  function toggleFav(id) { const u = user(); if (u.fav[id]) delete u.fav[id]; else u.fav[id] = Date.now(); saveUser(); }
  const DEF = { tab: "catalog", q: "", asset: "", purpose: "", kind: "", book: "", group: "asset", open: null, scroll: 0, idxBook: "", idxQ: "" };
  const st = () => { const u = H.UI(); if (!u.fx || typeof u.fx !== "object") u.fx = {}; Object.keys(DEF).forEach((k) => { if (u.fx[k] === undefined) u.fx[k] = DEF[k]; }); return u.fx; };
  const bookOf = (code) => H.BOOKS().find((b) => b.code === code);
  const SHORT = { pfe: "Neftci · PFE", sot: "Sinclair · Option Trading", ben: "Bennett", spot: "Sinclair · Positional", bou: "Bouzoubaa & Osseiran", edx: "Bouzoubaa · EDX", tal: "Taleb", nefm: "Neftci · Math" };
  const bookShort = (code) => SHORT[code] || (bookOf(code) ? bookOf(code).short : code);
  const bookTitle = (code) => { const b = bookOf(code); return b ? (b.meta && b.meta.title) || b.short : code; };
  const inBook = (it, code) => it.b === code || (it.also || []).some((a) => a.b === code);
  const fold = (s) => String(s || "").toLocaleLowerCase("tr").normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/ı/g, "i");
  const HAY = {};
  function hay(it) {
    if (HAY[it.id]) return HAY[it.id];
    const parts = [it.id, it.f, it.fx || "", it.v.map((v) => v.join(" ")).join(" ")];
    ["n", "w", "u", "i", "h", "e", "r", "x"].forEach((k) => it[k] && parts.push(it[k].en, it[k].tr));
    parts.push(lo(FX.assets[it.a]), lo(FX.purposes[it.p]), FX.assets[it.a].en, FX.assets[it.a].tr, FX.purposes[it.p].en, FX.purposes[it.p].tr);
    return (HAY[it.id] = fold(parts.join(" ")));
  }
  // inline text: escape, keep \( \) math for KaTeX, turn [[id]] into formula links
  function txt(s) {
    return esc(s).replace(/\[\[([a-z0-9-]+)\]\]/g, (m, id) => (BY[id] ? `<a href="#" role="button" class="fx-link" data-fx-open="${id}">${esc(lo(BY[id].n))}</a>` : m));
  }
  const kindTag = (k) => `<span class="fx-kind ${k}" title="${esc(tx(k + "_l"))}">${esc(tx(k))}</span>`;

  function filtered() {
    const s = st(); const q = fold(s.q).trim(); const words = q ? q.split(/\s+/) : [];
    return FX.items.filter((it) => (!s.favOnly || isFav(it.id)) && (!s.asset || it.a === s.asset) && (!s.purpose || it.p === s.purpose) && (!s.kind || it.k === s.kind) && (!s.book || inBook(it, s.book)) && (!words.length || words.every((w) => hay(it).includes(w))));
  }

  // 1.4.0 symbol glossary: every variable defined in the catalog, grouped by symbol, with each meaning
  // linked to the formulas that use it — a symbol that means different things in different books shows all of them
  function symbolIndex() {
    const m = new Map();
    FX.items.forEach((it) => it.v.forEach((v) => {
      const key = v[0].replace(/\s+/g, ""); if (!m.has(key)) m.set(key, { s: v[0], means: new Map() });
      const g = m.get(key); const mk = fold(v[1]);
      if (!g.means.has(mk)) g.means.set(mk, { en: v[1], tr: v[2], ids: [] });
      g.means.get(mk).ids.push(it.id);
    }));
    return [...m.values()].map((g) => ({ s: g.s, means: [...g.means.values()] })).sort((a, b) => b.means.length - a.means.length || a.s.localeCompare(b.s));
  }
  function symbols(body) {
    const s = st(); const all = symbolIndex();
    body.innerHTML = `<p class="muted">${esc(tx("sym_p", { n: all.length, m: all.filter((g) => g.means.length > 1).length }))}</p>
      <input type="search" class="fx-side-q fx-sym-q" id="fxSymQ" value="${esc(s.symQ || "")}" placeholder="${esc(tx("sym_ph"))}" aria-label="${esc(tx("sym_ph"))}">
      <div class="fx-sym" id="fxSym"></div>`;
    const out = body.querySelector("#fxSym"); const q = body.querySelector("#fxSymQ");
    const paint = () => {
      const w = fold(q.value).trim().split(/\s+/).filter(Boolean);
      const list = all.filter((g) => !w.length || w.every((x) => fold(g.s + " " + g.means.map((m) => m.en + " " + m.tr).join(" ")).includes(x)));
      out.innerHTML = list.map((g) => `<div class="fx-sym-row"><div class="fx-sym-s">\\(${esc(g.s)}\\)${g.means.length > 1 ? `<span class="tag st-learn">${esc(tx("sym_multi", { n: g.means.length }))}</span>` : ""}</div><ul>${g.means.map((m) => `<li>${esc(L() === "tr" ? m.tr || m.en : m.en)} ${m.ids.map((id) => `<button class="chip small" data-fx-open="${id}">${esc(lo(BY[id].n))}</button>`).join(" ")}</li>`).join("")}</ul></div>`).join("") || `<p class="muted">${esc(tx("none"))}</p>`;
      H.math(out);
    };
    q.oninput = () => { s.symQ = q.value; H.saveUI(); paint(); };
    paint();
  }
  function paintSide(side, cur) {
    const list = filtered(); const items = list.some((x) => x.id === cur) ? list : list.concat([BY[cur]]);
    const groups = []; let key = "";
    items.slice().sort((a, b) => FX.assets[a.a].order - FX.assets[b.a].order || FX.purposes[a.p].order - FX.purposes[b.p].order).forEach((it) => { const k = it.a + "." + it.p; if (k !== key) { groups.push({ k, a: it.a, p: it.p, items: [] }); key = k; } groups[groups.length - 1].items.push(it); });
    side.innerHTML = `<div class="fx-side-h"><b>${esc(tx("side_h"))}</b><span class="muted small">${esc(tx("side_n", { n: items.length, t: FX.items.length }))}</span></div>
      <input type="search" class="fx-side-q" placeholder="${esc(tx("side_ph"))}" aria-label="${esc(tx("side_ph"))}">
      <div class="fx-side-list">${groups.map((g) => `<div class="fx-side-g">${esc(lo(FX.assets[g.a]))} · ${esc(lo(FX.purposes[g.p]))}</div>${g.items.map((it) => `<button class="fx-side-i${it.id === cur ? " on" : ""}" data-fx-open="${it.id}" ${it.id === cur ? 'aria-current="true"' : ""} data-k="${esc(fold(lo(it.n) + " " + it.id))}">${esc(lo(it.n))}${it.k === "dirty" ? ' <span class="muted">≈</span>' : ""}</button>`).join("")}`).join("")}</div>`;
    const q = side.querySelector(".fx-side-q");
    q.oninput = () => { const w = fold(q.value).trim().split(/\s+/).filter(Boolean); side.querySelectorAll(".fx-side-i").forEach((b) => (b.hidden = !w.every((x) => b.dataset.k.includes(x)))); };
    const on = side.querySelector(".fx-side-i.on"); const box = side.querySelector(".fx-side-list");
    if (on) requestAnimationFrame(() => { box.scrollTop = Math.max(0, on.offsetTop - box.offsetTop - box.clientHeight / 3); });
  }

  // ---------- views ----------
  function view(main) {
    const s = st();
    const col = document.createElement("div"); col.className = "col wide fx";
    // 1.4.0: on an open Fold or a desktop window the catalog list stays beside the open formula
    if (s.open && BY[s.open] && main.clientWidth >= 800) {
      const split = document.createElement("div"); split.className = "fx-split"; main.appendChild(split);
      const side = document.createElement("aside"); side.className = "fx-side"; side.setAttribute("aria-label", tx("side_h"));
      split.appendChild(side); split.appendChild(col);
      detail(col, BY[s.open]); paintSide(side, s.open); H.math(col); return;
    }
    main.appendChild(col);
    if (s.open && BY[s.open]) { detail(col, BY[s.open]); H.math(col); return; }
    const nd = FX.items.filter((i) => i.k === "dirty").length, nc = FX.items.filter((i) => i.calc).length;
    col.innerHTML = `<div class="fx-head"><h1 class="fx-title"><span class="fx-logo" aria-hidden="true">≈</span>${esc(tx("title"))}</h1>
      <p class="muted small">${esc(tx("sub", { n: FX.items.length, d: nd, c: nc }))}</p>
      <div class="seg fx-tabs" role="tablist"><button role="tab" data-fx-tab="catalog" aria-pressed="${s.tab === "catalog"}">${esc(tx("catalog"))}</button><button role="tab" data-fx-tab="fav" aria-pressed="${s.tab === "fav"}">★ ${esc(tx("fav"))} <span class="muted">${Object.keys(user().fav).filter((id) => BY[id]).length}</span></button>${window.DDFxQuiz ? `<button role="tab" data-fx-tab="quiz" aria-pressed="${s.tab === "quiz"}">${esc(window.DDFxQuiz.label(L()))}</button>` : ""}<button role="tab" data-fx-tab="index" aria-pressed="${s.tab === "index"}">${esc(tx("index"))}</button><button role="tab" data-fx-tab="sym" aria-pressed="${s.tab === "sym"}">${esc(tx("sym"))}</button>${window.DDLabView ? `<button role="tab" data-fx-tab="lab" aria-pressed="${s.tab === "lab"}">${esc(tx("lab"))}</button>` : ""}</div></div>
      <div class="fx-body"></div>`;
    const body = col.querySelector(".fx-body");
    if (s.tab === "lab" && window.DDLabView) window.DDLabView(body, API); else if (s.tab === "sym") symbols(body); else if (s.tab === "index") bookIndex(body); else if (s.tab === "fav") cheatSheet(body); else if (s.tab === "quiz" && window.DDFxQuiz) window.DDFxQuiz.view(body, API); else catalog(body);
    col.querySelectorAll("[data-fx-tab]").forEach((b) => (b.onclick = () => { s.tab = b.dataset.fxTab; s.scroll = 0; H.saveUI(); H.rerender(); }));
    requestAnimationFrame(() => { main.scrollTop = s.scroll || 0; });
    main.onscroll = () => { if (H.route() === "formulas" && !st().open) st().scroll = main.scrollTop; };
  }

  function select(id, label, value, opts) {
    return `<label class="fx-f"><span class="lbl">${esc(label)}</span><select id="${id}">${opts.map(([v, l]) => `<option value="${esc(v)}" ${v === value ? "selected" : ""}>${esc(l)}</option>`).join("")}</select></label>`;
  }
  function catalog(body) {
    const s = st();
    const items = filtered();
    const countA = {}; FX.items.forEach((it) => (countA[it.a] = (countA[it.a] || 0) + 1));
    body.innerHTML = `<div class="fx-filters">
        <label class="sr-only" for="fxQ">${esc(tx("search_ph"))}</label>
        <input id="fxQ" type="search" class="fx-q" placeholder="${esc(tx("search_ph"))}" value="${esc(s.q)}" autocomplete="off">
        <div class="fx-chips" role="group" aria-label="${esc(tx("asset"))}">
          <button class="chip" data-fx-asset="" aria-pressed="${!s.asset}">${esc(tx("all"))} <span class="muted">${FX.items.length}</span></button>
          ${ASSETS.map((a) => `<button class="chip" data-fx-asset="${a}" aria-pressed="${s.asset === a}">${esc(lo(FX.assets[a]))} <span class="muted">${countA[a] || 0}</span></button>`).join("")}
        </div>
        <details class="fx-more" ${s.fOpen || s.purpose || s.book || s.kind || s.favOnly || !(window.matchMedia && window.matchMedia("(max-width: 760px)").matches) ? "open" : ""}><summary class="fx-more-s">${esc(tx("filters"))}${[s.purpose, s.book, s.kind, s.favOnly].filter(Boolean).length ? ` <span class="tag st-note">${[s.purpose, s.book, s.kind, s.favOnly].filter(Boolean).length}</span>` : ""}</summary>
        <div class="fx-row">
          ${select("fxPurpose", tx("purpose"), s.purpose, [["", tx("all_purposes")]].concat(PURPOSES.map((p) => [p, lo(FX.purposes[p])])))}
          ${select("fxBook", tx("book"), s.book, [["", tx("all_books")]].concat(H.BOOKS().map((b) => [b.code, bookShort(b.code) + " — " + bookTitle(b.code)])))}
          ${select("fxGroup", tx("group"), s.group, [["asset", tx("g_asset")], ["purpose", tx("g_purpose")], ["book", tx("g_book")]])}
          <div class="fx-f"><span class="lbl">${esc(tx("kind"))}</span><div class="seg" role="group" aria-label="${esc(tx("kind"))}">
            <button data-fx-kind="" aria-pressed="${!s.kind}">${esc(tx("all"))}</button><button data-fx-kind="dirty" aria-pressed="${s.kind === "dirty"}">${esc(tx("dirty"))}</button><button data-fx-kind="exact" aria-pressed="${s.kind === "exact"}">${esc(tx("exact"))}</button></div></div>
          <button class="chip fx-favchip" id="fxFavOnly" aria-pressed="${!!s.favOnly}">${esc(tx("fav_only"))}</button>
        </div></details>
        <div class="muted small fx-count" aria-live="polite">${esc(tx("results", { n: items.length }))}${s.q || s.asset || s.purpose || s.kind || s.book || s.favOnly ? ` · <button class="fx-link" id="fxClear">${esc(tx("clear"))}</button>` : ""}</div>
      </div><div class="fx-list"></div>`;
    const fm = body.querySelector(".fx-more"); if (fm) fm.querySelector("summary").addEventListener("click", () => setTimeout(() => { s.fOpen = fm.open; H.saveUI(); }, 0));
    const list = body.querySelector(".fx-list");
    if (!items.length) list.innerHTML = `<p class="empty-p">${esc(tx("none"))}</p>`;
    else list.innerHTML = groups(items);
    H.math(list);
    const q = body.querySelector("#fxQ");
    let tmr; q.oninput = () => { clearTimeout(tmr); tmr = setTimeout(() => { s.q = q.value; s.scroll = 0; H.saveUI(); const pos = q.selectionStart; H.rerender(); const nq = document.getElementById("fxQ"); if (nq) { nq.focus(); try { nq.setSelectionRange(pos, pos); } catch (e) {} } }, 220); };
    body.querySelectorAll("[data-fx-asset]").forEach((b) => (b.onclick = () => { s.asset = b.dataset.fxAsset; s.scroll = 0; H.saveUI(); H.rerender(); }));
    body.querySelectorAll("[data-fx-kind]").forEach((b) => (b.onclick = () => { s.kind = b.dataset.fxKind; H.saveUI(); H.rerender(); }));
    body.querySelector("#fxPurpose").onchange = (e) => { s.purpose = e.target.value; H.saveUI(); H.rerender(); };
    body.querySelector("#fxBook").onchange = (e) => { s.book = e.target.value; H.saveUI(); H.rerender(); };
    body.querySelector("#fxGroup").onchange = (e) => { s.group = e.target.value; H.saveUI(); H.rerender(); };
    const cl = body.querySelector("#fxClear"); if (cl) cl.onclick = () => { Object.assign(s, { q: "", asset: "", purpose: "", kind: "", book: "", favOnly: false }); H.saveUI(); H.rerender(); };
    body.querySelector("#fxFavOnly").onclick = () => { s.favOnly = !s.favOnly; H.saveUI(); H.rerender(); };
  }

  function itemCard(it, bookCtx) {
    const also = bookCtx && it.b !== bookCtx ? ` <span class="tag">${esc(tx("also_tag"))}</span>` : "";
    const src = bookCtx && it.b !== bookCtx ? (it.also || []).find((a) => a.b === bookCtx) : it;
    return `<button class="fx-card" data-fx-open="${it.id}">
      <span class="fx-card-h"><span class="fx-name">${isFav(it.id) ? `<span class="fx-star on" title="${esc(tx("fav"))}">★</span> ` : ""}${esc(lo(it.n))}${noteOf(it.id) ? ` <span class="fx-noteic" title="${esc(tx("has_note"))}">✎</span>` : ""}</span>${kindTag(it.k)}${it.calc ? `<span class="fx-calc-ic" title="${esc(tx("calc"))}">⌗</span>` : ""}</span>
      <span class="fx-mini">\\(\\displaystyle ${esc(it.f)}\\)</span>
      <span class="fx-meta muted small">${esc(bookShort(src.b || it.b))} · ${esc(tx("ch"))} ${src.ch} · ${esc(tx("p"))} ${esc(src.pg)}${also}</span>
    </button>`;
  }
  function guideBox(key, label) {
    const g = FX.guides[key]; if (!g) return "";
    const s = st(); const open = s.openGuide && s.openGuide[key];
    return `<details class="fx-guide" data-fx-guide="${key}" ${open ? "open" : ""}><summary><span class="fx-guide-ic" aria-hidden="true">◆</span>${esc(label)}</summary><div class="fx-guide-b">${lo(g).split("\n").map((p) => `<p>${txt(p).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>")}</p>`).join("")}</div></details>`;
  }
  function groups(items) {
    const s = st(); let html = "";
    const byKey = (f) => { const m = {}; items.forEach((it) => { const k = f(it); (m[k] = m[k] || []).push(it); }); return m; };
    if (s.group === "purpose") {
      const m = byKey((it) => it.p);
      PURPOSES.filter((p) => m[p]).forEach((p) => {
        html += `<section class="fx-sec"><h2>${esc(lo(FX.purposes[p]))} <span class="muted small">${esc(tx("fx_of", { n: m[p].length }))}</span></h2>`;
        const ma = {}; m[p].forEach((it) => (ma[it.a] = ma[it.a] || []).push(it));
        ASSETS.filter((a) => ma[a]).forEach((a) => { html += `<h3 class="fx-sub">${esc(lo(FX.assets[a]))}</h3>${guideBox(a + "." + p, tx("guide") + ": " + lo(FX.assets[a]) + " · " + lo(FX.purposes[p]))}<div class="fx-grid">${ma[a].map((it) => itemCard(it)).join("")}</div>`; });
        html += `</section>`;
      });
      return html;
    }
    if (s.group === "book") {
      const books = H.BOOKS().map((b) => b.code).filter((c) => !s.book || c === s.book);
      books.forEach((code) => {
        const its = items.filter((it) => inBook(it, code)); if (!its.length) return;
        html += `<section class="fx-sec"><h2>${esc(bookShort(code))} <span class="muted small">${esc(bookTitle(code))} · ${esc(tx("fx_of", { n: its.length }))}</span></h2>`;
        const ma = {}; its.forEach((it) => (ma[it.a] = ma[it.a] || []).push(it));
        ASSETS.filter((a) => ma[a]).forEach((a) => { html += `<h3 class="fx-sub">${esc(lo(FX.assets[a]))}</h3><div class="fx-grid">${ma[a].map((it) => itemCard(it, code)).join("")}</div>`; });
        html += `</section>`;
      });
      return html;
    }
    const m = byKey((it) => it.a);
    ASSETS.filter((a) => m[a]).forEach((a) => {
      html += `<section class="fx-sec"><h2>${esc(lo(FX.assets[a]))} <span class="muted small">${esc(tx("fx_of", { n: m[a].length }))}</span></h2>${guideBox(a + "._", tx("guide_asset"))}`;
      const mp = {}; m[a].forEach((it) => (mp[it.p] = mp[it.p] || []).push(it));
      PURPOSES.filter((p) => mp[p]).forEach((p) => { html += `<h3 class="fx-sub">${esc(lo(FX.purposes[p]))}</h3>${guideBox(a + "." + p, tx("guide") + ": " + lo(FX.purposes[p]))}<div class="fx-grid">${mp[p].map((it) => itemCard(it)).join("")}</div>`; });
      html += `</section>`;
    });
    return html;
  }

  // ---------- detail ----------
  function section(key, val, extra) {
    if (!val) return "";
    let body = lo(val);
    if (key === "h") body = `<ol class="fx-steps">${body.split(/\s\|\s/).map((x) => `<li>${txt(x)}</li>`).join("")}</ol>`;
    else if (key === "e") { const book = /^\[book\]\s*/.test(body); body = `<span class="fx-badge ${book ? "book" : ""}">${esc(book ? tx("from_book") : tx("illus"))}</span><p>${txt(body.replace(/^\[book\]\s*/, ""))}</p>`; }
    else body = `<p>${txt(body)}</p>`;
    return `<section class="fx-d-sec fx-d-${key}"><h3>${esc(tx(key))}</h3>${body}${extra || ""}</section>`;
  }
  // input domains from tools/fx_src/_domains.fx (audit A-06); JSON stores ±1e308 for ±∞
  function domOf(it) {
    if (!it.dom) return null; if (it._dom) return it._dom;
    const d = { in: {}, req: it.dom.req || [], out: it.dom.out || {} };
    Object.entries(it.dom.in || {}).forEach(([k, x]) => (d.in[k] = Object.assign({}, x, { lo: x.lo <= -1e308 ? -Infinity : x.lo, hi: x.hi >= 1e308 ? Infinity : x.hi })));
    return (it._dom = d);
  }
  const fmtIn = (x) => (L() === "tr" ? String(x).replace(".", ",") : String(x));
  function calcBox(it) {
    if (!it.calc || !Calc) return "";
    let sp; try { sp = Calc.parseSpec(it.calc); } catch (e) { return ""; }
    const s = st(); const saved = (s.calcVals && s.calcVals[it.id]) || {}; const dom = domOf(it);
    return `<section class="fx-d-sec fx-calc" id="fx-sec-calc" data-fx-calc="${it.id}"><h3>⌗ ${esc(tx("calc"))}</h3>
      <div class="fx-calc-in">${sp.inputs.map((i) => { const d = dom && dom.in[i.id]; const rule = d ? Calc.fmtDomain(d, L()) : ""; const hid = `fxin-${it.id}-${i.id}`;
        return `<label><span>${esc(i[L()] || i.en)}</span><input type="text" inputmode="decimal" autocomplete="off" spellcheck="false" data-in="${i.id}" placeholder="${esc(fmtIn(i.def))}" value="${esc(saved[i.id] !== undefined ? saved[i.id] : fmtIn(i.def))}" aria-describedby="${esc(hid)}"><small class="fx-in-rule" id="${esc(hid)}">${esc(rule)}</small></label>`; }).join("")}</div>
      <div class="fx-calc-msg" role="status"></div>
      <div class="fx-calc-out" aria-live="polite"></div>
      <button class="btn small ghost" data-fx-calc-reset>${esc(tx("calc_reset"))}</button></section>`;
  }
  // Reads the inputs (TR or EN decimals); blank = the default shown as placeholder. Returns {vals, bad:[ids]}.
  function readInputs(box) {
    const vals = {}, bad = [];
    box.querySelectorAll("[data-in]").forEach((x) => { const v = Calc.parseNum(x.value); if (v === null) return; if (isNaN(v)) bad.push(x.dataset.in); else vals[x.dataset.in] = v; });
    return { vals, bad };
  }
  function paintCalc(box, it) {
    const sp = Calc.parseSpec(it.calc); const dom = domOf(it);
    const { vals, bad } = readInputs(box);
    const chk = Calc.validate(sp, dom, vals);
    const badIds = new Set(bad.concat(chk.bad.map((b) => b.id)));
    box.querySelectorAll("[data-in]").forEach((x) => { const isBad = badIds.has(x.dataset.in); x.setAttribute("aria-invalid", String(isBad)); x.closest("label").classList.toggle("bad", isBad); });
    const msg = box.querySelector(".fx-calc-msg"); const outBox = box.querySelector(".fx-calc-out");
    const lab = (id) => { const i = sp.inputs.find((x) => x.id === id); return i ? i[L()] || i.en : id; };
    const problems = bad.map((id) => `${lab(id)}: ${tx("calc_nan")}`).concat(chk.bad.filter((b) => !bad.includes(b.id)).map((b) => `${lab(b.id)}: ${b.reason[L()] || b.reason.en}`)).concat(chk.req.map((r) => r[L()] || r.en));
    if (problems.length) {
      msg.innerHTML = `<b>${esc(tx("calc_undef"))}</b><ul>${problems.map((p) => `<li>${esc(p)}</li>`).join("")}</ul>`;
      outBox.innerHTML = sp.outputs.map((o) => `<div class="fx-out na"><span>${esc(o[L()] || o.en)}</span><b>—</b></div>`).join("");
      return;
    }
    msg.innerHTML = "";
    const out = Calc.run(sp, vals);
    outBox.innerHTML = out.map((o, k) => {
      if (isFinite(o.value)) return `<div class="fx-out"><span>${esc(o[L()] || o.en)}</span><b>${esc(Calc.fmt(o.value, L()))}</b></div>`;
      const note = dom && dom.out && dom.out[k + 1];
      const why = note ? note[L()] || note.en : (o.value === Infinity || o.value === -Infinity ? tx("calc_overflow") : tx("calc_nodef"));
      return `<div class="fx-out na"><span>${esc(o[L()] || o.en)}</span><b title="${esc(why)}">${esc(tx("calc_na"))}</b><small>${esc(why)}</small></div>`;
    }).join("");
  }
  function srcLine(b, ch, pg, cards, primary) {
    const btns = (cards || []).map((id) => `<button class="btn small ghost" data-fx-card="${b}|${id}" title="${esc(id)}">${esc(tx("open_card"))} ${esc(id.replace(/^.*?-?(\d{2}-\d{3})$/, "$1").replace(/^c(\d{2}-\d{3})$/, "$1"))}</button>`).join("");
    const bk = bookOf(b); const m = bk && bk.meta;
    return `<div class="fx-src-row${primary ? " primary" : ""}"><div><b>${esc(m ? m.author : b)}</b>, <i>${esc(m ? m.title : b)}</i>${m && m.edition ? ` (${esc(lo(m.edition))})` : ""} — ${esc(tx("ch"))} ${ch}, ${esc(tx("p"))} ${esc(pg)}</div><div class="fx-src-btns">${btns}</div></div>`;
  }
  // 1.4.0: the calculator sits right under the formula; this bar reaches every other section in one tap
  function jumpBar(it, hasVars) {
    const j = [["calc", it.calc, "j_calc"], ["chart", it.calc, "j_chart"], ["vars", hasVars, "j_vars"], ["mean", true, "j_mean"], ["ex", it.e, "j_ex"], ["src", true, "j_src"], ["ai", H.AI(), "j_ai"]].filter((x) => x[1]);
    return `<nav class="fx-jump" aria-label="${esc(tx("j_h"))}">${j.map(([k, , l]) => `<button class="chip" data-fx-jump="${k}">${esc(tx(l))}</button>`).join("")}</nav>`;
  }
  function detail(col, it) {
    const s = st(); col.classList.add("fx-detail");
    const rel = FX.items.filter((x) => x.a === it.a && x.p === it.p && x.id !== it.id);
    const vars = it.v.length ? `<section class="fx-d-sec"><h3>${esc(tx("vars"))}</h3><table class="fx-vars"><tbody>${it.v.map((v) => `<tr><td class="fx-sym">\\(${esc(v[0])}\\)</td><td>${txt(L() === "tr" ? v[2] : v[1])}</td></tr>`).join("")}</tbody></table></section>` : "";
    col.innerHTML = `<button class="btn small fx-back" data-fx-back>← ${esc(tx("back"))}</button>
      <nav class="crumbs fx-crumbs" aria-label="breadcrumb"><span>${esc(lo(FX.assets[it.a]))}</span><span aria-hidden="true">›</span><span>${esc(lo(FX.purposes[it.p]))}</span></nav>
      <h1 class="fx-d-title">${esc(lo(it.n))} ${kindTag(it.k)}</h1>
      <div class="fx-formula" tabindex="0">\\[${esc(it.f)}\\]</div>
      ${it.fx ? `<div class="fx-exact"><span class="lbl">${esc(tx("exact_form"))}</span><div class="fx-formula sm">\\[${esc(it.fx)}\\]</div></div>` : ""}
      <div class="fx-tools"><button class="btn small ${isFav(it.id) ? "fx-fav-on" : "ghost"}" data-fx-fav aria-pressed="${isFav(it.id)}">${isFav(it.id) ? "★ " + esc(tx("fav_rm")) : "☆ " + esc(tx("fav_add"))}</button><button class="btn small ghost" data-fx-copy>⧉ ${esc(tx("copy_tex"))}</button></div>
      ${jumpBar(it, !!vars)}
      ${calcBox(it)}
      ${chartBox(it)}
      <section class="fx-d-sec fx-note" data-fx-note></section>
      <div id="fx-sec-vars">${vars}</div>
      <div class="fx-d-grid" id="fx-sec-mean">${section("w", it.w)}${section("u", it.u)}${section("i", it.i)}${section("h", it.h)}</div>
      <div class="fx-d-grid" id="fx-sec-ex">${section("e", it.e)}${section("r", it.r)}</div>
      ${section("x", it.x)}
      <section class="fx-d-sec fx-src" id="fx-sec-src"><h3>${esc(tx("source"))}</h3>${srcLine(it.b, it.ch, it.pg, it.cards, true)}${(it.also || []).length ? `<div class="lbl" style="margin-top:8px">${esc(tx("also"))}</div>${it.also.map((a) => srcLine(a.b, a.ch, a.pg, a.cards)).join("")}` : ""}</section>
      ${FX.guides[it.a + "." + it.p] ? guideBox(it.a + "." + it.p, tx("guide") + ": " + lo(FX.assets[it.a]) + " · " + lo(FX.purposes[it.p])) : ""}
      ${rel.length ? `<section class="fx-d-sec"><h3>${esc(tx("related"))}</h3><div class="fx-rel">${rel.map((x) => `<button class="chip" data-fx-open="${x.id}">${esc(lo(x.n))} ${x.k === "dirty" ? "≈" : ""}</button>`).join("")}</div></section>` : ""}
      <div class="fx-ai" id="fx-sec-ai">${H.AI() ? H.AI().block(aiCard(it.id)) : ""}</div>`;
    col.querySelectorAll("[data-fx-jump]").forEach((b) => (b.onclick = () => {
      const k = b.dataset.fxJump; const el = k === "chart" ? col.querySelector("[data-fx-chart]") : col.querySelector("#fx-sec-" + k);
      if (el) { el.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); const f = el.querySelector("input, summary, button, [tabindex]"); if (f && k !== "ai") f.focus({ preventScroll: true }); }
    }));
    const cb = col.querySelector("[data-fx-calc]");
    if (cb) {
      paintCalc(cb, it);
      cb.addEventListener("input", () => { const v = {}; cb.querySelectorAll("[data-in]").forEach((x) => (v[x.dataset.in] = x.value)); s.calcVals = s.calcVals || {}; s.calcVals[it.id] = v; H.saveUI(); paintCalc(cb, it); paintChart(it); });
      cb.querySelector("[data-fx-calc-reset]").onclick = () => { if (s.calcVals) delete s.calcVals[it.id]; H.saveUI(); const sp = Calc.parseSpec(it.calc); sp.inputs.forEach((i) => { const el = cb.querySelector(`[data-in="${i.id}"]`); if (el) el.value = fmtIn(i.def); }); paintCalc(cb, it); paintChart(it); };
      bindChart(it);
    }
    col.querySelector("[data-fx-fav]").onclick = () => { toggleFav(it.id); const b = col.querySelector("[data-fx-fav]"); const on = isFav(it.id); b.className = "btn small " + (on ? "fx-fav-on" : "ghost"); b.setAttribute("aria-pressed", on); b.textContent = on ? "★ " + tx("fav_rm") : "☆ " + tx("fav_add"); };
    paintNote(col.querySelector("[data-fx-note]"), it, false);
    col.querySelector("[data-fx-copy]").onclick = () => { (navigator.clipboard ? navigator.clipboard.writeText(it.f + (it.fx ? "\n" + it.fx : "")) : Promise.reject()).then(() => H.toast(tx("copied")), () => {}); };
    if (H.AI()) H.AI().mount(col);
  }

  // ---------- my note ----------
  const mdHTML = (t) => (H.AI() && H.AI().md2html ? H.AI().md2html(t) : t.split(/\n{2,}/).map((p) => `<p>${esc(p)}</p>`).join(""));
  function paintNote(box, it, editing) {
    const n = noteOf(it.id);
    if (editing) {
      box.innerHTML = `<h3>✎ ${esc(tx("note_h"))}</h3><label class="sr-only" for="fxNote">${esc(tx("note_h"))}</label><textarea id="fxNote" class="ai-edit" rows="6" placeholder="${esc(tx("note_ph"))}"></textarea>
        <div class="row" style="margin-top:6px"><button class="btn primary small" data-n="save">${esc(tx("save"))}</button><button class="btn small" data-n="cancel">${esc(tx("cancel"))}</button>${n ? `<button class="btn small ghost" data-n="del">${esc(tx("note_del"))}</button>` : ""}</div>`;
      const ta = box.querySelector("textarea"); ta.value = n ? n.md : ""; ta.focus();
      ta.onkeydown = (e) => { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); box.querySelector('[data-n="save"]').click(); } else if (e.key === "Escape") { e.preventDefault(); e.stopImmediatePropagation(); paintNote(box, it, false); } };
    } else if (n) {
      box.innerHTML = `<h3>✎ ${esc(tx("note_h"))}</h3><div class="fx-note-b">${mdHTML(n.md)}</div><button class="btn small ghost" data-n="edit">${esc(tx("note_edit"))}</button>`;
      H.math(box);
    } else box.innerHTML = `<button class="btn small ghost" data-n="edit">✎ ${esc(tx("note_add"))}</button>`;
    box.classList.toggle("empty", !n && !editing);
    box.onclick = (e) => {
      const b = e.target.closest("[data-n]"); if (!b) return;
      const k = b.dataset.n, u = user();
      if (k === "edit") paintNote(box, it, true);
      else if (k === "cancel") paintNote(box, it, false);
      else if (k === "del") { delete u.notes[it.id]; saveUser(); H.toast(tx("note_deleted")); paintNote(box, it, false); }
      else if (k === "save") { const v = box.querySelector("textarea").value.replace(/\s+$/, ""); if (v) u.notes[it.id] = { md: v, at: Date.now() }; else delete u.notes[it.id]; saveUser(); H.toast(tx(v ? "note_saved" : "note_deleted")); paintNote(box, it, false); }
    };
  }

  // ---------- favourites → cheat sheet ----------
  function cheatSheet(body) {
    const favs = FX.items.filter((it) => isFav(it.id));
    if (!favs.length) { body.innerHTML = `<p class="empty-p">${esc(tx("fav_none"))}</p>`; return; }
    const canPrint = H.platform !== "android";
    let html = `<div class="fx-cheat-h"><div><h2>${esc(tx("cheat_h"))}</h2><p class="muted small">${esc(tx("cheat_sub", { n: favs.length }))}</p></div><div class="row">${canPrint ? `<button class="btn small" id="fxPrint">🖨 ${esc(tx("print"))}</button>` : ""}<button class="btn small ghost" id="fxSaveMd">⤓ ${esc(tx("save_md"))}</button></div></div><div class="fx-cheat">`;
    ASSETS.forEach((a) => {
      const ia = favs.filter((x) => x.a === a); if (!ia.length) return;
      html += `<section class="fx-cs-sec"><h3>${esc(lo(FX.assets[a]))}</h3>`;
      PURPOSES.forEach((p) => { const ip = ia.filter((x) => x.p === p); if (!ip.length) return;
        html += `<h4>${esc(lo(FX.purposes[p]))}</h4>` + ip.map((it) => { const n = noteOf(it.id); return `<div class="fx-cs-item"><div class="fx-cs-t"><button class="fx-link" data-fx-open="${it.id}">${esc(lo(it.n))}</button> ${kindTag(it.k)}</div>
          <div class="fx-cs-f">\\[${esc(it.f)}\\]</div>${it.fx ? `<div class="fx-cs-f sm"><span class="lbl">${esc(tx("exact_form"))}</span>\\[${esc(it.fx)}\\]</div>` : ""}
          <div class="fx-cs-u small">${txt(lo(it.u))}</div>${n ? `<div class="fx-cs-n">${mdHTML(n.md)}</div>` : ""}<div class="muted small">${esc(bookShort(it.b))} · ${esc(tx("ch"))} ${it.ch} · ${esc(tx("p"))} ${esc(it.pg)}</div></div>`; }).join("");
      });
      html += `</section>`;
    });
    body.innerHTML = html + "</div>";
    H.math(body);
    const pr = body.querySelector("#fxPrint"); if (pr) pr.onclick = () => { document.body.classList.add("fx-printing"); const done = () => { document.body.classList.remove("fx-printing"); window.removeEventListener("afterprint", done); }; window.addEventListener("afterprint", done); window.print(); setTimeout(done, 60000); };
    body.querySelector("#fxSaveMd").onclick = async () => {
      let md = `# ${tx("cheat_h")} — Delta Deck\n`;
      ASSETS.forEach((a) => { const ia = favs.filter((x) => x.a === a); if (!ia.length) return; md += `\n## ${lo(FX.assets[a])}\n`;
        PURPOSES.forEach((p) => { const ip = ia.filter((x) => x.p === p); if (!ip.length) return; md += `\n### ${lo(FX.purposes[p])}\n`;
          ip.forEach((it) => { const n = noteOf(it.id); md += `\n**${lo(it.n)}** (${it.k === "dirty" ? tx("dirty_l") : tx("exact_l")})\n\n$$${it.f}$$\n` + (it.fx ? `\n${tx("exact_form")}: $$${it.fx}$$\n` : "") + `\n${lo(it.u)}\n` + (n ? `\n> ${n.md.split("\n").join("\n> ")}\n` : "") + `\n_${bookTitle(it.b)}, ${tx("ch")} ${it.ch}, ${tx("p")} ${it.pg}_\n`; }); }); });
      try { const r = await H.saveFile("delta-deck-cheat-sheet.md", md); if (r && r.ok !== false) H.toast(tx("saved_to") + (r.where ? ": " + r.where : "")); } catch (e) { H.toast(e.message, true); }
    };
  }

  // ---------- charts (inline SVG, no library) ----------
  function niceTicks(lo, hi, n) {
    if (!(hi > lo)) { hi = lo + 1; }
    const raw = (hi - lo) / n, mag = Math.pow(10, Math.floor(Math.log10(raw))), f = raw / mag;
    const step = (f < 1.5 ? 1 : f < 3 ? 2 : f < 7 ? 5 : 10) * mag;
    const out = []; for (let v = Math.ceil(lo / step) * step; v <= hi + step * 1e-9; v += step) out.push(Math.abs(v) < step * 1e-9 ? 0 : v);
    return out;
  }
  const tick = (v) => { const a = Math.abs(v); return (a >= 1e6 ? (v / 1e6).toLocaleString(L(), { maximumFractionDigits: 1 }) + "M" : a >= 1e4 ? (v / 1e3).toLocaleString(L(), { maximumFractionDigits: 1 }) + "k" : v.toLocaleString(L(), { maximumSignificantDigits: 4 })); };
  // 1.4.0: every chart has its numbers as a table (screen readers, exact reading, copy-paste)
  function dataTable(xs, series, xLabel) {
    const step = Math.max(1, Math.ceil(xs.length / 21)); const rows = [];
    for (let i = 0; i < xs.length; i += step) rows.push(i); if (rows[rows.length - 1] !== xs.length - 1) rows.push(xs.length - 1);
    const f = (v) => (isFinite(v) ? Calc.fmt(v, L()) : "—");
    return `<details class="fx-dt"><summary>${esc(tx("dt"))}</summary><table class="tbl"><thead><tr><th>${esc(xLabel)}</th>${series.map((sr) => `<th class="n">${esc(sr.name)}</th>`).join("")}</tr></thead><tbody>${rows.map((i) => `<tr><td>${f(xs[i])}</td>${series.map((sr) => `<td class="n">${f(sr.ys[i])}</td>`).join("")}</tr>`).join("")}</tbody></table></details>`;
  }
  function svgChart(o) {
    // o: {xs, series:[{ys, cls, name}], xLabel, marker, h}
    const W = 560, Hh = o.h || 220, ml = 58, mr = 12, mt = 12, mb = 34;
    const all = []; o.series.forEach((s) => s.ys.forEach((y) => isFinite(y) && all.push(y)));
    if (!all.length) return "";
    let lo = Math.min.apply(null, all), hi = Math.max.apply(null, all);
    if (o.zero && lo > 0) lo = 0; if (o.zero && hi < 0) hi = 0;
    if (hi - lo < 1e-12 * Math.max(1, Math.abs(hi))) { lo -= 1; hi += 1; }
    const pad = (hi - lo) * 0.06; lo -= pad; hi += pad;
    const x0 = o.xs[0], x1 = o.xs[o.xs.length - 1];
    const X = (x) => ml + (x - x0) / (x1 - x0 || 1) * (W - ml - mr), Y = (y) => mt + (hi - y) / (hi - lo) * (Hh - mt - mb);
    let g = `<svg class="fx-svg" viewBox="0 0 ${W} ${Hh}" role="img" aria-label="${esc(o.aria || "")}">`;
    niceTicks(lo, hi, 4).forEach((v) => { g += `<line class="grid" x1="${ml}" x2="${W - mr}" y1="${Y(v)}" y2="${Y(v)}"/><text class="tk" x="${ml - 6}" y="${Y(v) + 4}" text-anchor="end">${esc(tick(v))}</text>`; });
    niceTicks(x0, x1, 6).forEach((v) => { g += `<text class="tk" x="${X(v)}" y="${Hh - mb + 16}" text-anchor="middle">${esc(tick(v))}</text>`; });
    if (lo < 0 && hi > 0) g += `<line class="zero" x1="${ml}" x2="${W - mr}" y1="${Y(0)}" y2="${Y(0)}"/>`;
    g += `<line class="axis" x1="${ml}" x2="${ml}" y1="${mt}" y2="${Hh - mb}"/><line class="axis" x1="${ml}" x2="${W - mr}" y1="${Hh - mb}" y2="${Hh - mb}"/>`;
    if (o.marker !== undefined && o.marker >= x0 && o.marker <= x1) g += `<line class="mark" x1="${X(o.marker)}" x2="${X(o.marker)}" y1="${mt}" y2="${Hh - mb}"><title>${esc(tx("now"))}</title></line>`;
    o.series.forEach((s) => { let d = "", pen = false; s.ys.forEach((y, k) => { if (!isFinite(y)) { pen = false; return; } d += (pen ? "L" : "M") + X(o.xs[k]).toFixed(1) + " " + Y(y).toFixed(1); pen = true; }); g += `<path class="ln ${s.cls}" d="${d}"><title>${esc(s.name)}</title></path>`; });
    g += `<text class="lb" x="${(ml + W - mr) / 2}" y="${Hh - 4}" text-anchor="middle">${esc(o.xLabel)}</text></svg>`;
    const leg = o.series.length > 1 ? `<div class="fx-leg">${o.series.map((s) => `<span><i class="${s.cls}"></i>${esc(s.name)}</span>`).join("")}</div>` : "";
    return leg + g;
  }
  function curVals(box) { return readInputs(box).vals; }
  // points outside the input domain or the cross-input requirements are gaps, never interpolated
  function sweep(sp, vals, xid, lo, hi, n, dom) {
    const xs = [], outs = [];
    for (let k = 0; k <= n; k++) { const x = lo + (hi - lo) * k / n; const v = Object.assign({}, vals); v[xid] = x; xs.push(x); let o; try { o = dom && !Calc.validate(sp, dom, v).ok ? [] : Calc.run(sp, v); } catch (e) { o = []; } outs.push(o); }
    return { xs, col: (i) => outs.map((o) => (o[i] ? o[i].value : NaN)) };
  }
  function chartBox(it) {
    if (!it.calc || !Calc) return "";
    let sp; try { sp = Calc.parseSpec(it.calc); } catch (e) { return ""; }
    const s = st(); const cs = (s.chart && s.chart[it.id]) || {};
    const outs = Calc.run(sp, {});
    // default: the last output (usually the main result) against the first input that moves it
    let yi = cs.y !== undefined ? Math.min(cs.y, outs.length - 1) : outs.length - 1;
    let xi = cs.x && sp.inputs.some((i) => i.id === cs.x) ? cs.x : null;
    if (!xi) { const base = outs[yi].value; const hit = sp.inputs.find((i) => { const v = {}; v[i.id] = i.def === 0 ? 1 : i.def * 1.5; try { const o = Calc.run(sp, v)[yi].value; return isFinite(o) && Math.abs(o - base) > 1e-9 * Math.max(1, Math.abs(base)); } catch (e) { return false; } }); xi = (hit || sp.inputs[0]).id; }
    const cmp = it.cmp ? `<div class="fx-cmp"><h4>${esc(tx("cmp_h"))}</h4><div class="fx-cmp-plot"></div><p class="muted small">${esc(lo(it.cmp.note))}</p></div>` : it.k === "dirty" ? `<p class="muted small">${esc(tx("cmp_none"))}</p>` : "";
    return `<section class="fx-d-sec fx-chart" data-fx-chart="${it.id}"><h3>📈 ${esc(it.cmp ? tx("cmp_h") + " · " + tx("sens_h") : tx("sens_h"))}</h3>${cmp}
      <div class="fx-sens">${it.cmp ? `<h4>${esc(tx("sens_h"))}</h4>` : ""}<div class="fx-row">
        <label class="fx-f"><span class="lbl">${esc(tx("sens_x"))}</span><select data-sx>${sp.inputs.map((i) => `<option value="${esc(i.id)}" ${i.id === xi ? "selected" : ""}>${esc(i[L()] || i.en)}</option>`).join("")}</select></label>
        <label class="fx-f"><span class="lbl">${esc(tx("sens_y"))}</span><select data-sy>${outs.map((o, k) => `<option value="${k}" ${k === yi ? "selected" : ""}>${esc(o[L()] || o.en)}</option>`).join("")}</select></label>
        <label class="fx-f fx-f-n"><span class="lbl">${esc(tx("sens_from"))}</span><input type="number" step="any" data-slo value="${esc(cs.lo !== undefined && cs.x === xi ? cs.lo : "")}"></label>
        <label class="fx-f fx-f-n"><span class="lbl">${esc(tx("sens_to"))}</span><input type="number" step="any" data-shi value="${esc(cs.hi !== undefined && cs.x === xi ? cs.hi : "")}"></label>
      </div><div class="fx-sens-plot"></div></div></section>`;
  }
  function defRange(def) { def = Number(def); if (def > 0) return [def / 5, def * 3]; if (def < 0) return [def * 3, -def * 3]; return [-1, 1]; }
  function paintChart(it) {
    const box = document.querySelector(`[data-fx-chart="${CSS.escape(it.id)}"]`); const cbox = document.querySelector(`[data-fx-calc="${CSS.escape(it.id)}"]`);
    if (!box) return;
    const sp = Calc.parseSpec(it.calc); const vals = cbox ? curVals(cbox) : {};
    if (it.cmp) {
      const c = it.cmp; const r = sweep(sp, vals, c.x, c.lo, c.hi, 80, domOf(it));
      const d = r.col(c.d - 1), e = r.col(c.e - 1);
      const inp = sp.inputs.find((i) => i.id === c.x); const xl = inp ? inp[L()] || inp.en : c.x;
      const err = d.map((v, k) => (Math.abs(e[k]) > 1e-12 ? 100 * (v - e[k]) / Math.abs(e[k]) : NaN));
      box.querySelector(".fx-cmp-plot").innerHTML = svgChart({ xs: r.xs, series: [{ ys: d, cls: "dirty", name: tx("dirty_line") }, { ys: e, cls: "exact", name: tx("exact_line") }], xLabel: xl, marker: vals[c.x], aria: tx("cmp_h") }) +
        `<div class="lbl" style="margin-top:6px">${esc(tx("cmp_err"))}</div>` + svgChart({ xs: r.xs, series: [{ ys: err, cls: "err", name: tx("cmp_err") }], xLabel: xl, marker: vals[c.x], h: 150, zero: true, aria: tx("cmp_err") }) +
        dataTable(r.xs, [{ ys: d, name: tx("dirty_line") }, { ys: e, name: tx("exact_line") }, { ys: err, name: tx("cmp_err") }], xl);
    }
    const xi = box.querySelector("[data-sx]").value, yi = Number(box.querySelector("[data-sy]").value);
    const inp = sp.inputs.find((i) => i.id === xi); const dr = defRange(vals[xi] !== undefined ? vals[xi] : inp.def);
    let lo0 = parseFloat(box.querySelector("[data-slo]").value), hi0 = parseFloat(box.querySelector("[data-shi]").value);
    if (!isFinite(lo0)) lo0 = dr[0]; if (!isFinite(hi0)) hi0 = dr[1]; if (hi0 <= lo0) hi0 = lo0 + Math.max(1, Math.abs(lo0));
    const r = sweep(sp, vals, xi, lo0, hi0, 80, domOf(it)); const outs = Calc.run(sp, vals);
    box.querySelector(".fx-sens-plot").innerHTML = svgChart({ xs: r.xs, series: [{ ys: r.col(yi), cls: "sens", name: outs[yi] ? outs[yi][L()] || outs[yi].en : "" }], xLabel: inp[L()] || inp.en, marker: vals[xi], aria: tx("sens_h") }) + dataTable(r.xs, [{ ys: r.col(yi), name: outs[yi] ? outs[yi][L()] || outs[yi].en : "" }], inp[L()] || inp.en);
  }
  function bindChart(it) {
    const box = document.querySelector(`[data-fx-chart="${CSS.escape(it.id)}"]`); if (!box) return;
    const save = () => { const s = st(); s.chart = s.chart || {}; s.chart[it.id] = { x: box.querySelector("[data-sx]").value, y: Number(box.querySelector("[data-sy]").value), lo: box.querySelector("[data-slo]").value, hi: box.querySelector("[data-shi]").value }; H.saveUI(); };
    box.querySelector("[data-sx]").onchange = () => { box.querySelector("[data-slo]").value = ""; box.querySelector("[data-shi]").value = ""; save(); paintChart(it); };
    box.querySelector("[data-sy]").onchange = () => { save(); paintChart(it); };
    box.querySelectorAll("[data-slo],[data-shi]").forEach((x) => (x.oninput = () => { save(); paintChart(it); }));
    paintChart(it);
  }

  // ---------- book index (every formula in the cards) ----------
  const IDX = {};
  function strip(html) { return String(html || "").replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim(); }
  function buildIndex(code, lang) {
    const key = code + ":" + lang; if (IDX[key]) return IDX[key];
    const b = bookOf(code); const out = [];
    b.data.chapters.forEach((ch) => {
      const rows = [];
      ch.cards.forEach((c) => {
        const d = c.d && (c.d[lang] || c.d.en);
        const html = ((c.a && (c.a[lang] || c.a.en)) || "") + " " + (d ? [d.simple, d.use].concat(d.steps || []).filter(Boolean).join(" ") : "");
        const segs = []; const re = /\\\[([\s\S]+?)\\\]|\\\(([\s\S]+?)\\\)/g; let m;
        while ((m = re.exec(html))) { const s = (m[1] || m[2]).replace(/\s+/g, " ").trim(); if (/[=≈]|\\approx|\\simeq|\\le|\\ge/.test(s) && s.length > 9 && !segs.includes(s)) segs.push(s); }
        if (segs.length) rows.push({ id: c.id, src: lo(c.src), q: strip(c.q && (c.q[lang] || c.q.en)), segs });
      });
      if (rows.length) out.push({ no: ch.no, title: lo(ch.title), rows });
    });
    return (IDX[key] = out);
  }
  function bookIndex(body) {
    const s = st(); const code = s.idxBook || H.BOOK().code;
    const data = buildIndex(code, L());
    const q = fold(s.idxQ).trim();
    const total = data.reduce((n, ch) => n + ch.rows.length, 0);
    body.innerHTML = `<p class="muted small">${esc(tx("idx_h"))}</p><div class="fx-row">
      ${select("fxIdxBook", tx("book"), code, H.BOOKS().map((b) => [b.code, bookShort(b.code) + " — " + bookTitle(b.code)]))}
      <label class="fx-f" style="flex:1"><span class="lbl">${esc(tx("idx_ph"))}</span><input id="fxIdxQ" type="search" value="${esc(s.idxQ)}" autocomplete="off"></label></div>
      <div class="muted small fx-count">${esc(tx("idx_n", { n: total }))}</div><div class="fx-idx"></div>`;
    const box = body.querySelector(".fx-idx");
    box.innerHTML = data.map((ch) => {
      const rows = q ? ch.rows.filter((r) => fold(r.q + " " + r.segs.join(" ") + " " + r.id).includes(q)) : ch.rows;
      if (!rows.length) return "";
      const open = q || (s.openCh && s.openCh[code + ":" + ch.no]);
      return `<details class="fx-ich" data-ch="${ch.no}" ${open ? "open" : ""}><summary><b>${esc(tx("ch"))} ${ch.no}</b> ${esc(ch.title)} <span class="muted small">· ${rows.length}</span></summary><div class="fx-ich-b" data-lazy="1">${rows.map((r) => `<div class="fx-irow"><div class="fx-iq"><span class="muted small">${esc(r.src)}</span> ${esc(r.q.length > 220 ? r.q.slice(0, 220) + "…" : r.q)}</div><div class="fx-isegs">${r.segs.slice(0, 3).map((x) => `<div class="fx-iseg">\\(${esc(x)}\\)</div>`).join("")}${r.segs.length > 3 ? `<span class="muted small">${esc(tx("idx_more", { n: r.segs.length - 3 }))}</span>` : ""}</div><button class="btn small ghost" data-fx-card="${code}|${r.id}">${esc(tx("open_card"))}</button></div>`).join("")}</div></details>`;
    }).join("");
    box.querySelectorAll("details[open] .fx-ich-b").forEach((n) => { H.math(n); n.dataset.lazy = ""; });
    box.addEventListener("toggle", (e) => {
      const d = e.target; if (!d.matches || !d.matches("details.fx-ich")) return;
      s.openCh = s.openCh || {}; s.openCh[code + ":" + d.dataset.ch] = d.open; H.saveUI();
      const b = d.querySelector(".fx-ich-b"); if (d.open && b.dataset.lazy) { H.math(b); b.dataset.lazy = ""; }
    }, true);
    body.querySelector("#fxIdxBook").onchange = (e) => { s.idxBook = e.target.value; H.saveUI(); H.rerender(); };
    const qi = body.querySelector("#fxIdxQ"); let tmr;
    qi.oninput = () => { clearTimeout(tmr); tmr = setTimeout(() => { s.idxQ = qi.value; H.saveUI(); const pos = qi.selectionStart; H.rerender(); const n = document.getElementById("fxIdxQ"); if (n) { n.focus(); try { n.setSelectionRange(pos, pos); } catch (er) {} } }, 250); };
  }

  // ---------- events (delegated) ----------
  document.addEventListener("click", (e) => {
    if (!H || H.route() !== "formulas") return;
    const o = e.target.closest("[data-fx-open]");
    if (o) { e.preventDefault(); open(o.dataset.fxOpen); return; }
    if (e.target.closest("[data-fx-back]")) { e.preventDefault(); const s = st(); s.open = null; H.saveUI(); H.rerender({ keepScroll: false }); return; }
    const c = e.target.closest("[data-fx-card]");
    if (c) { e.preventDefault(); const [code, id] = c.dataset.fxCard.split("|"); H.openCard(code, id); }
  });
  document.addEventListener("toggle", (e) => {
    const d = e.target; if (!H || !d.matches || !d.matches("details.fx-guide")) return;
    const s = st(); s.openGuide = s.openGuide || {}; s.openGuide[d.dataset.fxGuide] = d.open; H.saveUI();
  }, true);
  function open(id) {
    if (!BY[id]) return;
    const s = st(); s.open = id; if (s.tab === "index") s.tab = "catalog"; H.saveUI();
    if (H.route() !== "formulas") H.go("formulas"); else H.rerender();
    const m = document.getElementById("main"); if (m) m.scrollTop = 0;
  }
  function back() { const s = st(); if (s.open) { s.open = null; H.saveUI(); H.rerender(); return true; } return false; }

  // ---------- AI adapter: a formula as an AI "card" ----------
  function aiCard(id) {
    const fid = String(id).replace(/^fx:/, ""); const it = BY[fid]; if (!it) return null;
    return { id: "fx:" + fid, fx: it, t: "formul", ch: it.ch, q: it.n, a: { en: it.f, tr: it.f }, src: { en: "p. " + it.pg, tr: "s. " + it.pg } };
  }
  function aiContext(c, scope) {
    const it = c.fx; const lang = L();
    const one = (x, n) => {
      const parts = [`${n ? `[formula ${n}] ` : ""}${lo(x.n)} (${x.k === "dirty" ? "dirty approximation" : "calculation formula"}; ${bookTitle(x.b)}, ch. ${x.ch}, p. ${x.pg})`, "Formula: " + x.f];
      if (x.fx) parts.push("Exact form: " + x.fx);
      if (x.v.length) parts.push("Symbols: " + x.v.map((v) => `${v[0]} = ${lang === "tr" ? v[2] : v[1]}`).join("; "));
      ["w", "u", "i", "h", "e", "r", "x"].forEach((k) => x[k] && parts.push(`${S.en[k]}: ${lo(x[k]).replace(/^\[book\]\s*/, "[from the book] ")}`));
      return parts.join("\n");
    };
    const lines = [];
    let nCh = 0; let total = 0;
    if (scope === "chapter") {
      const grp = FX.items.filter((x) => x.a === it.a && x.p === it.p); total = grp.length;
      const g = FX.guides[it.a + "." + it.p];
      lines.push(`<purpose_group asset="${FX.assets[it.a].en}" purpose="${FX.purposes[it.p].en}">`);
      if (g) lines.push("Guide: " + g.en.replace(/\[\[([a-z0-9-]+)\]\]/g, (m, id) => (BY[id] ? BY[id].n.en : id)));
      grp.forEach((x, i) => { lines.push(one(x, i + 1)); nCh++; });
      lines.push("</purpose_group>");
      lines.push(`The learner is currently on formula ${grp.indexOf(it) + 1} of this group.`);
    }
    lines.push(`<formula asset="${FX.assets[it.a].en}" purpose="${FX.purposes[it.p].en}">`);
    lines.push(one(it));
    (it.also || []).forEach((a) => lines.push(`Also in: ${bookTitle(a.b)}, ch. ${a.ch}, p. ${a.pg}`));
    lines.push("</formula>");
    return { text: lines.join("\n"), truncated: false, nCh, total };
  }
  function localHTML(c) {
    const it = c.fx; let html = "";
    ["i", "h", "e", "r", "x"].forEach((k) => { if (it[k]) html += `<h4>${esc(tx(k))}</h4>` + (k === "h" ? `<ol>${lo(it[k]).split(/\s\|\s/).map((x) => `<li>${txt(x)}</li>`).join("")}</ol>` : `<p>${txt(lo(it[k]).replace(/^\[book\]\s*/, ""))}</p>`); });
    html += `<p class="muted small">${esc(tx("source"))}: ${esc(bookTitle(it.b))}, ${esc(tx("ch"))} ${it.ch}, ${esc(tx("p"))} ${esc(it.pg)}</p>`;
    return html;
  }
  function groupItem(c, n) { const it = c.fx; const grp = FX.items.filter((x) => x.a === it.a && x.p === it.p); return grp[n - 1] || null; }

  function init(h) { H = h; }
  const API = { tx, lo, esc, txt, kindTag, BY, FX, ASSETS, PURPOSES, bookShort, st, H: () => H, open, mdHTML, svgChart, dataTable, L };
  function exportUser() { const u = user(); return { fav: u.fav, notes: u.notes }; }
  function importUser(inc) { const merged = window.DDCore && window.DDCore.mergeFxUser ? window.DDCore.mergeFxUser(user(), inc, (id) => !!BY[id]) : user(); USER = merged; return merged; }
  window.DDFormulas = { openId: () => { const s = st(); return s.open && BY[s.open] ? s.open : null; }, tab: (name) => { const s = st(); s.open = null; s.tab = name; H.saveUI(); }, exportUser, importUser, init, view, open, back, aiCard, aiContext, localHTML, groupItem, byId: (id) => BY[String(id).replace(/^fx:/, "")] || null, bookTitle, count: FX.items.length, api: API };
})();
