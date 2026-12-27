// Copy for OneNote / Word, the Marginalia way: HTML whose formulas are real Office equations (MathML),
// compact spacing (no empty lines between paragraphs), tables with a grid, text tagged with its language so
// OneNote does not underline Turkish as misspelt. Plain text ($LaTeX$, one line per paragraph) goes alongside.
(function () {
  "use strict";
  const decode = (s) => { const t = document.createElement("textarea"); t.innerHTML = s; return t.value; };
  const BLOCK = "p,div,ul,ol,li,h1,h2,h3,h4,h5,h6,table,tbody,thead,tr,td,th,blockquote,pre,section,article,details,summary,figure";

  // ∑ ∏ ⋃ ⋂ with only a lower limit → under-script, so OneNote shows no empty upper-limit box (from Marginalia 8.10.2)
  function naryLimits(m) {
    if (!/<msub(sup)?>\s*<mo[^>]*>[∑∏⋃⋂⨁⨂∐]<\/mo>/.test(m)) return m;
    try {
      const doc = new DOMParser().parseFromString(m, "application/xml");
      if (doc.querySelector("parsererror")) return m;
      for (const el of [...doc.getElementsByTagName("*")]) {
        if (el.localName !== "msub" && el.localName !== "msubsup") continue;
        const base = el.firstElementChild;
        if (!base || base.localName !== "mo" || !/^[∑∏⋃⋂⨁⨂∐]$/.test(base.textContent.trim())) continue;
        const n = doc.createElementNS(el.namespaceURI, el.localName === "msub" ? "munder" : "munderover");
        while (el.firstChild) n.append(el.firstChild);
        el.replaceWith(n);
      }
      return new XMLSerializer().serializeToString(doc.documentElement);
    } catch (e) { return m; }
  }
  // clean Presentation MathML for Office: no <semantics>/<annotation>, explicit namespace and display
  function texToMathML(tex, display) {
    try {
      if (!window.katex) return "";
      const r = window.katex.renderToString(tex, { displayMode: !!display, output: "mathml", throwOnError: false });
      let m = (r.match(/<math[\s\S]*<\/math>/) || [""])[0];
      if (!m) return "";
      m = m.replace(/<annotation[\s\S]*?<\/annotation>/g, "").replace(/<\/?semantics>/g, "");
      m = m.replace(/^<math[^>]*>/, `<math xmlns="http://www.w3.org/1998/Math/MathML"${display ? ' display="block"' : ""}>`);
      return naryLimits(m);
    } catch (e) { return ""; }
  }
  function guessLang(text) {
    const s = String(text || "");
    if (/[ğĞışŞİ]/.test(s) || (/[çÇöÖüÜ]/.test(s) && /\b(ve|bir|bu|için|ile|olan|gibi|daha|değil)\b/i.test(s))) return "tr-TR";
    return "en-US";
  }
  function markLanguage(root) {
    const lang = guessLang(root.textContent); const ms = lang.split("-")[0].toUpperCase();
    root.querySelectorAll("p,li,td,th,span,b,strong,i,em,ul,ol,table").forEach((el) => {
      if (el.closest("math")) return;
      el.setAttribute("lang", lang);
      el.setAttribute("style", `${(el.getAttribute("style") || "").replace(/;?\s*$/, ";").replace(/^;$/, "")}mso-no-proof:yes;mso-ansi-language:${ms}`);
    });
  }
  const addStyle = (el, css) => el.setAttribute("style", `${(el.getAttribute("style") || "").replace(/;?\s*$/, ";").replace(/^;$/, "")}${css}`);

  // KaTeX in the page (rendered or still as \( \) / \[ \]) → Office equations; app chrome removed
  function mathToOffice(html) {
    const d = document.createElement("div"); d.innerHTML = html;
    d.querySelectorAll(".katex-display").forEach((k) => { const a = k.querySelector("annotation"); const m = a ? texToMathML(a.textContent, true) : ""; const sp = document.createElement("span"); sp.innerHTML = m || (a ? "$$" + a.textContent + "$$" : k.textContent); k.replaceWith(sp); });
    d.querySelectorAll(".katex").forEach((k) => { const a = k.querySelector("annotation"); const m = a ? texToMathML(a.textContent, false) : ""; const sp = document.createElement("span"); sp.innerHTML = m || (a ? a.textContent : k.textContent); k.replaceWith(sp); });
    d.querySelectorAll("button, select, input, textarea, script, style, svg, .ai-tools, .ai-item-h, .ai-sub-tools, .ai-subs-pool, .nb-row, .logic-row, .sr-only, [hidden], [aria-hidden='true']").forEach((x) => x.remove());
    let s = d.innerHTML;
    s = s.replace(/\$\$([\s\S]+?)\$\$|\\\[([\s\S]+?)\\\]/g, (_, a, b) => { const tex = decode(a || b); return texToMathML(tex, true) || _; });
    s = s.replace(/\\\(([\s\S]+?)\\\)/g, (_, a) => texToMathML(decode(a), false) || _);
    return s;
  }
  // compact layout: every block gets margin 0, headings become bold paragraphs, no empty paragraphs
  function shape(html) {
    const doc = new DOMParser().parseFromString(`<body>${html}</body>`, "text/html"); const b = doc.body;
    const PT = [13, 12, 11.5, 11, 11, 11];
    b.querySelectorAll("h1,h2,h3,h4,h5,h6").forEach((h) => { const p = doc.createElement("p"); p.innerHTML = `<b>${h.innerHTML}</b>`; p.setAttribute("style", `margin:0;font-size:${PT[+h.tagName[1] - 1]}pt`); h.replaceWith(p); });
    b.querySelectorAll("details").forEach((x) => { const s = x.querySelector("summary"); if (s) { const p = doc.createElement("p"); p.innerHTML = `<b>${s.innerHTML}</b>`; s.replaceWith(p); } x.replaceWith(...x.childNodes); });
    b.querySelectorAll("section, article, figure, div").forEach((x) => { if (!x.querySelector("p,ul,ol,table,div")) { const p = doc.createElement("p"); p.innerHTML = x.innerHTML; x.replaceWith(p); } else x.replaceWith(...x.childNodes); });
    b.querySelectorAll("hr").forEach((x) => { const p = doc.createElement("p"); p.textContent = "────────────────────────"; p.setAttribute("style", "margin:0;color:#a6a6a6"); x.replaceWith(p); });
    b.querySelectorAll("p, blockquote, pre").forEach((p) => addStyle(p, "margin:0"));
    b.querySelectorAll("ul, ol").forEach((l) => addStyle(l, "margin-top:0;margin-bottom:0"));
    b.querySelectorAll("li").forEach((l) => addStyle(l, "margin:0"));
    const cell = "border:1pt solid #7f7f7f;padding:2pt 6pt;vertical-align:top";
    b.querySelectorAll("table").forEach((t) => {
      const rows = [...t.querySelectorAll("tr")]; const nt = doc.createElement("table");
      nt.setAttribute("border", "1"); nt.setAttribute("cellspacing", "0"); nt.setAttribute("cellpadding", "4"); nt.setAttribute("style", "border-collapse:collapse;border:1pt solid #7f7f7f;margin:0");
      const tb = doc.createElement("tbody");
      rows.forEach((r) => { const nr = doc.createElement("tr"); [...r.children].forEach((c) => { const td = doc.createElement("td"); const head = c.tagName === "TH" || (r.parentElement && r.parentElement.tagName === "THEAD"); td.setAttribute("style", cell + (head ? ";background-color:#d9e2f3" : "")); td.innerHTML = head ? `<b>${c.innerHTML.trim()}</b>` : c.innerHTML.trim() || "&nbsp;"; nr.append(td); }); tb.append(nr); });
      nt.append(tb); t.replaceWith(nt);
    });
    // loose text and inline elements at the top level become one paragraph each run
    let run = null;
    [...b.childNodes].forEach((n) => { const isBlock = n.nodeType === 1 && n.matches(BLOCK + ",hr"); if (isBlock) { run = null; return; } if (n.nodeType === 3 && !n.nodeValue.trim() && !run) { n.remove(); return; } if (!run) { run = doc.createElement("p"); run.setAttribute("style", "margin:0"); n.before(run); } run.append(n); });
    // a displayed equation gets a paragraph of its own: split the paragraph around it (never a <p> inside a <span>)
    [...b.querySelectorAll('math[display="block"]')].forEach((m) => {
      const host = m.closest("p, li, td, th, blockquote");
      if (!host) { const p = doc.createElement("p"); m.before(p); p.append(m); return; }
      if (host.tagName !== "P") return; // inside a list item or a cell it stays inline
      let top = m; while (top.parentElement !== host) top = top.parentElement;
      const r1 = doc.createRange(); r1.setStart(host, 0); r1.setEndBefore(top); const a = r1.extractContents();
      const r2 = doc.createRange(); r2.setStartAfter(top); r2.setEnd(host, host.childNodes.length); const z = r2.extractContents();
      const mk = (frag) => { const p = doc.createElement("p"); ["style", "lang"].forEach((k) => { if (host.getAttribute(k)) p.setAttribute(k, host.getAttribute(k)); }); p.append(frag); return p; };
      const pm = mk(m); top.remove();
      host.replaceWith(...[mk(a), pm, mk(z)].filter((p) => p.textContent.trim() || p.querySelector("math, img")));
    });
    b.querySelectorAll("p").forEach((p) => { if (!p.textContent.trim() && !p.querySelector("math, img")) p.remove(); });
    markLanguage(b);
    return b.innerHTML.replace(new RegExp(`\\s*(</?(?:${BLOCK.replace(/,/g, "|")})\\b[^>]*>)\\s*`, "gi"), "$1");
  }
  function toOfficeHTML(html) { return `<div style="font-family:Calibri,'Segoe UI',sans-serif;font-size:11pt">${shape(mathToOffice(html))}</div>`; }
  // one line per paragraph / list item, formulas as $LaTeX$, never an empty line
  function toPlain(html) {
    const d = document.createElement("div"); d.innerHTML = html;
    d.querySelectorAll("button, select, input, textarea, script, style, svg, .sr-only, [hidden]").forEach((x) => x.remove());
    d.querySelectorAll(".katex-display").forEach((k) => { const a = k.querySelector("annotation"); k.replaceWith(document.createTextNode(a ? "$$" + a.textContent + "$$" : k.textContent)); });
    d.querySelectorAll(".katex").forEach((k) => { const a = k.querySelector("annotation"); k.replaceWith(document.createTextNode(a ? "$" + a.textContent + "$" : k.textContent)); });
    d.querySelectorAll("li").forEach((l) => l.prepend("• "));
    d.querySelectorAll("br").forEach((x) => x.replaceWith("\n"));
    d.querySelectorAll(BLOCK).forEach((x) => x.append("\n"));
    return d.textContent.replace(/\\\[([\s\S]+?)\\\]/g, "$$$$$1$$$$").replace(/\\\(([\s\S]+?)\\\)/g, "$$$1$$").replace(/[ \t]+\n/g, "\n").replace(/\n\s*\n+/g, "\n").trim();
  }
  async function copy(html) {
    const office = toOfficeHTML(html), plain = toPlain(html);
    try {
      if (window.ddNative && window.ddNative.copyRich) { await window.ddNative.copyRich(office, plain); return "rich"; }
      if (window.ClipboardItem && navigator.clipboard && navigator.clipboard.write) { await navigator.clipboard.write([new ClipboardItem({ "text/html": new Blob([office], { type: "text/html" }), "text/plain": new Blob([plain], { type: "text/plain" }) })]); return "rich"; }
    } catch (e) { /* falls back to text */ }
    await navigator.clipboard.writeText(plain);
    return "text";
  }
  window.DDOffice = { copy, toOfficeHTML, toPlain, texToMathML };
})();
