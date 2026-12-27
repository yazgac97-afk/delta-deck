"""Delta Deck icon set (1.8.3, hi-fi): a deck of three capital-delta (Δ) cards with thickness, light from the top left,
glass shine, a bevel and soft shadows, on a deep emerald tile with fine grain and a rim light.
Writes app/assets/icon.png + icon.ico (Windows/Electron), Android launcher icons and splash screens.
Needs: pip install cairocffi pillow numpy. Usage: python3 tools/make_icons.py"""
import math, io, random
from pathlib import Path
import cairocffi as cairo
from PIL import Image, ImageFilter, ImageDraw

def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); c.close_path()

def tri_pts(cx, cy, s):
    h = s * 0.9; w = s
    return [(cx, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)]

def rounded_poly(c, pts, r):
    """Polygon with rounded corners (radius r)."""
    n = len(pts)
    for i in range(n):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % n]
        v1 = (p0[0] - p1[0], p0[1] - p1[1]); v2 = (p2[0] - p1[0], p2[1] - p1[1])
        l1, l2 = math.hypot(*v1), math.hypot(*v2)
        u1 = (v1[0] / l1, v1[1] / l1); u2 = (v2[0] / l2, v2[1] / l2)
        ang = math.acos(max(-1, min(1, u1[0] * u2[0] + u1[1] * u2[1])))
        d = r / math.tan(ang / 2)
        a = (p1[0] + u1[0] * d, p1[1] + u1[1] * d); b = (p1[0] + u2[0] * d, p1[1] + u2[1] * d)
        if i == 0: c.move_to(*a)
        else: c.line_to(*a)
        c.curve_to(p1[0] + u1[0] * d * 0.45, p1[1] + u1[1] * d * 0.45, p1[0] + u2[0] * d * 0.45, p1[1] + u2[1] * d * 0.45, *b)
    c.close_path()

def delta(c, cx, cy, s):
    """Capital Δ with a heavy right stroke: outer rounded triangle and its counter (even-odd)."""
    o = tri_pts(cx, cy, s)
    rounded_poly(c, o, s * 0.035)
    h = s * 0.9
    # counter: thin left stroke, heavy right, solid base
    base_y = cy + h / 2 - s * 0.155
    top_y = cy - h / 2 + s * 0.335
    ax = cx - s * 0.045
    half = (base_y - top_y) * (s / 2) / h
    inner = [(ax, top_y), (ax + half, base_y), (ax - half, base_y)]
    rounded_poly(c, inner, s * 0.012)

def tile(c, S, mode):
    if mode == "round": c.arc(S / 2, S / 2, S / 2, 0, 2 * math.pi)
    else: rrect(c, 0, 0, S, S, S * 0.225)

