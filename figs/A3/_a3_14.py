"""Shared by the figures of Chapter 14 of A3: words, tables, people, the cup, the coin, the bottle and the hill of melting.

    page(c, FULL, 2.8)
    table(c, 0.2, 6.8, (3, 5, 5), [["", "tea", "coin"], ...])
    person(c, 2.0, 3.0)
    tea(c, 2.0, 1.0)

All lengths are centimetres on the page. The numbers of the hill are those of the example of benzoic acid in the text.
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

__all__ = [
    "ANALYTE",
    "BLANK",
    "DISTURB",
    "FACTOR",
    "GREY",
    "INK",
    "METAL",
    "PART",
    "PURE",
    "RIGHT",
    "TEA",
    "WATER",
    "WRONG",
    "Graph",
    "bottle",
    "bubble",
    "coin",
    "cross",
    "end",
    "hatch",
    "hill",
    "hook",
    "leaning",
    "lines",
    "model",
    "page",
    "person",
    "rect",
    "strike",
    "table",
    "tea",
    "tint",
    "words",
]

INK, METAL, WATER, TEA = "#334155", "#94A3B8", "#DBEAFE", "#D9A05B"
PURE = 395.52                                  # K, the melting point of pure benzoic acid
FACTOR = 8.314462618 * PURE ** 2 / 18000       # K for a share of 1, the factor R T0^2 / dH of the text


def end(x):
    """The temperature at which the last crystal goes, with a share x of strangers."""
    return PURE - FACTOR * x


def leaning(x, t):
    """The share that melts for one degree at t, with a share x of strangers. It ends at `end(x)`."""
    return FACTOR * x / (PURE - t) ** 2 if t <= end(x) else 0.0


def hill(x, start=380.0, n=240):
    """The points of the hill from `start` to its end, and down to zero there."""
    last = end(x)
    gaps = [(PURE - start) * ((PURE - last) / (PURE - start)) ** (k / n) for k in range(n + 1)]
    return [*[(PURE - d, FACTOR * x / d ** 2) for d in gaps], (last, 0.0)]


def words(c, x, y, t, colour="ink", pos="center"):
    c.text((x, y), STRUT + (f"${t}$" if t[:1] == "-" else t.replace(" %", r"\,\%")), pos=pos, color=colour, gap=0)


def lines(c, x, y, rows, colour="ink", pos="center", down=0.42):
    for k, t in enumerate(rows):
        words(c, x, y - down * k, t, colour, pos)


def rect(c, x0, y0, x1, y1, fill="white", colour=INK, width=1.0, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=colour, width=width, **kw)


def strike(c, x, y, t, wide, colour=WRONG):
    """A word that is crossed out, its middle at (x, y)."""
    words(c, x, y, t, "mutedtext")
    c.segment((x - wide / 2, y - 0.16), (x + wide / 2, y + 0.2), color=colour, width=1.0, layer=4)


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
                if first == "all" or (j == 0 and first == "left"):
                    words(c, x + 0.12, yy, s, ink, "right")
                else:
                    words(c, x + wide[j] / 2, yy, s, ink)
            x += wide[j]
        mid.append(y - h / 2)
        y -= h
        c.segment((x0, y), (x0 + total, y), color=INK if k == 0 and head else METAL, width=0.9 if k == 0 and head else 0.5)
    c.segment((x0, top), (x0 + total, top), color=INK, width=0.9)
    return mid


class Graph:
    """Two axes with ticks in the box (x, y, wide, high). Ticks are numbers or pairs (number, word). Call it for a place."""

    def __init__(self, c, xr, yr, place, xt, yt, xlabel, ylabel, logx=False, logy=False):
        self.fx, self.fy = (math.log10 if logx else float), (math.log10 if logy else float)
        self.xr, self.yr, self.p = [self.fx(v) for v in xr], [self.fy(v) for v in yr], place
        x, y, w, h = place
        c.path([(x, y + h), (x, y), (x + w, y)], color=INK, width=0.9)
        for v in xt:
            v, t = v if isinstance(v, tuple) else (v, f"{v:,}")
            u = self(v, yr[0])[0]
            c.segment((u, y), (u, y - 0.1), color=INK, width=0.7)
            words(c, u, y - 0.32, t)
        for v in yt:
            v, t = v if isinstance(v, tuple) else (v, f"{v:,}")
            q = self(xr[0], v)[1]
            c.segment((x, q), (x - 0.1, q), color=INK, width=0.7)
            words(c, x - 0.18, q, t, pos="left")
        if xlabel:
            words(c, x + w / 2, y - 0.78, xlabel)
        if ylabel:
            words(c, x - 0.1, y + h + 0.34, ylabel, pos="right")

    def __call__(self, u, v):
        x, y, w, h = self.p
        return x + w * (self.fx(u) - self.xr[0]) / (self.xr[1] - self.xr[0]), y + h * (self.fy(v) - self.yr[0]) / (self.yr[1] - self.yr[0])


def person(c, x, y, colour=GREY, size=1.0):
    """A head and two shoulders. (x, y) is the middle of the lower edge."""
    s = size
    c.path([(x - 0.75 * s, y), (x - 0.7 * s, y + 0.55 * s), (x - 0.35 * s, y + 0.85 * s), (x + 0.35 * s, y + 0.85 * s), (x + 0.7 * s, y + 0.55 * s), (x + 0.75 * s, y)],
           color=colour, width=1.2, closed=True, fill=tint(colour, 0.7))
    c.circle((x, y + 1.25 * s), 0.36 * s, fill=tint(colour, 0.85), color=colour, width=1.2)


def bubble(c, x0, y0, x1, y1, tip, colour=GREY, fill="white"):
    """What a person says: a frame, and a small tail that points to `tip`."""
    m = min(max(tip[0], x0 + 0.5), x1 - 0.5)
    edge = y0 if tip[1] < y0 else y1
    c.rounded_rect(x0, y0, x1, y1, 0.18, color=colour, width=1.0, fill=fill, layer=2)
    c.path([(m - 0.16, edge), tip, (m + 0.16, edge)], color=colour, width=1.0, fill=fill, layer=2)
    c.segment((m - 0.14, edge), (m + 0.14, edge), color=fill, width=1.8, layer=3)


def tea(c, x, y, size=1.0):
    """A cup of tea that stands at (x, y)."""
    s = size
    c.path([(x + 0.55 * s, y + 0.75 * s), (x + 0.9 * s, y + 0.72 * s), (x + 0.85 * s, y + 0.3 * s), (x + 0.45 * s, y + 0.25 * s)], color=INK, width=1.6, smooth=True)
    c.polygon([(x - 0.4 * s, y), (x + 0.4 * s, y), (x + 0.6 * s, y + s), (x - 0.6 * s, y + s)], fill="white", color=INK, width=1.2, layer=2)
    c.polygon([(x - 0.37 * s, y + 0.06 * s), (x + 0.37 * s, y + 0.06 * s), (x + 0.53 * s, y + 0.8 * s), (x - 0.53 * s, y + 0.8 * s)], fill=TEA, color=None, layer=3)


def coin(c, x, y, r=0.45, colour=METAL, word=""):
    c.circle((x, y), r, fill=tint(colour, 0.6), color=INK, width=1.2, layer=2)
    c.circle((x, y), 0.83 * r, fill=None, color=INK, width=0.6, layer=3)
    if word:
        words(c, x, y, word)


def bottle(c, x, y, size=1.0, liquid=WATER):
    """A bottle that stands at (x, y)."""
    s = size
    out = [(-0.4, 0), (0.4, 0), (0.4, 1.25), (0.15, 1.7), (0.15, 2.05), (-0.15, 2.05), (-0.15, 1.7), (-0.4, 1.25)]
    c.polygon([(x + a * s, y + b * s) for a, b in out], fill=liquid, color=INK, width=1.2, layer=2)
    rect(c, x - 0.19 * s, y + 2.05 * s, x + 0.19 * s, y + 2.22 * s, INK, layer=2)
    rect(c, x - 0.4 * s, y + 0.4 * s, x + 0.4 * s, y + 1.0 * s, "white", width=0.8, layer=3)
