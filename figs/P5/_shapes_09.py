"""Small drawings for P5, Chapter 9: a carrot, a leaf, a heap of salt, a hill of levels and a table."""

import math
import random

from _p5_09 import CAROTENE, GREY, MARK, colour, dye, leaf, np, say, tint

ORANGE_T = 10 ** (-3.0 * dye("beta_carotene") / dye("beta_carotene").max())     # what a thick layer of the carrot dye leaves
ORANGE = colour(ORANGE_T)


def carrot(c, x, y, s=1.0):
    """A carrot that lies on its side, with its middle at (x, y)."""
    top = [(x + s * (-1.5 + 0.2 * k), y + s * 0.42 * math.sqrt(max(0.0, (k + 0.6) / 10.6)) * (1.0 if k < 14 else 1.0 - 0.75 * (k - 13) / 3)) for k in range(16)]
    low = [(a, 2 * y - b) for a, b in reversed(top)]
    c.polygon(top + low, color="#9A4A0B", width=0.9, fill="#F08A24")
    for a, b in ((-0.7, 0.1), (0.1, -0.12), (0.7, 0.15), (-0.2, 0.2)):
        c.segment((x + s * a, y + s * b), (x + s * (a + 0.02), y + s * (b + 0.14)), color="#9A4A0B", width=0.6)
    for d in (-0.28, 0.0, 0.28):
        c.path([(x + 1.45 * s, y), (x + 1.8 * s, y + 0.6 * d * s), (x + 2.15 * s, y + 1.4 * d * s)], color="#2F7D32", width=1.8)


def green_leaf(c, x, y, s=1.0, fill="#5FA52E", turn=0.0, layer=2):
    """A leaf with its middle at (x, y). turn in degrees."""
    t = np.linspace(0, math.pi, 40)
    a = [(1.3 * math.cos(v), 0.55 * math.sin(v) ** 1.2) for v in t] + [(1.3 * math.cos(v), -0.55 * math.sin(v) ** 1.2) for v in t[::-1]]
    q = math.radians(turn)

    def put(p):
        return x + s * (p[0] * math.cos(q) - p[1] * math.sin(q)), y + s * (p[0] * math.sin(q) + p[1] * math.cos(q))
    c.path([put(p) for p in a], closed=True, color="#2F6B1F", width=0.9, fill=fill, layer=layer)
    c.segment(put((-1.75, 0)), put((1.15, 0)), color="#2F6B1F", width=0.9, layer=layer)
    for k in (-0.7, -0.2, 0.3):
        for up in (-1, 1):
            c.segment(put((k, 0)), put((k + 0.32, 0.3 * up)), color="#2F6B1F", width=0.5, layer=layer)


def salt(c, x, y, s=1.0, seed=4):
    """A heap of white grains with its foot at the height y."""
    dice = random.Random(seed)
    for row in range(6):
        half = 1.35 - 0.22 * row
        for k in range(int(2 * half / 0.24) + 1):
            a, b, q = x + s * (-half + 0.24 * k + dice.uniform(-0.04, 0.04)), y + s * (0.12 + 0.19 * row + dice.uniform(-0.03, 0.03)), dice.uniform(0, 90)
            pts = [(a + s * 0.14 * math.cos(math.radians(q + 90 * j)), b + s * 0.14 * math.sin(math.radians(q + 90 * j))) for j in range(4)]
            c.polygon(pts, color=GREY, width=0.5, fill="white" if dice.random() < 0.7 else "#F1F3F5")


def table(c, x0, y1, widths, heights, cells, head=True, colour="ink"):
    """A table with its upper left corner at (x0, y1). cells is a list of rows of words; None leaves the place free.
    Gives the middle of each cell as [row][column]."""
    x1, y, out = x0 + sum(widths), y1, []
    for r, (h, row) in enumerate(zip(heights, cells, strict=True)):
        if r == 0 and head:
            c.polygon([(x0, y), (x1, y), (x1, y - h), (x0, y - h)], color=None, width=0, fill=tint(GREY, 0.88), layer=1)
        x, here = x0, []
        for w, t in zip(widths, row, strict=True):
            if t is not None:
                lines = [t] if isinstance(t, str) else t
                for k, one in enumerate(lines):
                    say(c, x + 0.12, y - h / 2 + 0.4 * ((len(lines) - 1) / 2 - k), one)
            here.append((x + w / 2, y - h / 2))
            x += w
        y -= h
        c.segment((x0, y), (x1, y), color=GREY, width=0.9 if r == 0 and head else 0.5)
        out.append(here)
    return out


__all__ = ["CAROTENE", "MARK", "ORANGE", "ORANGE_T", "carrot", "green_leaf", "leaf", "salt", "table"]
