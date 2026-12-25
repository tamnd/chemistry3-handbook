"""Shared by the figures of M1, Chapter 5: the two shares of the Flory distribution, the sheet of random digits and its chains, and the measured
distribution of the polyethylene SRM 1475."""

import csv
import math
import random

from _m1_04 import GREY, ONE, THREE, TWO, WRONG, coil, cross, dot, dots, end, graph, lines, pack, page, panel, rod, squares, tint, words

from chb.figlib.tikz import FILL

CASES = [(0.90, "series1", "solid"), (0.98, "series2", "dashed"), (0.995, "series3", "solid")]
SEED = 39                                               # the start of the sheet of the lab
CUT = 9                                                 # the digit that ends a chain


def num(p, x):
    """The share of the chains with x units."""
    return p ** (x - 1) * (1 - p)


def share(p, x):
    """The share of the mass in chains of x units."""
    return x * p ** (x - 1) * (1 - p) ** 2


def sheet(seed=SEED, n=1000):
    dice = random.Random(seed)
    return [dice.randrange(10) for _ in range(n)]


def cut(digits):
    """The lengths of the chains that end with a 9, and the number of digits that are left over."""
    out, k = [], 0
    for d in digits:
        k += 1
        if d == CUT:
            out.append(k)
            k = 0
    return out, k


def digit_row(c, x, y, digits, step, colour="ink"):
    for k, d in enumerate(digits):
        words(c, x + k * step, y, str(d), colour)


def cut_row(c, x, y, digits, wide, step, down, ink, mark):
    """Digits in rows of `wide`, with a line after each 9 and the length of each finished chain over its middle."""
    start = 0
    for k, d in enumerate(digits):
        r, q = divmod(k, wide)
        a, b = x + q * step, y - r * down
        words(c, a, b, str(d), ink if d == CUT else "ink")
        if d == CUT:
            c.segment((a + step / 2, b - 0.3), (a + step / 2, b + 0.42), color=mark, width=1.5)
            n = k - start + 1
            m = max(start, k - q)                       # the part of the chain that lies in this row
            mid = (m % wide + q) / 2
            words(c, x + mid * step, b + 0.62, str(n), mark)
            c.segment((x + (m % wide) * step - 0.12, b + 0.36), (a + 0.12, b + 0.36), color=mark, width=0.6)
            start = k + 1


def area(c, f, pts, colour, k=0.72, floor=0.0):
    """The area between a curve and the axis."""
    c.polygon([f(pts[0][0], floor), *[f(x, y) for x, y in pts], f(pts[-1][0], floor)], fill=tint(colour, k), color=None, layer=FILL)


def bars(c, f, pts, wide, colour):
    for x, y in pts:
        a, b = f(x - wide / 2, 0), f(x + wide / 2, y)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=colour, color=None, layer=FILL)


def certificate():
    """[(log10 of the molar mass, percent of the mass below)] of SRM 1475."""
    with open("data/M1/srm-1475/extract/distribution.csv", newline="", encoding="utf-8") as f:
        return [(float(r["log10_molar_mass"]), float(r["mass_percent_below"])) for r in csv.DictReader(f)]


def per_decade(xn, x):
    """The mass in percent for each factor of ten in x, for a long Flory crowd with the number average xn."""
    p = 1 - 1 / xn
    return 100 * math.log(10) * x * x * math.exp((x - 1) * math.log(p)) * (1 - p) ** 2


__all__ = ["CASES", "GREY", "ONE", "THREE", "TWO", "WRONG", "area", "bars", "certificate", "coil", "cross", "cut", "cut_row", "digit_row", "dot", "dots", "end", "graph", "lines", "num", "pack",
           "page", "panel", "per_decade", "rod", "share", "sheet", "squares", "tint", "words"]