def render(S, mode="icon"):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); c = cairo.Context(surf)
    if mode != "fg":
        c.save(); tile(c, S, mode); c.clip()
        g = cairo.RadialGradient(S * 0.32, S * 0.22, S * 0.05, S * 0.5, S * 0.6, S * 0.95)
        g.add_color_stop_rgb(0, 0.09, 0.30, 0.20); g.add_color_stop_rgb(0.55, 0.03, 0.13, 0.09); g.add_color_stop_rgb(1, 0.008, 0.035, 0.025)
        c.set_source(g); c.paint()
        # faint diagonal light band
        lb = cairo.LinearGradient(0, 0, S, S)
        lb.add_color_stop_rgba(0.0, 1, 1, 1, 0.0); lb.add_color_stop_rgba(0.28, 1, 1, 1, 0.045); lb.add_color_stop_rgba(0.45, 1, 1, 1, 0.0)
        c.set_source(lb); c.paint()
        c.restore()
    k = 1.0 if mode != "fg" else 0.72
    cx, cy, s = S * 0.5, S * (0.54 if mode != "fg" else 0.53), S * 0.60 * k
    layers = [  # back to front: offset, face colours, edge colour, alpha
        ((s * 0.14, s * 0.10), ((0.05, 0.36, 0.33), (0.03, 0.24, 0.22)), (0.02, 0.13, 0.12), 0.85),
        ((s * 0.07, s * 0.05), ((0.10, 0.55, 0.47), (0.05, 0.38, 0.34)), (0.03, 0.20, 0.18), 0.95),
        ((0, 0), ((0.72, 1.0, 0.82), (0.17, 0.80, 0.70)), (0.05, 0.40, 0.33), 1.0),
    ]
    depth = s * 0.045
    for li, ((ox, oy), (ca, cb), edge, alpha) in enumerate(layers):
        x, y = cx + ox - s * 0.07, cy + oy - s * 0.05
        # thickness: stack of darker copies going down-right
        steps = max(2, int(depth))
        for i in range(steps, 0, -1):
            t = i / steps
            c.save(); c.translate(t * depth * 0.55, t * depth); delta(c, x, y, s); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
            c.set_source_rgba(*[v * (0.75 + 0.25 * (1 - t)) for v in edge], alpha); c.fill(); c.restore()
        # face
        delta(c, x, y, s); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        fg = cairo.LinearGradient(x - s * 0.45, y - s * 0.45, x + s * 0.45, y + s * 0.45)
        fg.add_color_stop_rgb(0, *ca); fg.add_color_stop_rgb(1, *cb)
        c.set_source(fg); c.fill_preserve()
        # glass shine on the upper part of the face
        c.save(); c.clip()
        sh = cairo.LinearGradient(x, y - s * 0.45, x, y + s * 0.2)
        sh.add_color_stop_rgba(0, 1, 1, 1, 0.38 if li == 2 else 0.14); sh.add_color_stop_rgba(0.55, 1, 1, 1, 0.06); sh.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(sh); c.paint()
        # bevel: light rim top-left, dark rim bottom-right
        delta(c, x, y, s)
        bv = cairo.LinearGradient(x - s * 0.4, y - s * 0.4, x + s * 0.4, y + s * 0.4)
        bv.add_color_stop_rgba(0, 1, 1, 1, 0.75 if li == 2 else 0.25); bv.add_color_stop_rgba(0.5, 1, 1, 1, 0.0); bv.add_color_stop_rgba(1, 0, 0, 0, 0.35)
        c.set_source(bv); c.set_line_width(max(1, s * 0.018)); c.stroke()
        c.restore()
    if mode != "fg":
        # rim light on the tile edge
        c.save(); tile(c, S, mode); c.clip()
        if mode == "round": c.arc(S / 2, S / 2, S / 2 - S * 0.004, 0, 2 * math.pi)
        else: rrect(c, S * 0.004, S * 0.004, S * 0.992, S * 0.992, S * 0.22)
        rl = cairo.LinearGradient(0, 0, 0, S); rl.add_color_stop_rgba(0, 1, 1, 1, 0.16); rl.add_color_stop_rgba(0.35, 1, 1, 1, 0.0); rl.add_color_stop_rgba(1, 1, 1, 1, 0.0)
        c.set_source(rl); c.set_line_width(S * 0.006); c.stroke(); c.restore()
    buf = io.BytesIO(); surf.write_to_png(buf); buf.seek(0)
    top = Image.open(buf).convert("RGBA")
    # soft drop shadow + glow under the cards (from the picture's alpha minus the tile)
    ms = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); mc = cairo.Context(ms)
    for (ox, oy), *_ in layers:
        delta(mc, cx + ox - s * 0.07, cy + oy - s * 0.05, s); mc.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); mc.set_source_rgba(0, 0, 0, 1); mc.fill()
    b2 = io.BytesIO(); ms.write_to_png(b2); b2.seek(0); m = Image.open(b2).split()[3]
    sh = m.filter(ImageFilter.GaussianBlur(S * 0.035)).point(lambda v: int(v * 0.7))
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0)); shadow.putalpha(sh)
    shadow = shadow.transform(shadow.size, Image.AFFINE, (1, 0, -S * 0.02, 0, 1, -S * 0.04))
    glow = Image.new("RGBA", (S, S), (94, 227, 160, 0)); glow.putalpha(m.filter(ImageFilter.GaussianBlur(S * 0.05)).point(lambda v: int(v * 0.35)))
    if mode != "fg":
        # background-only copy: redraw the tile without cards, then shadow, glow, then the full picture's card pixels
        bs = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); bc = cairo.Context(bs)
        bc.save(); tile(bc, S, mode); bc.clip()
        g = cairo.RadialGradient(S * 0.32, S * 0.22, S * 0.05, S * 0.5, S * 0.6, S * 0.95)
        g.add_color_stop_rgb(0, 0.09, 0.30, 0.20); g.add_color_stop_rgb(0.55, 0.03, 0.13, 0.09); g.add_color_stop_rgb(1, 0.008, 0.035, 0.025)
        bc.set_source(g); bc.paint(); bc.restore()
        b3 = io.BytesIO(); bs.write_to_png(b3); b3.seek(0); bg = Image.open(b3).convert("RGBA")
        # grain
        rnd = random.Random(7); n = Image.effect_noise((S, S), 22).point(lambda v: v)
        grain = Image.merge("RGBA", (n, n, n, Image.new("L", (S, S), 10)))
        out = bg.copy(); out.alpha_composite(grain)
        cards = top.copy()
        clip = Image.new("L", (S, S)); d = ImageDraw.Draw(clip)
        if mode == "round": d.ellipse((0, 0, S - 1, S - 1), fill=255)
        else: d.rounded_rectangle((0, 0, S - 1, S - 1), radius=int(S * 0.225), fill=255)
        layer = Image.new("RGBA", (S, S), (0, 0, 0, 0)); layer.alpha_composite(glow); layer.alpha_composite(shadow)
        lay2 = Image.new("RGBA", (S, S), (0, 0, 0, 0)); lay2.paste(layer, (0, 0), clip)
        out.alpha_composite(lay2)
        # the picture again on top: only where the cards/spark/rim are (difference from bg is everywhere, so use top fully but it includes tile → paste over)
        out = Image.alpha_composite(out, cut_cards(top, bg, m, S))
        fin = Image.new("RGBA", (S, S), (0, 0, 0, 0)); fin.paste(out, (0, 0), clip)
        return fin
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0)); out.alpha_composite(glow); out.alpha_composite(shadow); out.alpha_composite(top)
    return out

