"""Shared by the figures of Chapter 10 of A3: words, axes with a log scale, tables, bars, rods and ions.

    page(c, FULL, 2.6)
    g = Graph(c, (0, 8), (0, 1), (1.4, 1.2, 11, 4), [0, 4, 8], [(0, "0"), (1, "1")], "time, µs", "signal")
    c.path([g(t, y) for t, y in points], color=ANALYTE, width=1.6)

All lengths are centimetres on the page.
"""

import math

from _a3 import (
    ANALYTE,
    BLANK,
    DISTURB,
    GREY,
    PART,
    RIGHT,
    STRUT,
    WRONG,
    cross,
    hatch,
    hook,
    model,
    page,
)
from chb.figlib import tint

INK = "#334155"
METAL = "#94A3B8"
LIGHT, HEAVY = "#B45309", "#86198F"          # an ion that is too light, and one that is too heavy

# Records EA030303, EA030305 and EA030307 of MassBank (Eawag, CC BY): m/z and height, the tallest is 999
RECORD = {
    30: ((195.0879, 999), (138.0662, 41)),
    60: ((138.0662, 999), (195.0877, 443), (110.0712, 110), (83.0603, 32), (69.0447, 27), (123.0426, 11), (109.0396, 10), (111.0554, 6),
         (56.0494, 5), (82.0525, 2)),
    90: ((138.0660, 999), (110.0712, 452), (123.0426, 368), (83.0603, 328), (69.0446, 246), (109.0396, 118), (56.0493, 62), (111.0552, 33),
         (81.0446, 29), (82.0526, 26), (97.0395, 15), (136.05, 14), (68.0368, 9)),
}

# The edges of the triangle, computed with _a3_10_model.py: q and the largest a
LEFT_EDGE = ((0, 0), (0.1, 0.005), (0.2, 0.0199), (0.3, 0.0446), (0.4, 0.0786), (0.5, 0.1218), (0.6, 0.1734), (0.64, 0.1964), (0.68, 0.2206),
             (0.7060, 0.2370))
RIGHT_EDGE = ((0.7060, 0.2370), (0.72, 0.2208), (0.74, 0.1976), (0.76, 0.1744), (0.78, 0.1511), (0.80, 0.1277), (0.85, 0.0688), (0.908, 0))


def words(c, x, y, t, colour="ink", pos="center"):
    c.text((x, y), STRUT + t, pos=pos, color=colour, gap=0)


def lines(c, x, y, rows, colour="ink", pos="center", down=0.42):
    for k, t in enumerate(rows):
        words(c, x, y - down * k, t, colour, pos)


class Graph:
    """Two axes with ticks in the box (x, y, wide, high). Ticks are numbers or pairs (number, word). Call it for a place."""

    def __init__(self, c, xr, yr, place, xt, yt, xlabel, ylabel, logx=False, logy=False, arrows=False):
        self.fx, self.fy = (math.log10 if logx else float), (math.log10 if logy else float)
        self.xr, self.yr, self.p = [self.fx(v) for v in xr], [self.fy(v) for v in yr], place
        x, y, w, h = place
        c.path([(x, y + h), (x, y), (x + w, y)], color=INK, width=0.9)
        for v in xt:
            v, t = v if isinstance(v, tuple) else (v, f"{v:,}")
            p = self(v, yr[0])[0]
            c.segment((p, y), (p, y - 0.1), color=INK, width=0.7)
            words(c, p, y - 0.32, t)
        for v in yt:
            v, t = v if isinstance(v, tuple) else (v, f"{v:,}")
            q = self(xr[0], v)[1]
            c.segment((x, q), (x - 0.1, q), color=INK, width=0.7)
            words(c, x - 0.18, q, t, pos="left")
        words(c, x + w / 2, y - 0.78, xlabel)
        words(c, x - 0.1, y + h + 0.34, ylabel, pos="right")

    def __call__(self, u, v):
        x, y, w, h = self.p
        return x + w * (self.fx(u) - self.xr[0]) / (self.xr[1] - self.xr[0]), y + h * (self.fy(v) - self.yr[0]) / (self.yr[1] - self.yr[0])


def hill(m, mid, wide, high=1.0):
    """A hill with the full width `wide` at half of its height."""
    return high * math.exp(-4 * math.log(2) * ((m - mid) / wide) ** 2)


