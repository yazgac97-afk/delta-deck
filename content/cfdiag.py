"""Neftci-style cash-flow diagrams.

A diagram is a horizontal time axis with labelled dates and vertical arrows:
  up arrow   = cash received (+)
  down arrow = cash paid (-)
Arrow length is purely schematic. A dashed arrow marks a random / not-yet-known amount.

draw_cf(...)        one diagram
draw_equation(...)  several diagrams stacked vertically with operators (+, =, -)
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

INK = "#111111"
UP = "#1a7f37"     # receive
DOWN = "#b42318"   # pay


def _axis(ax, dates, title=None):
    xs = [d[0] for d in dates]
    lo, hi = min(xs) - 0.4, max(xs) + 0.6
    ax.set_xlim(lo, hi)
    ax.set_ylim(-1.55, 1.55)
    ax.axis("off")
    ax.annotate("", xy=(hi, 0), xytext=(lo, 0),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2))
    for x, lab in dates:
        ax.plot([x, x], [-0.06, 0.06], color=INK, lw=1.2)
        ax.text(x - 0.05, -0.12, lab, ha="right", va="top", fontsize=9, color=INK)
    if title:
        ax.text(lo, 1.5, title, ha="left", va="top", fontsize=10, fontweight="bold", color=INK)


def _arrow(ax, x, size, label, random=False, dx=0.0):
    """size>0 receive (up), size<0 pay (down). |size| in (0,1]."""
    col = UP if size > 0 else DOWN
    y0 = 0.0
    y1 = 1.25 * size
    ls = (0, (4, 2)) if random else "solid"
    a = FancyArrowPatch((x + dx, y0), (x + dx, y1), arrowstyle="-|>", mutation_scale=12,
                        color=col, lw=1.6, linestyle=ls)
    ax.add_patch(a)
    if label:
        ty = y1 + (0.08 if size > 0 else -0.08)
        ax.text(x + dx + 0.06, ty, label, ha="left", va="bottom" if size > 0 else "top",
                fontsize=8.5, color=col)


def _draw(ax, spec):
    _axis(ax, spec["dates"], spec.get("title"))
    for fl in spec["flows"]:
        x, size, label = fl[0], fl[1], fl[2]
        random = fl[3] if len(fl) > 3 else False
        dx = fl[4] if len(fl) > 4 else 0.0
        _arrow(ax, x, size, label, random, dx)
    if spec.get("note"):
        ax.text(max(d[0] for d in spec["dates"]) + 0.55, -1.5, spec["note"], ha="right",
                va="bottom", fontsize=7.5, color="#555555", style="italic")


def draw_cf(path, spec, width=5.2, height=2.1):
    fig, ax = plt.subplots(figsize=(width, height), dpi=150)
    _draw(ax, spec)
    fig.tight_layout(pad=0.2)
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def draw_equation(path, specs, ops, width=5.2, row_h=1.75):
    """specs: list of diagram specs; ops: list of operator strings between rows
    (len(ops) == len(specs)-1), e.g. ['+', '=']"""
    n = len(specs)
    fig, axes = plt.subplots(n, 1, figsize=(width, row_h * n), dpi=150)
    if n == 1:
        axes = [axes]
    for i, (ax, s) in enumerate(zip(axes, specs)):
        s = dict(s)
        if s.get("title", "").startswith("= "):
            s["title"] = s["title"][2:]
        _draw(ax, s)
    fig.tight_layout(pad=0.3, h_pad=1.4)
    for i, op in enumerate(ops):
        y_top = axes[i].get_position().y0
        y_bot = axes[i + 1].get_position().y1
        fig.text(0.03, (y_top + y_bot) / 2, op, fontsize=16, fontweight="bold",
                 ha="left", va="center", color=INK)
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def draw_payoff(path, spec, width=4.6, height=3.0):
    """spec: {title, xlabel, ylabel, lines:[(xs, ys, label, style)], marks:[(x, label)], hline0: True}
    style: 'solid' | 'dashed' | 'dotted'; color chosen by order."""
    cols = ["#175cd3", "#b42318", "#1a7f37", "#6941c6", "#b54708"]
    import textwrap
    esc = lambda t: (t or "").replace("$", r"\$")
    spec = dict(spec)
    spec["lines"] = [tuple([l[0], l[1], esc(l[2])] + list(l[3:])) for l in spec["lines"]]
    spec["marks"] = [(x, esc(lab)) for x, lab in spec.get("marks", [])]
    for k in ("xlabel", "ylabel"):
        if spec.get(k):
            spec[k] = esc(spec[k])
    if spec.get("title"):
        spec["title"] = "\n".join(textwrap.wrap(esc(spec["title"]), 50))
    fig, ax = plt.subplots(figsize=(width, height), dpi=150)
    for i, ln in enumerate(spec["lines"]):
        xs, ys, lab = ln[0], ln[1], ln[2]
        st = ln[3] if len(ln) > 3 else "solid"
        lw = 2.2 if st == "solid" else 1.4
        ax.plot(xs, ys, linestyle=st, color=cols[i % len(cols)], lw=lw, label=lab)
    if spec.get("hline0", True):
        ax.axhline(0, color=INK, lw=0.8)
    if spec.get("ylim"):
        ax.set_ylim(*spec["ylim"])
    for x, lab in spec.get("marks", []):
        ax.axvline(x, color="#98a2b3", lw=0.8, ls=":")
        ax.text(x, ax.get_ylim()[0], lab, ha="center", va="bottom", fontsize=8, color="#475467")
    ax.set_xlabel(spec.get("xlabel", ""), fontsize=9)
    ax.set_ylabel(spec.get("ylabel", ""), fontsize=9)
    if not spec.get("ticks"):
        ax.set_xticks([]); ax.set_yticks([])
    else:
        ax.tick_params(labelsize=7)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    if spec.get("title"):
        ax.set_title(spec["title"], fontsize=10, fontweight="bold", loc="left")
    if any(l[2] for l in spec["lines"]):
        ax.legend(fontsize=8, frameon=False, loc=spec.get("legend", "best"))
    fig.tight_layout(pad=0.3)
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def draw_tree(path, spec, width=5.2, height=3.4):
    """Binary (non-recombining) tree. spec: {title, nodes: {path_str: label}, cols: [labels per level]}
    path_str uses 'u'/'d', '' is root."""
    fig, ax = plt.subplots(figsize=(width, height), dpi=150)
    nodes = spec["nodes"]
    depth = max(len(k) for k in nodes)

    def pos(k):
        y = 0.0
        for i, ch in enumerate(k):
            y += (1 if ch == "u" else -1) * 2 ** (depth - i - 1)
        return len(k), y

    for k in nodes:
        if k:
            x0, y0 = pos(k[:-1]); x1, y1 = pos(k)
            ax.plot([x0, x1], [y0, y1], color="#98a2b3", lw=1.0, zorder=1)
    for k, lab in nodes.items():
        x, y = pos(k)
        ax.text(x, y, lab, ha="center", va="center", fontsize=8.5, color=INK,
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#475467", lw=0.8), zorder=2)
    for j, lab in enumerate(spec.get("cols", [])):
        ax.text(j, -(2 ** depth) - 0.6, lab, ha="center", va="top", fontsize=8.5, color="#475467")
    ax.set_xlim(-0.5, depth + 0.5)
    ax.set_ylim(-(2 ** depth) - 1.6, 2 ** depth + 0.8)
    ax.axis("off")
    if spec.get("title"):
        ax.set_title(spec["title"], fontsize=10, fontweight="bold", loc="left")
    fig.tight_layout(pad=0.3)
    fig.savefig(path, facecolor="white")
    plt.close(fig)
