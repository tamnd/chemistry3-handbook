"""Shared by the figures of F5, Chapter 9: the list of the well water, a solver in Python and a plot in centimetres.

The solver shares no code with the Go package `bottle`. So a picture and a listing in Go are two ways to the same numbers.
"""

import functools
import math

import numpy as np
from _f5 import BAD, CHOSEN, GOOD, LOST, RAW, STRUT, page, tint
from _f5_01 import FINE, PAPER, PITCH, card, code, cross, lines, row, tick, tt

from chb.figlib import FILL

STONES = ("H+", "Ca+2", "CO3-2", "PO4-3", "NH3")
CHARGE = (1, 2, -2, -3, 0)
# name in the program, name in TeX, lg K, how often each stone stands in it
WELL = (("H+", "H^+", 0, (1, 0, 0, 0, 0)), ("Ca+2", "Ca^{2+}", 0, (0, 1, 0, 0, 0)), ("CO3-2", "CO_3^{2-}", 0, (0, 0, 1, 0, 0)),
        ("PO4-3", "PO_4^{3-}", 0, (0, 0, 0, 1, 0)), ("NH3", "NH_3", 0, (0, 0, 0, 0, 1)), ("OH-", "OH^-", -14.0, (-1, 0, 0, 0, 0)),
        ("HCO3-", "HCO_3^-", 10.329, (1, 0, 1, 0, 0)), ("CO2", "CO_2", 16.681, (2, 0, 1, 0, 0)),
        ("HPO4-2", "HPO_4^{2-}", 12.346, (1, 0, 0, 1, 0)), ("H2PO4-", "H_2PO_4^-", 19.553, (2, 0, 0, 1, 0)),
        ("H3PO4", "H_3PO_4", 21.721, (3, 0, 0, 1, 0)), ("NH4+", "NH_4^+", 9.252, (1, 0, 0, 0, 1)),
        ("CaHCO3+", "CaHCO_3^+", 11.435, (1, 1, 1, 0, 0)), ("CaCO3", "CaCO_3", 3.224, (0, 1, 1, 0, 0)),
        ("CaHPO4", "CaHPO_4", 15.085, (1, 1, 0, 1, 0)))
TOTALS = (4.7, 2.0, 4.2, 0.1, 0.2)                         # mmol/L
TEX = {name: tex for name, tex, _, _ in WELL}


def nice(tex):
    return rf"$\mathrm{{{tex}}}$"


def walk(rows=WELL, totals=TOTALS, cap=1.0, start=-7.0, most=60):
    """The walk in logarithms. Gives the logarithms of the stones, {name: mmol/L} and the largest miss before each step."""
    a = np.array([r[3] for r in rows], float)
    k = np.array([r[2] for r in rows], float)
    t = np.array(totals, float) / 1000
    x, misses = np.full(a.shape[1], start), []
    for _ in range(most):
        with np.errstate(over="ignore", invalid="ignore"):
            c = 10 ** (k + a @ x)
            f = a.T @ c - t
            misses.append(float(np.max(np.abs(f) / (np.abs(a).T @ c + np.abs(t)))))         # the same rule as in table.go
        if misses[-1] < 1e-9 or not np.all(np.isfinite(c)):
            break
        d = np.linalg.solve(math.log(10) * (a.T * c) @ a, -f)
        far = np.abs(d).max()
        if cap and far > cap:
            d *= cap / far
        x = x + d
    return x, {r[0]: 1000 * float(v) for r, v in zip(rows, c, strict=True)}, misses


@functools.cache
def well():
    x, amounts, misses = walk()
    return tuple(x), amounts, misses


def changed(name, lgk):
    return tuple((n, t, lgk if n == name else k, a) for n, t, k, a in WELL)


def bound(amounts):
    """The share of the calcium that has a partner."""
    return sum(v for n, v in amounts.items() if n in ("CaHCO3+", "CaCO3", "CaHPO4")) / TOTALS[1]


def amount(v):
    """An amount in mmol/L with three digits, as TeX."""
    if v >= 0.001:
        return f"{v:.{max(0, 2 - math.floor(math.log10(v)))}f}"
    e = math.floor(math.log10(v))
    return rf"${v / 10 ** e:.2f}\times10^{{{e}}}$"


