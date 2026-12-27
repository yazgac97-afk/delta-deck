// Bridges the page and the main process. The API key never reaches the page: it is stored with the
// OS-backed safeStorage (DPAPI on Windows) and used only in the main process.
const { contextBridge, ipcRenderer } = require("electron");

const listeners = new Map();
ipcRenderer.on("ai:event", (_e, m) => {
  const f = listeners.get(m.id);
  if (f) f(m.type, m.data);
  if (m.type === "done" || m.type === "error") listeners.delete(m.id);
});

contextBridge.exposeInMainWorld("neftciAI", {
  keyStatus: () => ipcRenderer.invoke("ai:keyStatus"),
  setKey: (k, allowPlain) => ipcRenderer.invoke("ai:setKey", k, !!allowPlain),
  start: (id, body, cb) => { listeners.set(id, cb); ipcRenderer.send("ai:start", { id, body }); },
  abort: (id) => ipcRenderer.send("ai:abort", id),
  models: () => ipcRenderer.invoke("ai:models"),
});

contextBridge.exposeInMainWorld("ddNative", {
  saveFile: (name, text) => ipcRenderer.invoke("dd:saveFile", { name, text }),
  copyRich: (html, text) => ipcRenderer.invoke("dd:copyRich", { html, text }),
  openFile: () => ipcRenderer.invoke("dd:openFile"),
  version: ipcRenderer.sendSync("dd:version"),
});