def many(f, x0, x1, n=300):
    return [(x0 + (x1 - x0) * k / n, f(x0 + (x1 - x0) * k / n)) for k in range(n + 1)]


def table(c, x0, top, wide, rows, row=0.62, first="left", head=True, colours=None):
    """A table with the widths of its columns. A cell is a string or a list of lines. Gives the y of the middle of each row."""
    total, y, mid = sum(wide), top, []
    for k, cells in enumerate(rows):
        deep = max(len(t) if isinstance(t, list) else 1 for t in cells)
        h = row + 0.42 * (deep - 1)
        if k == 0 and head:
            c.polygon([(x0, y), (x0 + total, y), (x0 + total, y - h), (x0, y - h)], fill=tint(GREY, 0.85), color=None)
        x = x0
        for j, t in enumerate(cells):
            t = t if isinstance(t, list) else [t]
            ink = colours.get((k, j), "ink") if colours else "ink"
            for i, s in enumerate(t):
                yy = y - h / 2 + 0.42 * ((len(t) - 1) / 2 - i)
                if j == 0 and first == "left":
                    words(c, x + 0.12, yy, s, ink, "right")
                else:
                    words(c, x + wide[j] / 2, yy, s, ink)
            x += wide[j]
        mid.append(y - h / 2)
        y -= h
        c.segment((x0, y), (x0 + total, y), color=INK if k == 0 and head else METAL, width=0.9 if k == 0 and head else 0.5)
    c.segment((x0, top), (x0 + total, top), color=INK, width=0.9)
    return mid


def ion(c, x, y, r=0.13, colour=ANALYTE, plus=True, layer=3):
    c.circle((x, y), r, fill=colour, color=colour, width=0.6, layer=layer)
    if plus and r >= 0.15:
        c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color="white", width=1.0, layer=layer)
        c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), color="white", width=1.0, layer=layer)


def other(c, x, y, r=0.12, colour=DISTURB):
    """An ion that is not wanted: a square with a line."""
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=tint(colour, 0.6), color=colour, width=0.9, layer=3)
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=0.7, layer=3)


def rod(c, x0, x1, y, h=0.34):
    c.rounded_rect(x0, y - h / 2, x1, y + h / 2, 0.1, fill=tint(METAL, 0.45), color=INK, width=0.9)


def pair(c, x0, x1, y, gap=1.5):
    """Four rods from the side: one above and one below, and the two others behind them as a light band."""
    c.polygon([(x0 + 0.1, y - 0.16), (x1 - 0.1, y - 0.16), (x1 - 0.1, y + 0.16), (x0 + 0.1, y + 0.16)], fill=tint(METAL, 0.8), color=tint(METAL, 0.4), width=0.5, layer=0)
    rod(c, x0, x1, y + gap / 2)
    rod(c, x0, x1, y - gap / 2)


def flight_page(c, top, known=True):
    """The page of the problem: signal against time with three hills, at 7.460, 9.912 and 10.111 µs."""
    g = Graph(c, (6.5, 11), (0, 1.1), (0.9, 1.25, 11.9, top), [(v, f"{v:g}") for v in (7, 8, 9, 10, 11)], [], "time, µs", "signal")
    f = lambda t: hill(t, 7.460, 0.05, 0.45) + hill(t, 9.912, 0.05, 1.0) + hill(t, 10.111, 0.05, 0.6)
    c.path([g(*p) for p in many(f, 6.5, 11, 1200)], color=ANALYTE, width=1.4)
    lines(c, *g(7.46, 0.66), ["7.460 µs", "110.0712"][::-1], down=-0.42)
    lines(c, g(9.80, 1)[0], g(0, 1.02)[1], ["9.912 µs", "195.0877"], pos="left")
    lines(c, g(10.2, 1)[0], g(0, 0.72)[1], ["10.111 µs", "?"], WRONG, pos="right")
    return g


__all__ = ["ANALYTE", "BLANK", "DISTURB", "GREY", "HEAVY", "INK", "LEFT_EDGE", "LIGHT", "METAL", "PART", "RECORD", "RIGHT", "RIGHT_EDGE", "STRUT",
           "WRONG", "Graph", "cross", "flight_page", "hatch", "hill", "hook", "ion", "lines", "many", "model", "other", "page", "pair", "rod",
           "table", "tint", "words"]