class Plot:
    """A frame from (x0, y0) to (x1, y1) in centimetres for the numbers xs = (from, to) and ys = (from, to)."""

    def __init__(self, c, box, xs, ys):
        self.c, self.box, self.xs, self.ys = c, box, xs, ys

    def at(self, x, y):
        x0, y0, x1, y1 = self.box
        return (x0 + (x - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (y - self.ys[0]) / (self.ys[1] - self.ys[0]) * (y1 - y0))

    def axes(self, xticks=(), yticks=(), xlabel="", ylabel="", fx=str, fy=str, grid=False):
        x0, y0, x1, y1 = self.box
        c = self.c
        for y in yticks:
            _, v = self.at(0, y)
            if grid:
                c.segment((x0, v), (x1, v), color="light", width=0.5)
            c.segment((x0 - 0.09, v), (x0, v), color="ink", width=0.6)
            c.text((x0 - 0.16, v), fy(y), pos="left", gap=0, size=FINE, tick=True)
        for x in xticks:
            u, _ = self.at(x, 0)
            c.segment((u, y0 - 0.09), (u, y0), color="ink", width=0.6)
            c.text((u, y0 - 0.32), STRUT + fx(x), size=FINE, tick=True)
        c.path([(x0, y1), (x0, y0), (x1, y0)], color="ink", width=0.8)
        if xlabel:
            c.text(((x0 + x1) / 2, y0 - 0.78), STRUT + xlabel)
        if ylabel:
            c.text((x0 - 0.1, y1 + 0.33), STRUT + ylabel, pos="right", gap=0)

    def dots(self, points, r=1.3, color=CHOSEN, hollow=False):
        for x, y in points:
            self.c.point(self.at(x, y), color=color, r=r, hollow=hollow)

    def line(self, points, color=CHOSEN, width=1.6, dash="solid"):
        self.c.path([self.at(x, y) for x, y in points], color=color, width=width, dash=dash)


def power(k):
    return rf"$10^{{{k}}}$"


def box(c, x0, y0, x1, y1, fill, edge=None, width=0.9):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=edge, width=width, layer=FILL)


def say(c, x, y, words, **kw):
    """Words from the left."""
    c.text((x, y), STRUT + words, pos="right", gap=0, **kw)


def end(c, x, y, words, **kw):
    """Words up to the right."""
    c.text((x, y), STRUT + words, pos="left", gap=0, **kw)


def table(c, x, y, widths, rows, step=0.56, head=True, inks=None, size="", sizes=None):
    """A table. (x, y) is its upper left corner. The first column stands left and the others in the middle.
    inks: {(row, column): colour}. Gives the lower edge."""
    total = sum(widths)
    for r, cells in enumerate(rows):
        v = y - step * (r + 0.5)
        u = x
        for k, (w, words) in enumerate(zip(widths, cells, strict=True)):
            colour = (inks or {}).get((r, k), RAW if head and r == 0 else "ink")
            if words:
                if k == 0:
                    say(c, u + 0.12, v, words, color=colour, size=size)
                else:
                    c.text((u + w / 2, v), STRUT + words, color=colour, size=size)
            u += w
    bottom = y - step * len(rows)
    for v, thick in ((y, 1.2), (y - step, 0.7), (bottom, 1.2)):
        c.segment((x, v), (x + total, v), color="ink", width=thick)
    return bottom


def bottle(c, x, y, w, h, fill="#DCEBFA", level=0.78, edge="ink"):
    """A bottle of clear glass, seen from the side. (x, y) is the middle of its foot."""
    b, n = w / 2, 0.19 * w
    shoulder, neck = 0.66 * h, 0.8 * h
    top = min(level, 0.66) * h
    box(c, x - b, y, x + b, y + top, fill)
    c.segment((x - b, y + top), (x + b, y + top), color="muted", width=0.7)
    c.path([(x - n, y + h), (x - n, y + neck), (x - b, y + shoulder), (x - b, y), (x + b, y), (x + b, y + shoulder), (x + n, y + neck), (x + n, y + h)], color=edge, width=1.5)
    box(c, x - 1.35 * n, y + h, x + 1.35 * n, y + 1.07 * h, RAW, edge)


SHORT = ("H^+", "Ca^{2+}", "CO_3^{2-}", "PO_4^{3-}", "NH_3")
SHADES = ("#F1EFE8", "#D9ECD9", "#DCE6F7", "#FBE3C2", "#E9DDF3")       # one light tint for each stone, always with its formula


def tile(c, x, y, k, w=1.15, h=0.72, minus=False, size=""):
    """A building stone as a tile with its formula. (x, y) is its middle. minus: the stone is taken away."""
    box(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, "white" if minus else SHADES[k], LOST if minus else "ink", 1.0)
    c.text((x, y), STRUT + nice(SHORT[k]), size=size, color=LOST if minus else "ink")
    if minus:
        c.segment((x - w / 2, y - h / 2), (x + w / 2, y + h / 2), color=LOST, width=1.1)


X, AMOUNTS, MISSES = well()
assert abs(X[0] + 7.601) < 5e-4 and len(MISSES) == 15 and abs(100 * bound(AMOUNTS) - 7.76) < 0.01
assert abs(AMOUNTS["HCO3-"] - 3.862) < 5e-4 and abs(AMOUNTS["CO2"] - 0.2176) < 5e-5

__all__ = ["AMOUNTS", "BAD", "CHARGE", "CHOSEN", "FINE", "GOOD", "LOST", "MISSES", "PAPER", "PITCH", "RAW", "SHADES", "SHORT", "STONES", "STRUT", "TEX", "TOTALS",
           "WELL", "X", "Plot", "amount", "bottle", "bound", "box", "card", "changed", "code", "cross", "end", "lines", "nice", "page",
           "power", "row", "say", "table", "tick", "tile", "tint", "tt", "walk"]
