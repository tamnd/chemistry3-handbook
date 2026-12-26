"""Shared by the figures of M1, Chapter 9: the copolymer equation, the drift of a mixture, chains drawn by lot, the measured points, and
the square diagram of the chain against the mixture. Run the file to check the numbers that the chapter prints.

    chain_share(0.5, *MODEL)           # 0.8
    drift(0.5, *MODEL, (0.5, 0.9))     # [(0.5, mixture, new chains, all chains), ...]
    draw_chain(60, 0.5, *MODEL, seed)  # "aaabaaaab..."
    f = square(c, (1.2, 1.2, 6.2, 6.2))
"""

import csv
import math
import random
from pathlib import Path

from _m1 import (
    CAP,
    GREY,
    ONE,
    RADICAL,
    RIGHT,
    STRUT,
    THREE,
    TWO,
    WRONG,
    bead,
    box,
    brackets,
    cross,
    hook,
    link,
    page,
    tint,
    unit,
)
from _m1 import chain as string
from _m1_numbers import RATIOS, composition
from chb.figlib import physics as ph
from chb.figlib.tikz import FILL, MARK

MODEL = (4.0, 0.25)                                     # A and B, two model units without a name
STYRENE = RATIOS["styrene and methyl methacrylate"]
FLUORO = RATIOS["pentafluorostyrene and methyl methacrylate"]            # as printed in the paper
ITACONATE = RATIOS["methyl methacrylate and dibutyl itaconate"]          # the methacrylate is monomer 1
ANHYDRIDE = RATIOS["maleic anhydride and styrene"]
FITTED = (3.60, 0.81)                                   # our own least squares on the seven points of the fluorostyrene paper
WARM = {70: (0.332, 0.393), 80: (0.435, 0.443), 90: (0.485, 0.418)}      # styrene and methyl methacrylate, 10.1021/acsomega.6c06915
SHARES = (0.1, 0.25, 0.5, 0.75, 0.9)

chain_share = composition


def drift(f1, r1, r2, at, n=4000):
    """For each conversion of `at`: the conversion, the share of monomer 1 in what is left, in the chain that forms then, and in all chains."""
    left, h, out = [f1, 1 - f1], 1 / n, []
    todo = sorted(at)
    for k in range(n):
        while todo and k >= round(todo[0] * n):
            f = left[0] / sum(left)
            made = (f1 - left[0]) / (k * h) if k else composition(f, r1, r2)
            out.append((todo.pop(0), f, composition(f, r1, r2), made))
        now = composition(left[0] / sum(left), r1, r2)
        half = [left[0] - h / 2 * now, left[1] - h / 2 * (1 - now)]
        now = composition(max(half[0], 0) / sum(half), r1, r2)
        left = [max(left[0] - h * now, 0), max(left[1] - h * (1 - now), 1e-15)]
    return out


def draw_chain(n, f1, r1, r2, seed, first=None):
    """n units by lot, each one chosen by the end before it. The first one is drawn with the share of the chain."""
    dice = random.Random(seed)
    out = first or ("a" if dice.random() < composition(f1, r1, r2) else "b")
    while len(out) < n:
        a, b = (r1 * f1, 1 - f1) if out[-1] == "a" else (f1, r2 * (1 - f1))
        out += "a" if dice.random() < a / (a + b) else "b"
    return out


def runs(text):
    """The lengths of the pieces of one kind, as pairs (kind, length)."""
    out = []
    for x in text:
        if out and out[-1][0] == x:
            out[-1][1] += 1
        else:
            out.append([x, 1])
    return [tuple(p) for p in out]


def measured():
    """The seven points of data/M1/copolymer-points: the share of the fluorostyrene in the mixture and in the chain."""
    with open(Path(__file__).resolve().parents[2] / "data/M1/copolymer-points/extract/points.csv", newline="") as f:
        return [(float(r["mixture"]), float(r["chain"])) for r in csv.DictReader(f)]


def misses(points, r1, r2):
    return sum((composition(f, r1, r2) - share) ** 2 for f, share in points)


# ---------------------------------------------------------------------------------------------- drawing
def words(c, x, y, text, colour="ink", pos="center", **kw):
    """Words on one line at (x, y); a text that starts with $ is math."""
    kw.setdefault("gap", 0)
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, **kw)


def lines(c, x, y, rows, colour="ink", pos="center", leading=0.42):
    for k, t in enumerate(rows):
        words(c, x, y - k * leading, t, colour, pos)


def panel(c, x0, y0, x1, y1, colour="muted", k=0.94, width=0.8):
    c.rounded_rect(x0, y0, x1, y1, 0.12, fill=tint(colour, k), color=colour, width=width, layer=FILL)


