/* Delta Deck storage: IndexedDB key/value store with atomic multi-key writes.
   On first run it copies 1.0.0 data from localStorage (dd_global, each book's key, the AI cache).
   The localStorage originals are left in place, so 1.0.0 keeps working if someone goes back. */
(function () {
  "use strict";
  const DB = "deltadeck", STORE = "kv", VER = 1;
  let db = null;
  let fallback = false; // localStorage mode when IndexedDB is unavailable
  const cache = new Map();

  function open() {
    return new Promise((resolve, reject) => {
      if (!window.indexedDB) return reject(new Error("no indexedDB"));
      const r = indexedDB.open(DB, VER);
      r.onupgradeneeded = () => { r.result.createObjectStore(STORE); };
      r.onsuccess = () => resolve(r.result);
      r.onerror = () => reject(r.error);
      r.onblocked = () => reject(new Error("indexedDB blocked"));
    });
  }
  function readAll() {
    return new Promise((resolve, reject) => {
      const tx = db.transaction(STORE, "readonly");
      const st = tx.objectStore(STORE);
      const out = new Map();
      const cur = st.openCursor();
      cur.onsuccess = () => { const c = cur.result; if (c) { out.set(c.key, c.value); c.continue(); } };
      tx.oncomplete = () => resolve(out);
      tx.onerror = () => reject(tx.error);
    });
  }
  // Writes every entry of `obj` in one transaction: all or nothing.
  function putMany(obj) {
    const entries = Object.entries(obj);
    if (fallback) {
      const old = entries.map(([k]) => [k, localStorage.getItem("dd2:" + k)]);
      try { entries.forEach(([k, v]) => localStorage.setItem("dd2:" + k, JSON.stringify(v))); }
      catch (e) { old.forEach(([k, v]) => { try { v === null ? localStorage.removeItem("dd2:" + k) : localStorage.setItem("dd2:" + k, v); } catch (x) {} }); return Promise.reject(e); }
      entries.forEach(([k, v]) => cache.set(k, v));
      return Promise.resolve();
    }
    if (window.__ddFailWrites) return Promise.reject(new Error("simulated write failure"));
    return new Promise((resolve, reject) => {
      const tx = db.transaction(STORE, "readwrite");
      const st = tx.objectStore(STORE);
      entries.forEach(([k, v]) => st.put(v, k));
      tx.oncomplete = () => { entries.forEach(([k, v]) => cache.set(k, v)); resolve(); };
      tx.onerror = () => reject(tx.error || new Error("write failed"));
      tx.onabort = () => reject(tx.error || new Error("write aborted"));
    });
  }
  function del(keys) {
    if (fallback) { keys.forEach((k) => { localStorage.removeItem("dd2:" + k); cache.delete(k); }); return Promise.resolve(); }
    return new Promise((resolve, reject) => {
      const tx = db.transaction(STORE, "readwrite");
      keys.forEach((k) => tx.objectStore(STORE).delete(k));
      tx.oncomplete = () => { keys.forEach((k) => cache.delete(k)); resolve(); };
      tx.onerror = () => reject(tx.error);
    });
  }

  function legacyJSON(key) { try { const v = localStorage.getItem(key); return v ? JSON.parse(v) : null; } catch (e) { return null; } }

  async function init(bookStoreKeys) {
    try { db = await open(); const all = await readAll(); all.forEach((v, k) => cache.set(k, v)); }
    catch (e) {
      fallback = true;
      for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (k && k.startsWith("dd2:")) { try { cache.set(k.slice(4), JSON.parse(localStorage.getItem(k))); } catch (x) {} } }
    }
    if (!cache.get("meta")) {
      // migrate 1.0.0 localStorage data once
      const put = { meta: { schema: 2, created: Date.now(), migratedFrom: null } };
      const g = legacyJSON("dd_global");
      const found = [];
      if (g) { put.global = g; found.push("dd_global"); }
      Object.entries(bookStoreKeys).forEach(([code, key]) => { const s = legacyJSON(key); if (s) { put["book:" + code] = s; found.push(key); } });
      const ai = legacyJSON("neftci_ai_v1"); if (ai) { put.ai = ai; found.push("neftci_ai_v1"); }
      // 1.0.0 kept the language/theme inside the first book's settings before dd_global existed
      if (!put.global) { const first = Object.values(put).find((v) => v && v.settings && v.settings.lang); if (first) put.global = { lang: first.settings.lang, theme: first.settings.theme }; }
      if (found.length) put.meta.migratedFrom = { source: "localStorage (1.0.0)", keys: found, at: Date.now() };
      await putMany(put);
    }
    return { mode: fallback ? "localStorage" : "indexedDB", meta: cache.get("meta") };
  }

  window.DDStore = {
    init,
    get: (k) => cache.get(k),
    putMany,
    put: (k, v) => putMany({ [k]: v }),
    del,
    keys: () => Array.from(cache.keys()),
    mode: () => (fallback ? "localStorage" : "indexedDB"),
  };
})();
