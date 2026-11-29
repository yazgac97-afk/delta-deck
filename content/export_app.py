"""Export cards (TR from cards/, EN from cards_en/) + diagrams into the desktop app.

Usage: python3 export_app.py [app_dir]
cards_en/chNN.py defines TITLE (str) and EN = {card_id: {"q":..., "a":..., "ex":...}}.
Diagram text is English in both languages (terms stay English).
"""
import importlib.util, glob, json, os, re, shutil, sys
import build

ROOT = os.path.dirname(os.path.abspath(__file__))
_REPO_APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "app")
APP = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("DD_APP") or (_REPO_APP if os.path.isdir(_REPO_APP) else "/home/claude/neftci_app")
IMG = os.path.join(APP, "assets", "img")
os.makedirs(IMG, exist_ok=True)

TYPES = {
    "atom": {"en": "Atomic", "tr": "Atomik", "color": "#475467"},
    "diyagram": {"en": "Blind diagram", "tr": "Kör diyagram", "color": "#1a7f37"},
    "denklem": {"en": "Contractual equation", "tr": "Kontrat denklemi", "color": "#175cd3"},
    "formul": {"en": "Derive the formula", "tr": "Formülü türet", "color": "#6941c6"},
    "kullanim": {"en": "Who uses it / why", "tr": "Kim / neden kullanır", "color": "#b54708"},
    "uygulama": {"en": "Turkey application", "tr": "Türkiye uygulaması", "color": "#c11574"},
    "zorlayici": {"en": "Forcing question", "tr": "Zorlayıcı soru", "color": "#b42318"},
    "varyasyon": {"en": "Variation", "tr": "Varyasyon", "color": "#0e9384"},
}
DEFAULT_A = {
    "tr": "Çizimini aşağıdaki diyagramla karşılaştır: yön, tarih, tutar, hangisi bilinmiyor?",
    "en": "Compare your sketch with the diagram below: direction, date, amount, and which flows are unknown today?",
}


def load_en(no):
    p = os.path.join(ROOT, "cards_en", f"ch{no:02d}.py")
    if not os.path.exists(p):
        return None, {}, {}
    spec = importlib.util.spec_from_file_location(f"en{no}", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return getattr(m, "TITLE", None), getattr(m, "EN", {}), getattr(m, "DIAG_TEXT", {})


def tr_obj(o, pairs):
    if isinstance(o, str):
        for a, b in pairs:
            o = o.replace(a, b)
        return o
    if isinstance(o, tuple):
        return tuple(tr_obj(x, pairs) for x in o)
    if isinstance(o, list):
        return [tr_obj(x, pairs) for x in o]
    if isinstance(o, dict):
        return {k: tr_obj(v, pairs) for k, v in o.items()}
    return o


def render_en(name, spec, pairs):
    fn = f"neftci_{name}.png"
    path = os.path.join(IMG, fn)
    spec = tr_obj(spec, pairs)
    if isinstance(spec, tuple) and spec[0] == "eq":
        build.draw_equation(path, spec[1], spec[2])
    elif isinstance(spec, tuple) and spec[0] == "payoff":
        build.draw_payoff(path, spec[1])
    elif isinstance(spec, tuple) and spec[0] == "tree":
        build.draw_tree(path, spec[1])
    else:
        build.draw_cf(path, spec)
    return fn


SRC_EN = [(r"^s\. ", "p. "), (r"denklem", "eq."), (r"Şekil", "Figure"), (r"dipnot", "footnote"), (r"Tablo", "Table"),
          (r"Ek ", "Appendix "), (r"Vaka", "Case"), (r"Alıştırma", "Exercise"), (r"Kutu", "Box"), (r"kitap geneli", "whole book"), (r"Bölüm", "Ch."), (r"Sonuç", "Result"), (r"Mayıs", "May"), (r"Ocak", "January"), (r"Haziran", "June"), (r"Kasım", "November"), (r"tablo", "table")]


def src_en(s):
    for a, b in SRC_EN:
        s = re.sub(a, b, s)
    return s


_MATH = re.compile(r"(\\\(.*?\\\)|\\\[.*?\\\])", re.S)


def load_deep(no):
    p = os.path.join(ROOT, "deep", f"ch{no:02d}.py")
    if not os.path.exists(p):
        return {}
    spec = importlib.util.spec_from_file_location(f"deep{no}", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.DEEP


def fix_deep(d):
    out = {}
    for lang, sec in d.items():
        o = {}
        for k, v in sec.items():
            if k == "sym":
                o[k] = [[a, fix_text(b)] for a, b in v]
            elif k == "steps":
                o[k] = [fix_text(x) for x in v]
            else:
                o[k] = fix_text(v)
        out[lang] = o
    return out


def fix_text(s):
    """Escape stray '<' for innerHTML and turn \\$ into $ outside math (KaTeX auto-render has no escapes)."""
    if not s:
        return s
    s = build.esc_lt(s)
    parts = _MATH.split(s)
    return "".join(p if i % 2 else p.replace("\\$", "$") for i, p in enumerate(parts))


def main():
    chapters, missing, ndeep = [], 0, 0
    for mod in build.load_chapters():
        ch = mod.CHAPTER
        title_en, en, dtext = load_en(ch["no"])
        deep = load_deep(ch["no"])
        pairs = sorted(dtext.items(), key=lambda kv: -len(kv[0]))
        diags = {name: (render_en(name, spec, pairs),) for name, spec in getattr(mod, "DIAGRAMS", {}).items()}
        cards = []
        for c in mod.CARDS:
            e = en.get(c["id"], {})
            if not e:
                missing += 1
            img = diags[c["img"]][0] if c.get("img") else None
            card = {
                "id": c["id"], "t": c["t"], "src": {"tr": c.get("src", ""), "en": src_en(c.get("src", ""))}, "img": img,
                "q": {"tr": c["q"], "en": e.get("q")},
                "a": {"tr": c.get("a", DEFAULT_A["tr"]), "en": e.get("a", DEFAULT_A["en"] if e and "a" not in c else None)},
                "ex": {"tr": c.get("ex", ""), "en": e.get("ex", "" if not c.get("ex") else None)},
            }
            for k in ("q", "a", "ex"):
                card[k] = {lang: fix_text(v) for lang, v in card[k].items()}
            if c["id"] in deep:
                card["d"] = fix_deep(deep[c["id"]])
                ndeep += 1
            cards.append(card)
        chapters.append({"no": ch["no"], "pages": ch.get("pages", ""),
                         "title": {"tr": ch["title"], "en": title_en}, "cards": cards})
    data = {"book": "Neftci, Principles of Financial Engineering (2nd ed.)", "types": TYPES, "chapters": chapters}
    with open(os.path.join(APP, "data", "cards.js"), "w", encoding="utf-8") as f:
        f.write("window.NEFTCI_DATA = ")
        json.dump(data, f, ensure_ascii=False)
        f.write(";\n")
    n = sum(len(c["cards"]) for c in chapters)
    print(f"exported {n} cards in {len(chapters)} chapters; EN missing for {missing}; deep dive on {ndeep}")


if __name__ == "__main__":
    os.makedirs(os.path.join(APP, "data"), exist_ok=True)
    main()
