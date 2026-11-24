import re
"""Build the Neftci PFE (2nd ed.) Anki deck from cards/chXX.py modules.

Usage: python3 build.py [out.apkg]
Each chapter module defines CHAPTER (dict), DIAGRAMS (dict name -> spec), CARDS (list of dict).
Card dict keys: id, t (type), q, a, src (page ref), img (diagram name or None), ex (extra, optional)
"""
import importlib.util, os, sys, glob, html
import genanki
from cfdiag import draw_cf, draw_equation, draw_payoff, draw_tree

ROOT = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(ROOT, "media")
os.makedirs(MEDIA, exist_ok=True)

TYPE_LABEL = {
    "atom": ("Atomik", "#475467"),
    "diyagram": ("Kör diyagram", "#1a7f37"),
    "denklem": ("Kontrat denklemi", "#175cd3"),
    "formul": ("Formül türet", "#6941c6"),
    "kullanim": ("Kim / neden kullanır", "#b54708"),
    "uygulama": ("Türkiye uygulaması", "#c11574"),
    "zorlayici": ("Zorlayıcı soru", "#b42318"),
    "varyasyon": ("Varyasyon", "#0e9384"),
}

CSS = r"""
.card { font-family: -apple-system, "Segoe UI", Roboto, Arial, sans-serif; font-size: 18px;
        line-height: 1.45; color: #111; background: #fff; text-align: left; padding: 6px 10px; }
.nightMode.card, .night_mode .card { color: #eee; background: #1e1e1e; }
.badge { display: inline-block; font-size: 12px; font-weight: 600; color: #fff; padding: 2px 8px;
         border-radius: 10px; margin-right: 6px; }
.chap { font-size: 12px; color: #667085; }
.q { margin-top: 10px; font-weight: 500; }
.a { margin-top: 6px; }
.src { margin-top: 14px; font-size: 12px; color: #667085; }
.ex { margin-top: 10px; font-size: 15px; color: #344054; border-left: 3px solid #d0d5dd; padding-left: 8px; }
.nightMode .ex { color: #cfd4dc; }
img { max-width: 100%; height: auto; margin-top: 8px; border-radius: 4px; }
hr#answer { margin: 12px 0; }
ul, ol { margin: 4px 0 4px 18px; padding: 0; }
"""

MODEL = genanki.Model(
    1607392319,  # fixed id: keep stable across versions
    "Neftci PFE Kart",
    fields=[{"name": "Soru"}, {"name": "Cevap"}, {"name": "Diyagram"}, {"name": "Ek"},
            {"name": "Kaynak"}, {"name": "Tur"}, {"name": "TurRenk"}, {"name": "Bolum"},
            {"name": "KartID"}],
    templates=[{
        "name": "Kart",
        "qfmt": ('<span class="badge" style="background:{{TurRenk}}">{{Tur}}</span>'
                 '<span class="chap">{{Bolum}}</span><div class="q">{{Soru}}</div>'),
        "afmt": ('{{FrontSide}}<hr id="answer"><div class="a">{{Cevap}}</div>'
                 '{{#Diyagram}}<div>{{Diyagram}}</div>{{/Diyagram}}'
                 '{{#Ek}}<div class="ex">{{Ek}}</div>{{/Ek}}'
                 '<div class="src">Neftci, PFE 2. baskı · {{Kaynak}} · {{KartID}}</div>'),
    }],
    css=CSS,
)

DECK_ROOT = "Neftci PFE"
DECK_DESC = (
    "<b>Günlük rutin (15–20 dk):</b> Üst desteyi (Neftci PFE) çalış; Anki alt destelerden kartları "
    "karıştırarak getirir (interleaving).<br>"
    "<b>Kör diyagram kartları:</b> Önce boş kâğıda çiz, sonra çevir. Ok yukarı = nakit girişi, aşağı = çıkış, "
    "kesikli ok = bugün bilinmeyen (rastgele) tutar.<br>"
    "<b>Haftalık:</b> 'Türkiye uygulaması' kartları açık uçludur; gerçek bir işlemi Neftci diliyle ayrıştır.<br>"
    "<b>Zorlayıcı sorular:</b> Bir bölümün tamamını tek soruya indirir (Nielsen)."
)


def load_chapters():
    mods = []
    for p in sorted(glob.glob(os.path.join(ROOT, "cards", "ch*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        mods.append(m)
    return mods


def render_diagrams(mod):
    out = {}
    for name, spec in getattr(mod, "DIAGRAMS", {}).items():
        fn = f"neftci_{name}.png"
        path = os.path.join(MEDIA, fn)
        if isinstance(spec, tuple) and spec[0] == "eq":
            draw_equation(path, spec[1], spec[2])
        elif isinstance(spec, tuple) and spec[0] == "payoff":
            draw_payoff(path, spec[1])
        elif isinstance(spec, tuple) and spec[0] == "tree":
            draw_tree(path, spec[1])
        else:
            draw_cf(path, spec)
        out[name] = (fn, path)
    return out


_OK_TAGS = r"(?:/?(?:b|i|u|br|sub|sup|span|div|ol|ul|li|img|table|tr|td|th)\b)"


def esc_lt(v):
    """Escape '<' that does not open an allowed HTML tag (e.g. 'α < 1', 't0<t1')."""
    return re.sub(r"<(?!" + _OK_TAGS + r")", "&lt;", v)


def build(out_path):
    root = genanki.Deck(2059400000, DECK_ROOT, description=DECK_DESC)
    decks, media_files, seen = [root], [], set()
    total = 0
    for i, mod in enumerate(load_chapters()):
        ch = mod.CHAPTER
        deck_name = f"{DECK_ROOT}::{ch['no']:02d} {ch['title']}"
        deck = genanki.Deck(2059400000 + ch["no"], deck_name, description="")
        diags = render_diagrams(mod)
        for fn, path in diags.values():
            media_files.append(path)
        bolum = f"Bölüm {ch['no']} · {ch['title']}" if ch["no"] > 0 else ch["title"]
        for c in mod.CARDS:
            cid = c["id"]
            assert cid not in seen, f"duplicate id {cid}"
            seen.add(cid)
            label, color = TYPE_LABEL[c["t"]]
            img = ""
            if c.get("img"):
                assert c["img"] in diags, f"{cid}: unknown diagram {c['img']}"
                img = f'<img src="{diags[c["img"]][0]}">'
            note = genanki.Note(
                model=MODEL,
                fields=[esc_lt(c["q"]), esc_lt(c.get("a", "Çizimini aşağıdaki diyagramla karşılaştır: yön, tarih, tutar, hangisi bilinmiyor?")), img, esc_lt(c.get("ex", "")), c.get("src", ""), label, color,
                        bolum, cid],
                guid=genanki.guid_for("neftci-pfe2", cid),
                tags=[f"neftci::bolum{ch['no']:02d}", f"tur::{c['t']}"],
            )
            deck.add_note(note)
            total += 1
        decks.append(deck)
    pkg = genanki.Package(decks)
    pkg.media_files = media_files
    pkg.write_to_file(out_path)
    return total, len(decks)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "out", "Neftci_PFE.apkg")
    n, d = build(out)
    print(f"wrote {out}: {n} cards in {d} decks")
