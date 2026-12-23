"""Shared by the figures of A1, Chapter 11: one or more plots on a page in centimetres, the points of a calibration, what is left of
them after a line, the best line itself, and a cell with a yellow or a blue liquid.

The points of the ruler are blue, the soup is red, the water beside it is grey, and what is left stands on thin stems.
"""

import csv
import math
from pathlib import Path

import numpy as np
from _a1 import ANALYTE, GREY, INDICATOR, PRODUCT, RIGHT, STRUT, TITRANT, WRONG, cross, hook, page, tint

from chb.figlib import physics as ph

W = 13.46                                                    # the width of a page across the text, in centimetres
SOUP, WATER = WRONG, GREY
C = (0, 2, 4, 6, 8, 10)                                      # the standards of the chapter in mg/L
A = (0.001, 0.102, 0.199, 0.302, 0.401, 0.501)
YELLOW = ("#FFFDF0", "#FFF6B8", "#FDEB7F", "#F9DE4B", "#F2CD1E", "#E3B505")


def best(x, y, w=None):
    """The best line: (constant, slope, scatter, r squared, what is left)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    w = np.ones(len(x)) if w is None else np.asarray(w, float)
    mx, my = (w * x).sum() / w.sum(), (w * y).sum() / w.sum()
    b = (w * (x - mx) * (y - my)).sum() / (w * (x - mx) ** 2).sum()
    a = my - b * mx
    d = y - a - b * x
    return a, b, math.sqrt((d ** 2).sum() / (len(x) - 2)), 1 - (d ** 2).sum() / ((y - y.mean()) ** 2).sum(), d


def back(c0, m, n, mean, spread, s, b):
    """The uncertainty of a value read back, eq:cal-read-back. m is None for no end of readings."""
    return s / b * math.sqrt((1 / m if m else 0) + 1 / n + (c0 - mean) ** 2 / spread)


def pontius():
    """The forty points of the load cell: loads in millions of units, deflections."""
    f = Path(__file__).resolve().parents[2] / "data/A1/pontius/extract/points.csv"
    rows = [(float(r["load"]), float(r["deflection"])) for r in csv.DictReader(f.open())]
    x, y = np.array(rows).T
    return (x / 1e6 if x.max() > 100 else x), y


def square(x, y):
    """The best curve with a square: the three numbers and what is left."""
    k = np.polyfit(x, y, 2)[::-1]
    return k, y - k[0] - k[1] * x - k[2] * x ** 2


def plot(c, box, xr, yr, xt=(), yt=(), xname="", yname="", xl=None, yl=None, grid=True, xat=None, head="", drop=0.82):
    """A plot in the box, with the name of the upright axis above it at the left and the name of the level axis below it."""
    f = ph.Frame(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl, grid=grid, xat=xat, over=0.15)
    if yname:
        c.text((box[0] - 0.25, box[3] + 0.42), STRUT + yname, pos="right", color="mutedtext")
    if xname:
        c.text(((box[0] + box[2]) / 2, box[1] - drop), STRUT + xname, color="mutedtext")
    if head:
        c.text(((box[0] + box[2]) / 2, box[3] + (0.95 if yname else 0.42)), STRUT + head)
    return f


def dots(f, xs, ys, colour=ANALYTE, r=0.085, hollow=False, width=1.1):
    for x, y in zip(xs, ys, strict=True):
        f.c.circle(tuple(f(x, y)), r, n=20, fill="white" if hollow else colour, color=colour, width=width)


def rests(f, xs, ds, colour=ANALYTE, r=0.075, stem=True):
    """What is left of the points: dots on stems that begin at zero."""
    f.c.segment(tuple(f(f.xr[0], 0)), tuple(f(f.xr[1], 0)), color="ink", width=1.0)
    for x, d in zip(xs, ds, strict=True):
        if stem:
            f.c.segment(tuple(f(x, 0)), tuple(f(x, d)), color=tint(colour, 0.45), width=1.3)
    dots(f, xs, ds, colour, r)


def cell(c, x, y, w, h, fill, level=0.8, edge="#5B6472"):
    """A square cell of clear plastic, w wide and h high, with its lower left corner at (x, y)."""
    if fill:
        c.polygon([(x + 0.04, y + 0.04), (x + w - 0.04, y + 0.04), (x + w - 0.04, y + level * h), (x + 0.04, y + level * h)], fill=fill, color=None)
        c.segment((x + 0.04, y + level * h), (x + w - 0.04, y + level * h), color=edge, width=0.5)
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], color=edge, width=1.2)


def yellow(conc):
    """The colour of a cell with conc mg/L of the yellow dye, from nearly white to deep yellow."""
    t = 1 - math.exp(-conc / 5.5)
    lo, hi = (0xFF, 0xFE, 0xF6), (0xE8, 0xB4, 0x00)
    return "#" + "".join(f"{round(p + (q - p) * t):02X}" for p, q in zip(lo, hi, strict=True))


def band(f, fn, wide, x0, x1, colour, k=0.8, n=60):
    """The strip of half width wide(x) around the curve fn."""
    xs = np.linspace(x0, x1, n + 1)
    up, down = [tuple(f(x, fn(x) + wide(x))) for x in xs], [tuple(f(x, fn(x) - wide(x))) for x in xs[::-1]]
    f.c.polygon(up + down, fill=tint(colour, k), color=None)


A0, B, S, R2, REST = best(C, A)
assert (round(A0, 4), round(B, 4), round(S, 4)) == (0.0010, 0.0500, 0.0012)

__all__ = ["A", "A0", "ANALYTE", "B", "C", "GREY", "INDICATOR", "PRODUCT", "R2", "REST", "RIGHT", "S", "SOUP", "STRUT", "TITRANT", "W", "WATER", "WRONG", "YELLOW",
           "back", "band", "best", "cell", "cross", "dots", "hook", "page", "plot", "pontius", "rests", "square", "tint", "yellow"]
