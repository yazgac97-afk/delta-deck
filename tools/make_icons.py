"""Delta Deck icon set (1.9): a bold capital delta (Δ) with two fanned cards behind it, on the app's dark green.
Writes app/assets/icon.png + icon.ico (Windows/Electron), Android launcher icons and splash screens.
Needs: pip install cairocffi pillow. Usage: python3 tools/make_icons.py"""
import math, io
from pathlib import Path
import cairocffi as cairo
from PIL import Image

BG_TOP, BG_BOT = (0.055, 0.19, 0.12), (0.012, 0.05, 0.035)
MINT, TEAL = (0.37, 0.89, 0.56), (0.16, 0.77, 0.72)

def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); c.close_path()

def delta_path(c, cx, cy, s):
    """Capital Δ: outer triangle minus an inner triangle that sits left of centre, so the right stroke is the heavy one."""
    h = s * 0.92; w = s * 1.0
    top = (cx, cy - h / 2); bl = (cx - w / 2, cy + h / 2); br = (cx + w / 2, cy + h / 2)
    c.move_to(*top); c.line_to(*br); c.line_to(*bl); c.close_path()
    # inner (counter): thin left stroke, heavy right stroke, solid base
    t_l, t_r, t_b = s * 0.085, s * 0.20, s * 0.13
    # inner triangle similar to outer, offset
    ih = h - t_b - s * 0.17
    iy_b = cy + h / 2 - t_b
    itop = (cx - s * 0.045, iy_b - ih)
    ibl = (itop[0] - ih * (w / 2) / h + t_l * 0.2, iy_b)
    ibr = (itop[0] + ih * (w / 2) / h - t_r * 0.55, iy_b)
    c.move_to(*itop); c.line_to(*ibl); c.line_to(*ibr); c.close_path()

def shape_mask(size, mode):
    m = Image.new("L", (size, size)); from PIL import ImageDraw
    d = ImageDraw.Draw(m)
    if mode == "round": d.ellipse((0, 0, size - 1, size - 1), fill=255)
    else: d.rounded_rectangle((0, 0, size - 1, size - 1), radius=int(size * 0.225), fill=255)
    return m
def draw(size, mode="icon"):
    """mode: icon (rounded square), round (circle), fg (transparent adaptive foreground)."""
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size); c = cairo.Context(surf)
    S = size
    if mode != "fg":
        if mode == "round": c.arc(S / 2, S / 2, S / 2, 0, 2 * math.pi)
        else: rrect(c, 0, 0, S, S, S * 0.225)
        c.clip()
        g = cairo.LinearGradient(0, 0, S * 0.3, S); g.add_color_stop_rgb(0, *BG_TOP); g.add_color_stop_rgb(1, *BG_BOT)
        c.set_source(g); c.paint()
        # soft light from the top-left
        rg = cairo.RadialGradient(S * 0.28, S * 0.18, 0, S * 0.28, S * 0.18, S * 0.75)
        rg.add_color_stop_rgba(0, *MINT, 0.16); rg.add_color_stop_rgba(1, *MINT, 0)
        c.set_source(rg); c.paint()
        # fine grid like a chart, very faint
        c.set_line_width(max(1, S / 512)); c.set_source_rgba(*MINT, 0.05)
        for i in range(1, 8):
            v = S * i / 8; c.move_to(v, 0); c.line_to(v, S); c.move_to(0, v); c.line_to(S, v)
        c.stroke()
    scale = 1.0 if mode != "fg" else 0.74
    cx, cy, s = S / 2, S * (0.53 if mode != "fg" else 0.52), S * 0.56 * scale
    # the deck: two cards fanned behind the letter
    for k, (ang, a) in enumerate([(-11, 0.22), (7, 0.34)] if size >= 160 else []):
        c.save(); c.translate(cx, cy + s * 0.02); c.rotate(math.radians(ang))
        cw, ch = s * 0.78, s * 1.02
        rrect(c, -cw / 2, -ch / 2, cw, ch, s * 0.08)
        c.set_source_rgba(*MINT, a * 0.18); c.fill_preserve()
        c.set_line_width(max(1.5, S / 240)); c.set_source_rgba(*MINT, a); c.stroke(); c.restore()
    # the letter with a mint → teal gradient (crisp); its glow is added in PIL below
    delta_path(c, cx, cy, s); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    lg = cairo.LinearGradient(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2)
    lg.add_color_stop_rgb(0, 0.70, 1.0, 0.80); lg.add_color_stop_rgb(0.5, *MINT); lg.add_color_stop_rgb(1, *TEAL)
    c.set_source(lg); c.fill()
    # a fine highlight along the heavy right stroke
    h = s * 0.92
    c.move_to(cx + s * 0.012, cy - h / 2 + s * 0.05); c.line_to(cx + s / 2 - s * 0.05, cy + h / 2 - s * 0.03)
    c.set_line_width(max(1, s * 0.012)); c.set_source_rgba(1, 1, 1, 0.35); c.stroke()
    buf = io.BytesIO(); surf.write_to_png(buf); buf.seek(0)
    img = Image.open(buf).convert("RGBA")
    # soft glow: the letter's shape, blurred, under the picture
    ms = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size); mc = cairo.Context(ms)
    delta_path(mc, cx, cy, s); mc.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); mc.set_source_rgba(0, 0, 0, 1); mc.fill()
    b2 = io.BytesIO(); ms.write_to_png(b2); b2.seek(0)
    mask = Image.open(b2).convert("RGBA").split()[3]
    from PIL import ImageFilter
    glow = mask.filter(ImageFilter.GaussianBlur(S * 0.03)).point(lambda v: int(v * 0.8))
    gl = Image.new("RGBA", (S, S), (94, 227, 143, 0)); gl.putalpha(glow)
    # put the glow between background and letter: composite glow onto img, then the letter again
    lay = img.copy(); lay.alpha_composite(gl)
    letter = Image.new("RGBA", (S, S), (0, 0, 0, 0)); letter.paste(img, (0, 0), mask)
    lay.alpha_composite(letter)
    if mode != "fg":
        clipm = shape_mask(size, mode); res = Image.new("RGBA", (S, S), (0, 0, 0, 0)); res.paste(lay, (0, 0), clipm); return res
    return lay


ROOT = Path(__file__).resolve().parents[1]
BG = (6, 20, 13)  # #06140D, the Android background colour

def main():
    big = draw(1024)
    big.resize((512, 512), Image.LANCZOS).save(ROOT / "app/assets/icon.png")
    big.save(ROOT / "app/assets/icon.ico", sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    res = ROOT / "mobile/android/app/src/main/res"
    for dpi, n in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
        draw(n * 4).resize((n, n), Image.LANCZOS).save(res / f"mipmap-{dpi}/ic_launcher.png")
        draw(n * 4, "round").resize((n, n), Image.LANCZOS).save(res / f"mipmap-{dpi}/ic_launcher_round.png")
        f = int(n * 2.25)  # adaptive foreground 108dp; the letter stays inside the 66dp safe zone
        draw(f * 2, "fg").resize((f, f), Image.LANCZOS).save(res / f"mipmap-{dpi}/ic_launcher_foreground.png")
    for p in res.glob("drawable*/splash.png"):
        w, h = Image.open(p).size
        sp = Image.new("RGBA", (w, h), BG + (255,))
        s = int(min(w, h) * 0.28)
        sp.alpha_composite(big.resize((s, s), Image.LANCZOS), ((w - s) // 2, (h - s) // 2))
        sp.convert("RGB").save(p)
    print("icons written")

if __name__ == "__main__":
    main()
