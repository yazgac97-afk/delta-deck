"""Delta Deck icon set (1.2): a small lowercase delta (δ) on the app's dark green.
Writes app/assets/icon.png + icon.ico (Windows/Electron), Android launcher icons and splash screens.
Usage: python3 tools/make_icons.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
FONT = ROOT / "app/vendor/katex/fonts/KaTeX_Math-Italic.ttf"
BG_TOP, BG_BOT, BG = (12, 44, 28), (4, 14, 9), (6, 20, 13)  # #06140D is the Android background colour
INK = (94, 227, 143)
GLYPH = "δ"

def gradient(size):
    w, h = size
    top, bot = Image.new("RGB", (1, 2)), None
    g = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(1, h - 1)
        g.putpixel((0, y), tuple(round(a + (b - a) * t) for a, b in zip(BG_TOP, BG_BOT)))
    return g.resize((w, h))

def glyph_layer(size, frac):
    """Transparent layer with δ whose ink box is `frac` of the layer height, optically centred."""
    W = H = size
    font = ImageFont.truetype(str(FONT), int(H * frac * 1.45))
    probe = Image.new("L", (W * 2, H * 2)); d = ImageDraw.Draw(probe)
    l, t, r, b = d.textbbox((0, 0), GLYPH, font=font)
    scale = (H * frac) / (b - t)
    font = ImageFont.truetype(str(FONT), max(8, int(font.size * scale)))
    l, t, r, b = ImageDraw.Draw(probe).textbbox((0, 0), GLYPH, font=font)
    x = (W - (r - l)) / 2 - l
    y = (H - (b - t)) / 2 - t
    mask = Image.new("L", (W, H)); ImageDraw.Draw(mask).text((x, y), GLYPH, font=font, fill=255)
    glow = mask.filter(ImageFilter.GaussianBlur(max(1, size // 40)))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.paste(Image.new("RGBA", (W, H), INK + (70,)), (0, 0), glow)
    out.paste(Image.new("RGBA", (W, H), INK + (255,)), (0, 0), mask)
    return out

def rounded(size, radius_frac=0.22, circle=False):
    m = Image.new("L", (size, size)); d = ImageDraw.Draw(m)
    if circle: d.ellipse((0, 0, size - 1, size - 1), fill=255)
    else: d.rounded_rectangle((0, 0, size - 1, size - 1), radius=int(size * radius_frac), fill=255)
    return m

def app_icon(size, circle=False, frac=0.5):
    bg = gradient((size, size)).convert("RGBA")
    bg.alpha_composite(glyph_layer(size, frac))
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0)); out.paste(bg, (0, 0), rounded(size, circle=circle))
    return out

def main():
    big = app_icon(1024)
    big.resize((512, 512), Image.LANCZOS).save(ROOT / "app/assets/icon.png")
    big.save(ROOT / "app/assets/icon.ico", sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    res = ROOT / "mobile/android/app/src/main/res"
    for dpi, n in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
        app_icon(n * 4).resize((n, n), Image.LANCZOS).save(res / f"mipmap-{dpi}/ic_launcher.png")
        app_icon(n * 4, circle=True).resize((n, n), Image.LANCZOS).save(res / f"mipmap-{dpi}/ic_launcher_round.png")
        f = int(n * 2.25)  # adaptive foreground 108dp; δ stays inside the 66dp safe zone
        glyph_layer(f * 2, 0.36).resize((f, f), Image.LANCZOS).save(res / f"mipmap-{dpi}/ic_launcher_foreground.png")
    for p in res.glob("drawable*/splash.png"):
        w, h = Image.open(p).size
        sp = Image.new("RGBA", (w, h), BG + (255,))
        s = int(min(w, h) * 0.28)
        ic = big.resize((s, s), Image.LANCZOS)
        sp.alpha_composite(ic, ((w - s) // 2, (h - s) // 2))
        sp.convert("RGB").save(p)
    print("icons written")

if __name__ == "__main__":
    main()
