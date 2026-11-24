const { app, BrowserWindow, Menu, shell, ipcMain, safeStorage, net } = require("electron");
const path = require("path");
const fs = require("fs");

// Keep using the old data folder so progress, AI answers and the API key survive the rename.
try { app.setPath("userData", path.join(app.getPath("appData"), "Neftci PFE")); } catch (e) {}

function createWindow() {
  const win = new BrowserWindow({
    width: 1280,
    height: 860,
    minWidth: 900,
    minHeight: 600,
    title: "Delta Deck",
    icon: path.join(__dirname, "assets", "icon.png"),
    backgroundColor: "#0f1115",
    webPreferences: { contextIsolation: true, nodeIntegration: false, sandbox: true, preload: path.join(__dirname, "preload.js") },
  });
  Menu.setApplicationMenu(null);
  win.loadFile(path.join(__dirname, "index.html"));
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (/^https?:\/\//i.test(url)) shell.openExternal(url);
    return { action: "deny" };
  });
  win.webContents.on("will-navigate", (e, url) => {
    if (/^https?:\/\//i.test(url)) { e.preventDefault(); shell.openExternal(url); }
  });
}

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
function writeKey(k) {
  if (!k) { try { fs.unlinkSync(keyFile()); } catch (e) {} return; }
  const data = safeStorage.isEncryptionAvailable() ? safeStorage.encryptString(k) : Buffer.from("PLAIN:" + k, "utf8");
  fs.writeFileSync(keyFile(), data);
}
const status = () => { const k = readKey(); return k ? { has: true, tail: k.slice(-4) } : { has: false }; };

ipcMain.handle("ai:keyStatus", () => status());
ipcMain.handle("ai:setKey", (_e, k) => { writeKey(String(k || "").trim()); return status(); });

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
