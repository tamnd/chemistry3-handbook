"""Shared by the figures of Chapter 11 of A3: words, axes, tables, the stick, the cup and the box with the number.

    page(c, FULL, 2.6)
    cup(c, 1, 5, 0.5, 3.2)
    stick(c, 3, 1.2, 5.4)
    screen(c, 7, 3, "3.10")

All lengths are centimetres on the page. All voltages are millivolts.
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
from _a3_numbers import nernst
from chb.figlib import tint

__all__ = [
    "ANALYTE",
    "BLANK",
    "DISTURB",
    "GLASS",
    "GREY",
    "INK",
    "METAL",
    "PART",
    "RIGHT",
    "WATER",
    "WRONG",
    "Graph",
    "cross",
    "cup",
    "hatch",
    "hook",
    "ion",
    "lines",
    "many",
    "model",
    "nernst",
    "other",
    "page",
    "resistor",
    "ring",
    "screen",
    "slow",
    "stick",
    "table",
    "tint",
    "with_rival",
    "words",
]

INK = "#334155"
METAL = "#94A3B8"
WATER = "#DBEAFE"
GLASS = "#0E7490"

TAU, FIRST, LAST = 8.0, 4.0, 7.0          # the slow stick of @fig:sen-drift-to-the-value: seconds, the last cup, this cup


def slow(t, first=FIRST, last=LAST):
    """The pH that a slow stick shows t seconds after the change of the cup."""
    return last + (first - last) * math.exp(-t / TAU)


def with_rival(ph, k, a):
    """The pH that a glass shows with the selectivity coefficient k and the activity a of sodium."""
    return -math.log10(10 ** -ph + k * a)


def words(c, x, y, t, colour="ink", pos="center"):
    c.text((x, y), STRUT + (f"${t}$" if t[:1] == "-" else t.replace(" %", r"\,\%")), pos=pos, color=colour, gap=0)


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


def ring(c, x, y, r=0.12, colour=INK, fill="white"):
    c.circle((x, y), r, fill=fill, color=colour, width=1.4, layer=3)


def cup(c, x0, x1, y0, y1, level=0.75, colour=WATER):
    """A cup that is open above, with a liquid up to the share `level` of its height."""
    y = y0 + level * (y1 - y0)
    c.polygon([(x0, y0), (x1, y0), (x1, y), (x0, y)], fill=colour, color=None, layer=0)
    c.segment((x0, y), (x1, y), color=METAL, width=0.8)
    c.path([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], color=INK, width=1.3)


def stick(c, x, y, top, wide=0.6, colour=GLASS, bulb=True):
    """A stick with a bulb of glass at its end. (x, y) is the middle of the bulb, and `top` is the upper end."""
    r = 0.62 * wide
    c.polygon([(x - wide / 2, y + 0.75 * r), (x + wide / 2, y + 0.75 * r), (x + wide / 2, top), (x - wide / 2, top)], fill="white", color=INK, width=1.1, layer=2)
    if bulb:
        c.circle((x, y), r, fill=tint(colour, 0.75), color=colour, width=1.6, layer=3)
    c.segment((x, y + 0.2 * r), (x, top), color=METAL, width=1.1, layer=4)


def screen(c, x, y, t, wide=1.9, high=1.0):
    """A small box with a number, its middle at (x, y)."""
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, 0.14, color=INK, width=1.2, fill=tint(GREY, 0.9))
    c.rounded_rect(x - wide / 2 + 0.15, y - 0.3, x + wide / 2 - 0.15, y + 0.3, 0.05, color=INK, width=0.7, fill="white")
    words(c, x, y, t)


def resistor(c, x, y0, y1, colour=INK, wide=0.42):
    """A resistance in a wire that goes from y0 up to y1."""
    c.rounded_rect(x - wide / 2, y0, x + wide / 2, y1, 0.04, color=colour, width=1.4, fill=tint(colour, 0.85))
