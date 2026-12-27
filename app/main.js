const { app, BrowserWindow, Menu, shell, ipcMain, safeStorage, net, dialog, clipboard } = require("electron");
const path = require("path");
const fs = require("fs");

// Keep using the old data folder so progress, AI answers and the API key survive the rename.
try { app.setPath("userData", path.join(app.getPath("appData"), "Neftci PFE")); } catch (e) {}

const smokeArg = process.argv.find((a) => a.startsWith("--smoke-test"));
const smokeOut = smokeArg ? (smokeArg.split("=")[1] || path.join(app.getPath("temp"), "delta-deck-smoke.json")) : null;
if (smokeOut) { try { app.setPath("userData", path.join(app.getPath("temp"), "delta-deck-smoke-profile")); } catch (e) {} }

function createWindow() {
  const win = new BrowserWindow({
    width: 1440,
    height: 900,
    minWidth: 360,
    minHeight: 480,
    show: !smokeOut,
    title: "Delta Deck",
    icon: path.join(__dirname, "assets", process.platform === "win32" ? "icon.ico" : "icon.png"), // Windows: the same picture as the .exe (taskbar, Alt+Tab)
    backgroundColor: "#0f1115",
    webPreferences: { contextIsolation: true, nodeIntegration: false, sandbox: true, preload: path.join(__dirname, "preload.js") },
  });
  Menu.setApplicationMenu(null);
  win.loadFile(path.join(__dirname, "index.html"));
  if (smokeOut) runSmoke(win);
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (/^https?:\/\//i.test(url)) shell.openExternal(url);
    return { action: "deny" };
  });
  win.webContents.on("will-navigate", (e, url) => {
    if (/^https?:\/\//i.test(url)) { e.preventDefault(); shell.openExternal(url); }
  });
}

// ---------- packaged-app smoke test: `Delta Deck.exe --smoke-test=out.json` ----------
function runSmoke(win) {
  const errors = [];
  win.webContents.on("console-message", (ev) => { if (ev.level === "error" || ev.level === 3) errors.push(ev.message); });
  win.webContents.on("did-finish-load", async () => {
    let result = { ok: false };
    try {
      await new Promise((r) => setTimeout(r, 2500));
      result = await win.webContents.executeJavaScript(`(async () => {
        const out = { books: (window.DD_BOOKS || []).length, cards: (window.DD_BOOKS || []).reduce((a, b) => a + b.data.chapters.reduce((x, c) => x + c.cards.length, 0), 0), mathErrors: [] };
        window.__ddMathErrors = out.mathErrors;
        out.route0 = window.__dd && window.__dd.route();
        window.__dd.go("study"); await new Promise((r) => setTimeout(r, 400));
        out.question = !!document.querySelector(".question");
        document.querySelector("#revealBtn") && document.querySelector("#revealBtn").click(); await new Promise((r) => setTimeout(r, 400));
        out.grades = document.querySelectorAll(".grade").length;
        const before = Object.keys(window.__dd.state().cards).length;
        document.querySelector(".grade[data-grade='3']").click(); await new Promise((r) => setTimeout(r, 600));
        out.graded = Object.keys(window.__dd.state().cards).length - before;
        out.katex = document.querySelectorAll(".katex").length;
        out.storage = window.DDStore && window.DDStore.mode();
        out.version = window.DDPlatform && window.DDPlatform.appVersion();
        return out;
      })()`);
      result.ok = result.books === 8 && result.question && result.grades === 4 && result.graded === 1 && errors.length === 0;
    } catch (e) { result.error = String(e && e.message || e); }
    result.consoleErrors = errors;
    try { fs.writeFileSync(smokeOut, JSON.stringify(result, null, 1)); } catch (e) {}
    app.exit(result.ok ? 0 : 1);
  });
}

// ---------- native file dialogs for backup export/import ----------
// 1.8.1: rich copy for OneNote / Word (Windows CF_HTML via Electron, so the MathML equations arrive intact)
ipcMain.handle("dd:copyRich", (_e, { html, text }) => { clipboard.write({ html: String(html || ""), text: String(text || "") }); return true; });
ipcMain.handle("dd:saveFile", async (e, { name, text }) => {
  const win = BrowserWindow.fromWebContents(e.sender);
  const r = await dialog.showSaveDialog(win, { defaultPath: path.join(app.getPath("documents"), name), filters: [{ name: "Delta Deck backup", extensions: ["json"] }] });
  if (r.canceled || !r.filePath) return { ok: false };
  fs.writeFileSync(r.filePath, text, "utf8");
  return { ok: true, where: r.filePath };
});
ipcMain.handle("dd:openFile", async (e) => {
  const win = BrowserWindow.fromWebContents(e.sender);
  const r = await dialog.showOpenDialog(win, { properties: ["openFile"], filters: [{ name: "Delta Deck backup", extensions: ["json"] }] });
  if (r.canceled || !r.filePaths[0]) return null;
  const f = r.filePaths[0];
  if (fs.statSync(f).size > 200 * 1024 * 1024) throw new Error("file too large");
  return { name: path.basename(f), text: fs.readFileSync(f, "utf8") };
});
ipcMain.on("dd:version", (e) => { e.returnValue = app.getVersion(); });

