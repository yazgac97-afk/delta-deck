// Copies the shared web core (app/) into mobile/www for Capacitor. Desktop-only files are left out.
const fs = require("fs");
const path = require("path");
const SRC = path.join(__dirname, "..", "..", "app");
const OUT = path.join(__dirname, "..", "www");
const SKIP = new Set(["main.js", "preload.js", "package.json", "package-lock.json", "node_modules", "dist"]);
fs.rmSync(OUT, { recursive: true, force: true });
function copy(src, dst) {
  const st = fs.statSync(src);
  if (st.isDirectory()) { fs.mkdirSync(dst, { recursive: true }); for (const f of fs.readdirSync(src)) if (!SKIP.has(f) && !f.endsWith(".zip")) copy(path.join(src, f), path.join(dst, f)); }
  else fs.copyFileSync(src, dst);
}
copy(SRC, OUT);
// Capacitor injects its bridge (native-bridge.js) automatically; the CSP must allow it and the https://localhost origin.
const idx = path.join(OUT, "index.html");
let html = fs.readFileSync(idx, "utf8");
html = html.replace("connect-src 'self'", "connect-src 'self' https://localhost capacitor://localhost");
fs.writeFileSync(idx, html);
const n = (d) => fs.readdirSync(d, { withFileTypes: true }).reduce((a, e) => a + (e.isDirectory() ? n(path.join(d, e.name)) : 1), 0);
console.log("www ready:", n(OUT), "files");
