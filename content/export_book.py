"""Export one of the non-PFE books into the desktop app as data/<code>.js.

Usage: python3 export_book.py <code> [app_dir]

Book folder: books/<code>/
  meta.py   BOOK = {code, short, cite, year, prompt, sub:{en,tr}, mtitle:{en,tr}, mnote:{en,tr}?, types:[keys]?}
  chNN.py   CHAPTER = {"no", "pages", "title": {"tr","en"}, "label": {"tr","en"}?, "short": str?}
            DIAGRAMS = {name: ("payoff", spec) | ("eq", specs, ops) | ("tree", spec) | cf spec}   (English text)
            CARDS = [dict(id, t, src, q=(tr, en), a=(tr, en), ex=(tr, en)?, img=name?, d={"tr": {...}, "en": {...}}?)]
src is the book page as a string, e.g. "23" or "23–24 (Table 2.1)"; it is shown as "s. 23" / "p. 23".
"""
import importlib.util, glob, json, os, re, sys
import build
from export_app import TYPES, fix_text, fix_deep, src_en

ROOT = os.path.dirname(os.path.abspath(__file__))


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def render(code, name, spec, img_dir):
    fn = f"{code}_{name}.png"
    path = os.path.join(img_dir, fn)
    if isinstance(spec, tuple) and spec[0] == "eq":
        build.draw_equation(path, spec[1], spec[2])
    elif isinstance(spec, tuple) and spec[0] == "payoff":
        build.draw_payoff(path, spec[1])
    elif isinstance(spec, tuple) and spec[0] == "tree":
        build.draw_tree(path, spec[1])
    else:
        build.draw_cf(path, spec)
    return fn


def pair(v):
    if v is None:
        return {"tr": "", "en": ""}
    if isinstance(v, (tuple, list)):
        return {"tr": v[0], "en": v[1]}
    return {"tr": v, "en": v}


def main(code, app):
    bdir = os.path.join(ROOT, "books", code)
    meta = load(os.path.join(bdir, "meta.py"), f"meta_{code}").BOOK
    img_dir = os.path.join(app, "assets", "img")
    os.makedirs(img_dir, exist_ok=True)
    chapters, seen, problems, ndeep = [], set(), [], 0
    for p in sorted(glob.glob(os.path.join(bdir, "ch*.py"))):
        m = load(p, f"{code}_{os.path.basename(p)[:-3]}")
        ch = m.CHAPTER
        diags = {n: render(code, n, s, img_dir) for n, s in getattr(m, "DIAGRAMS", {}).items()}
        cards = []
        for c in m.CARDS:
            cid = c["id"]
            if cid in seen:
                problems.append(f"duplicate id {cid}")
            seen.add(cid)
            if c["t"] not in TYPES:
                problems.append(f"{cid}: unknown type {c['t']}")
            src = "s. " + c.get("src", "") if c.get("src") else ""
            card = {"id": cid, "t": c["t"], "src": {"tr": src, "en": src_en(src)},
                    "img": diags[c["img"]] if c.get("img") else None,
                    "q": pair(c["q"]), "a": pair(c["a"]), "ex": pair(c.get("ex"))}
            for k in ("q", "a", "ex"):
                card[k] = {lang: fix_text(v) for lang, v in card[k].items()}
            if c.get("d"):
                for sec in c["d"].values():  # symbols are raw LaTeX; the app adds the delimiters
                    if sec.get("sym"):
                        sec["sym"] = [[re.sub(r"^\\\(|\\\)$", "", a.strip()), b] for a, b in sec["sym"]]
                card["d"] = fix_deep(c["d"])
                ndeep += 1
            else:
                problems.append(f"{cid}: no deep dive")
            cards.append(card)
        out = {"no": ch["no"], "pages": ch.get("pages", ""), "title": ch["title"], "cards": cards}
        for k in ("label", "short"):
            if ch.get(k):
                out[k] = ch[k]
        chapters.append(out)
    types = {k: TYPES[k] for k in meta.get("types", TYPES.keys())}
    reg = {k: v for k, v in meta.items() if k != "types"}
    reg["store"] = f"dd_{code}_v1"
    reg["data"] = {"book": meta["short"], "types": types, "chapters": chapters}
    with open(os.path.join(app, "data", f"{code}.js"), "w", encoding="utf-8") as f:
        f.write("(window.DD_BOOKS = window.DD_BOOKS || []).push(")
        json.dump(reg, f, ensure_ascii=False)
        f.write(");\n")
    # make sure index.html loads it, after books.js and before srs.js
    idx = os.path.join(app, "index.html")
    html = open(idx, encoding="utf-8").read()
    tag = f'  <script src="data/{code}.js"></script>\n'
    if tag not in html:
        html = html.replace('  <script src="srs.js"></script>', tag + '  <script src="srs.js"></script>')
        open(idx, "w", encoding="utf-8").write(html)
    n = sum(len(c["cards"]) for c in chapters)
    print(f"{code}: exported {n} cards in {len(chapters)} chapters; deep dive on {ndeep}")
    for pr in problems[:30]:
        print("  !", pr)


if __name__ == "__main__":
    _repo_app = os.path.join(ROOT, "..", "app")
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else os.environ.get("DD_APP") or (_repo_app if os.path.isdir(_repo_app) else "/home/claude/neftci_app"))