def cut_cards(top, bg, m, S):
    """Pixels of the full picture that differ from the plain tile (cards, thickness, spark, rim, band)."""
    import numpy as np
    a = np.asarray(top).astype(np.int16); b = np.asarray(bg).astype(np.int16)
    diff = np.abs(a[..., :3] - b[..., :3]).max(axis=2)
    alpha = np.clip(diff * 12, 0, 255).astype(np.uint8)
    res = np.asarray(top).copy(); res[..., 3] = np.minimum(res[..., 3], alpha)
    return Image.fromarray(res, "RGBA")


ROOT = Path(__file__).resolve().parents[1]
BG = (6, 20, 13)  # #06140D, the Android background colour

def main():
    big = render(2048).resize((1024, 1024), Image.LANCZOS)
    big.resize((512, 512), Image.LANCZOS).save(ROOT / "app/assets/icon.png")
    # the Windows .exe icon is the user's own picture (app/assets/exe-icon.png) when it is there; otherwise the logo
    ico_src = ROOT / "app/assets/exe-icon.png"
    (Image.open(ico_src).convert("RGBA") if ico_src.exists() else big).save(ROOT / "app/assets/icon.ico", sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    res = ROOT / "mobile/android/app/src/main/res"
    for dpi, n in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
        render(n * 4).resize((n, n), Image.LANCZOS).save(res / f"mipmap-{dpi}/ic_launcher.png")
        render(n * 4, "round").resize((n, n), Image.LANCZOS).save(res / f"mipmap-{dpi}/ic_launcher_round.png")
        f = int(n * 2.25)  # adaptive foreground 108dp; the cards stay inside the 66dp safe zone
        render(f * 3, "fg").resize((f, f), Image.LANCZOS).save(res / f"mipmap-{dpi}/ic_launcher_foreground.png")
    for p in res.glob("drawable*/splash.png"):
        w, h = Image.open(p).size
        sp = Image.new("RGBA", (w, h), BG + (255,))
        s = int(min(w, h) * 0.30)
        sp.alpha_composite(big.resize((s, s), Image.LANCZOS), ((w - s) // 2, (h - s) // 2))
        sp.convert("RGB").save(p)
    print("icons written")

if __name__ == "__main__":
    main()