// ---------- AI (Claude API) ----------
const API_URL = process.env.NEFTCI_AI_URL || "https://api.anthropic.com/v1/messages";
const keyFile = () => path.join(app.getPath("userData"), "ai-key.bin");

function readKey() {
  try {
    const b = fs.readFileSync(keyFile());
    if (b.length && b[0] === 0x50 && b.slice(0, 6).toString() === "PLAIN:") return b.slice(6).toString("utf8");
    return safeStorage.decryptString(b);
  } catch (e) { return null; }
}
// The key is stored encrypted by the OS (DPAPI on Windows). If the OS cannot encrypt, nothing is written
// unless the user explicitly accepts an unencrypted file (audit A-13).
function writeKey(k, allowPlain) {
  if (!k) { try { fs.unlinkSync(keyFile()); } catch (e) {} return true; }
  if (!safeStorage.isEncryptionAvailable() && !allowPlain) return false;
  const data = safeStorage.isEncryptionAvailable() ? safeStorage.encryptString(k) : Buffer.from("PLAIN:" + k, "utf8");
  fs.writeFileSync(keyFile(), data);
  return true;
}
function isPlain() { try { const b = fs.readFileSync(keyFile()); return b.length > 6 && b.slice(0, 6).toString() === "PLAIN:"; } catch (e) { return false; } }
const status = () => { const k = readKey(); return k ? { has: true, tail: k.slice(-4), plain: isPlain() } : { has: false }; };

ipcMain.handle("ai:keyStatus", () => status());
ipcMain.handle("ai:setKey", (_e, k, allowPlain) => { const ok = writeKey(String(k || "").trim(), !!allowPlain); return ok ? status() : Object.assign(status(), { error: "no-encryption" }); });

ipcMain.handle("ai:models", async () => {
  const key = readKey();
  if (!key) return { message: "no key" };
  try {
    const r = await net.fetch("https://api.anthropic.com/v1/models?limit=100", { headers: { "x-api-key": key, "anthropic-version": "2023-06-01" } });
    const j = await r.json();
    if (!r.ok) return { message: (j.error && j.error.message) || "HTTP " + r.status };
    return (j.data || []).map((m) => ({ id: m.id, display_name: m.display_name }));
  } catch (e) { return { message: String(e.message || e) }; }
});

const running = new Map();
ipcMain.on("ai:abort", (_e, id) => { const c = running.get(id); if (c) c.abort(); });
ipcMain.on("ai:start", async (e, { id, body }) => {
  const wc = e.sender;
  const send = (type, data) => { if (!wc.isDestroyed()) wc.send("ai:event", { id, type, data }); };
  const key = readKey();
  if (!key) return send("error", { code: "nokey" });
  const ac = new AbortController();
  running.set(id, ac);
  try {
    const r = await net.fetch(API_URL, {
      method: "POST",
      signal: ac.signal,
      headers: { "content-type": "application/json", "x-api-key": key, "anthropic-version": "2023-06-01" },
      body: JSON.stringify(Object.assign({}, body, { stream: true })),
    });
    if (!r.ok) {
      let msg = "";
      try { const j = await r.json(); msg = (j.error && j.error.message) || ""; } catch (x) {}
      return send("error", { status: r.status, message: msg });
    }
    const reader = r.body.getReader();
    const dec = new TextDecoder();
    let buf = "";
    const handle = (ev) => {
      switch (ev.type) {
        case "content_block_start": {
          const b = ev.content_block || {};
          if (b.type === "server_tool_use") send("search", (b.input && b.input.query) || "");
          else if (b.type === "web_search_tool_result" && Array.isArray(b.content))
            send("results", b.content.filter((x) => x && x.url).map((x) => ({ url: x.url, title: x.title })));
          break;
        }
        case "content_block_delta": {
          const d = ev.delta || {};
          if (d.type === "text_delta") send("text", d.text);
          else if (d.type === "citations_delta" && d.citation && d.citation.url) send("cite", { url: d.citation.url, title: d.citation.title });
          break;
        }
        case "message_delta":
          if (ev.delta && ev.delta.stop_reason) send("stop", ev.delta.stop_reason);
          break;
        case "error":
          send("error", { message: (ev.error && ev.error.message) || "stream error" });
          break;
      }
    };
    for (;;) {
      const { done, value } = await reader.read();
      if (done) break;
      buf += dec.decode(value, { stream: true }).replace(/\r\n/g, "\n");
      let i;
      while ((i = buf.indexOf("\n\n")) >= 0) {
        const chunk = buf.slice(0, i);
        buf = buf.slice(i + 2);
        const data = chunk.split("\n").filter((l) => l.startsWith("data:")).map((l) => l.slice(5).trim()).join("");
        if (!data) continue;
        try { handle(JSON.parse(data)); } catch (x) {}
      }
    }
    send("done", {});
  } catch (err) {
    const aborted = err && err.name === "AbortError";
    send("error", { aborted, message: aborted ? "aborted" : String((err && err.message) || err) });
  } finally {
    running.delete(id);
  }
});

app.whenReady().then(() => {
  createWindow();
  app.on("activate", () => {
    if (BrowserWindow.getAllWindows().length === 0) createWindow();
  });
});

app.on("window-all-closed", () => {
  if (process.platform !== "darwin") app.quit();
});
