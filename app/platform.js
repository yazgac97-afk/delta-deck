/* Platform bridge: Electron (preload `neftciAI` + `ddNative`), Android (Capacitor plugins) or plain web.
   Exposes window.DDPlatform with file save/open, AI bridge selection and the Back action hook. */
(function () {
  "use strict";
  const cap = window.Capacitor && window.Capacitor.isNativePlatform && window.Capacitor.isNativePlatform() ? window.Capacitor : null;
  const kind = window.ddNative ? "electron" : cap ? "android" : "web";
  const plugin = (name) => { if (!cap) return null; try { return (cap.Plugins && cap.Plugins[name]) || (cap.registerPlugin ? cap.registerPlugin(name) : null); } catch (e) { return null; } };

  // ---- AI bridge on Android: native plugin keeps the key in the Android Keystore and makes the HTTPS call ----
  if (kind === "android" && !window.neftciAI) {
    const P = plugin("DeltaAI");
    if (P) {
      const subs = new Map();
      P.addListener("aiEvent", (m) => { const f = subs.get(m.id); if (f) f(m.type, m.data); if (m.type === "done" || m.type === "error") subs.delete(m.id); });
      window.neftciAI = {
        keyStatus: () => P.keyStatus(),
        setKey: (k) => P.setKey({ key: k || "" }),
        start: (id, body, cb) => { subs.set(id, cb); P.start({ id, body: JSON.stringify(body) }).catch((e) => cb("error", { message: String((e && e.message) || e) })); },
        abort: (id) => P.abort({ id }),
        models: () => P.models().then((r) => r && r.models ? r.models : []),
      };
    }
  }

  function download(name, text) {
    const blob = new Blob([text], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob); a.download = name;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 2000);
    return Promise.resolve({ ok: true, where: name });
  }
  async function saveFile(name, text) {
    if (kind === "electron" && window.ddNative.saveFile) return window.ddNative.saveFile(name, text);
    if (kind === "android") {
      const FS = plugin("Filesystem"), Share = plugin("Share");
      if (FS && Share) {
        const r = await FS.writeFile({ path: name, data: text, directory: "CACHE", encoding: "utf8" });
        await Share.share({ title: name, url: r.uri, dialogTitle: name });
        return { ok: true, where: "share" };
      }
    }
    return download(name, text);
  }
  function pickFile() {
    if (kind === "electron" && window.ddNative.openFile) return window.ddNative.openFile();
    return new Promise((resolve) => {
      const inp = document.createElement("input");
      inp.type = "file"; inp.accept = "application/json,.json";
      inp.onchange = () => {
        const f = inp.files && inp.files[0];
        if (!f) return resolve(null);
        const r = new FileReader();
        r.onload = () => resolve({ name: f.name, text: String(r.result) });
        r.onerror = () => resolve(null);
        r.readAsText(f);
      };
      inp.click();
    });
  }
  let backHandler = null;
  if (kind === "android") {
    const App = plugin("App");
    if (App) App.addListener("backButton", () => { if (!(backHandler && backHandler())) App.minimizeApp ? App.minimizeApp() : App.exitApp(); });
  }
  window.DDPlatform = {
    kind,
    saveFile, pickFile,
    onBack(fn) { backHandler = fn; },
    appVersion: () => (window.ddNative && window.ddNative.version) || (window.DD_META && window.DD_META.version) || "",
  };
})();