def graph(c, xr, yr, box, xt, yt, x="", y="", xl=None, yl=None, down=0.8, up=0.3, grid=True):
    """A frame with axes and the names of both. xl and yl are the words at the ticks."""
    f = ph.Frame(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl, over=0.15, grid=grid)
    x0, y0, x1, y1 = box
    if x:
        words(c, (x0 + x1) / 2, y0 - down, x)
    if y:
        words(c, x0 - 0.1, y1 + up, y, pos="above right")
    return f


def frame(c, box):
    """A small empty square from 0 to 1 without words."""
    c.rounded_rect(*box, 0.02, color=GREY, width=0.9)
    return ph.Frame(c, (0, 1), (0, 1), box=box)


def square(c, box, x="share in the mixture", y="share in the chain", diagonal=True, **kw):
    """The diagram of the chapter: the mixture to the right, the chain up, both from 0 to 1."""
    ticks = [0, 0.25, 0.5, 0.75, 1]
    f = graph(c, (0, 1), (0, 1), box, ticks, ticks, x, y, xl=["0", "", "0.5", "", "1"], yl=["0", "", "0.5", "", "1"], **kw)
    if diagonal:
        c.segment(f(0, 0), f(1, 1), color=GREY, width=1.0, dash="dashed")
    return f


def curve(c, f, r1, r2, colour=ONE, width=1.9, dash="solid", n=100):
    c.path([f(k / n, composition(k / n, r1, r2)) for k in range(n + 1)], color=colour, width=width, dash=dash)


def dot(c, p, kind="circle", colour=ONE, r=0.085):
    """A point: a circle, an open circle, a square or a triangle."""
    x, y = p
    if kind == "square":
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=colour, color=colour, width=0.6, layer=MARK)
    elif kind == "triangle":
        c.polygon([(x - 1.15 * r, y - r), (x + 1.15 * r, y - r), (x, y + 1.2 * r)], fill=colour, color=colour, width=0.6, layer=MARK)
    else:
        c.circle(p, r, fill="white" if kind == "open" else colour, color=colour, width=1.3, layer=MARK)


def beads(c, x, y, text, step=0.2, r=0.085):
    """A straight chain that starts at (x, y)."""
    string(c, [(x + k * step, y) for k in range(len(text))], text, r=r, width=0.9)


def key(c, x, y, a="A", b="B", wide=1.1):
    """What the two beads mean."""
    bead(c, (x, y), "a")
    words(c, x + 0.22, y, a, pos="right")
    bead(c, (x + wide, y), "b")
    words(c, x + wide + 0.22, y, b, pos="right")


def wheel(c, x, y, r, share, hub=0.0):
    """A wheel of fortune with the part `share` for A, from the top to the right."""
    def slice_(a0, a1, colour):
        n = max(2, int(abs(a1 - a0) / 4))
        pts = [(x + r * math.sin(math.radians(a0 + (a1 - a0) * k / n)), y + r * math.cos(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
        c.polygon([(x, y), *pts], fill=tint(colour, 0.55), color=colour, width=1.0)
    slice_(0, 360 * share, ONE)
    slice_(360 * share, 360, TWO)


def check():
    """The numbers of the chapter. A wrong one stops here."""
    for pair, want in ((STYRENE, (0.175, 0.331, 0.5, 0.669, 0.825)), (ITACONATE, (0.240, 0.504, 0.766, 0.911, 0.969)),
                       (FLUORO, (0.332, 0.575, 0.789, 0.915, 0.970)), (MODEL, (0.308, 0.571, 0.8, 0.923, 0.973))):
        assert [round(composition(f, *pair), 3) for f in SHARES] == list(want), pair
    got = [tuple(round(x, 2) for x in row) for row in drift(0.5, *MODEL, (0, 0.1, 0.3, 0.5, 0.7, 0.9))]
    assert got == [(0, 0.5, 0.8, 0.8), (0.1, 0.47, 0.78, 0.79), (0.3, 0.39, 0.72, 0.76), (0.5, 0.28, 0.60, 0.72), (0.7, 0.13, 0.37, 0.66), (0.9, 0.01, 0.03, 0.55)], got
    points = measured()
    best = min((misses(points, a / 100, b / 100), a / 100, b / 100) for a in range(300, 420, 2) for b in range(50, 120))
    assert best[1:] == FITTED and round(best[0], 4) == 0.0080 and round(misses(points, *FLUORO), 3) == 0.089, best
    return "the numbers of Chapter 9 agree"


if __name__ == "__main__":
    print(check())

__all__ = ["ANHYDRIDE", "CAP", "FITTED", "FLUORO", "GREY", "ITACONATE", "MODEL", "ONE", "RADICAL", "RIGHT", "SHARES", "STYRENE", "THREE", "TWO",
           "WARM", "WRONG", "bead", "beads", "box", "brackets", "chain_share", "cross", "curve", "dot", "draw_chain", "drift", "frame", "graph", "hook",
           "key", "lines", "link", "measured", "misses", "page", "panel", "runs", "square", "string", "tint", "unit", "wheel", "words"]
