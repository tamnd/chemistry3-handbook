"""Shared by the figures of T2, Chapter 1: a graph with its words, walkers with a coin, the row of ten boxes, the profile of a
layer that spreads in a deep glass and in a closed cup, and a glass in front of slanted stripes.

Each number is computed here from the constants of _t2_numbers.py, and an `assert` compares it with the text.
"""

import csv
import math
import random
from pathlib import Path

from _t2 import GREY, MOLECULES, STILL, SUGAR, WATER, page, words
from _t2_numbers import D_SUGAR, DAY, clock, reach

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, tint
from chb.figlib import physics as ph

ROOT = Path(__file__).resolve().parents[2]
BELLS = (WATER, MOLECULES, SUGAR)


# ---------------------------------------------------------------------------------------------- a graph
def graph(c, where, xr, yr, xt, yt, xname="", yname="", over=0.18, low=0.78, high=0.42, **kw):
    """A frame with its axes. The name of the upright axis stands over it, the other one under the middle of the graph."""
    f = ph.Frame(c, xr, yr, box=where)
    f.axes("", "", xticks=xt, yticks=yt, over=over, **kw)
    if xname:
        words(c, (where[0] + where[2]) / 2, where[1] - low, xname)
    if yname:
        words(c, where[0] - 0.35, where[3] + high, yname, pos="right")
    return f


def ten(p):
    """The number of a tick on an axis that goes in powers of ten."""
    return {0: "1", 1: "10", 2: "100", 3: "1000", -1: "0.1", -2: "0.01"}.get(p, f"$10^{{{p}}}$")


def under(c, g, f, a, b, colour, k=0.82, n=120):
    """The area under a line, as a light tint."""
    pts = [g(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]
    c.path([g(a, 0), *pts, g(b, 0)], closed=True, color=None, fill=tint(colour, k), layer=BACK)


def rect(c, x0, y0, x1, y1, colour="ink", fill=None, k=0.85, width=1.0, layer=FILL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(fill, k) if fill else None, color=colour, width=width, layer=layer)


# ---------------------------------------------------------------------------------------------- the coin
def person(c, x, y, h=0.8, colour="ink", k=0.0):
    """A walker who stands; (x, y) is the place of the feet and h the height."""
    kw = {"color": tint(colour, k) if k else colour, "width": 1.6 if h > 0.6 else 1.1}
    c.circle((x, y + 0.88 * h), 0.12 * h, fill=kw["color"], layer=MARK, **kw)
    c.segment((x, y + 0.76 * h), (x, y + 0.40 * h), **kw)
    for s in (1, -1):
        c.segment((x, y + 0.40 * h), (x + s * 0.16 * h, y), **kw)
        c.segment((x, y + 0.68 * h), (x + s * 0.20 * h, y + 0.45 * h), **kw)


def coin(c, x, y, word, r=0.34, colour=STILL):
    c.circle((x, y), r, color=colour, width=1.0, fill=tint(colour, 0.75), layer=FILL)
    c.circle((x, y), 0.82 * r, color=tint(colour, 0.3), width=0.4, layer=FILL)
    words(c, x, y, word)


def crowd(steps, start=0):
    """The share of the walkers at each place after a number of steps, from all ways of the coins."""
    n = steps
    return {start + 2 * k - n: math.comb(n, k) / 2**n for k in range(n + 1)}


assert all(abs(sum(p * x * x for x, p in crowd(n).items()) - n) < 1e-9 for n in (1, 4, 16, 64, 100, 400))


def walk(rng, n):
    """The places of one walker with a fair coin."""
    out = [0]
    for _ in range(n):
        out.append(out[-1] + rng.choice((1, -1)))
    return out


# ---------------------------------------------------------------------------------------------- ten boxes
def next_boxes(row):
    """A quarter goes to each neighbour, half stays, and what would go through the wall stays, too."""
    wide = [row[0], *row, row[-1]]
    return [(wide[i - 1] + 2 * wide[i] + wide[i + 1]) / 4 for i in range(1, len(row) + 1)]


def boxes(steps, row=(64,) * 5 + (0,) * 5):
    row = list(row)
    for _ in range(steps):
        row = next_boxes(row)
    return row


assert boxes(3) == [64, 64, 63, 57, 42, 22, 7, 1, 0, 0] and abs(sum(boxes(48)) - 320) < 1e-9
assert boxes(4, [0] * 4 + [256] + [0] * 5) == [1, 8, 28, 56, 70, 56, 28, 8, 1, 0]


# ---------------------------------------------------------------------------------------------- profiles
def layer(x, t, h, d=D_SUGAR):
    """The concentration at the height x above the bottom after the time t, when a layer of the height h was even at the start and the
    glass goes on for ever upwards. The start is 1."""
    s = math.sqrt(4 * d * t)
    return 0.5 * (math.erf((h - x) / s) + math.erf((h + x) / s))


def steep(x, t, h, d=D_SUGAR):
    """The size of the slope of `layer`, for 1 m."""
    s = math.sqrt(4 * d * t)
    return abs(math.exp(-(((h - x) / s) ** 2)) - math.exp(-(((h + x) / s) ** 2))) / (s * math.sqrt(math.pi))


def closed(x, t, depth=0.08, d=D_SUGAR):
    """The share of the final concentration at the height x in a closed cup, when all sugar was at the bottom at the start."""
    s = 4 * d * t
    return sum(2 * depth / math.sqrt(math.pi * s) * math.exp(-((x - 2 * k * depth) ** 2) / s) for k in range(-6, 7))


assert round(100 * closed(0.08, 7 * DAY)) == 3 and round(100 * closed(0.08, 71 * DAY), 1) == 98.5 and 0.495 < closed(0.08, 20 * DAY) < 0.51


# ---------------------------------------------------------------------------------------------- the glass in front of the stripes
def glass(c, x, y, w, h, colour=GREY, width=1.5):
    """The outline of a glass that is open above."""
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], color=colour, width=width, layer=MAIN)


def striped(c, x, y, w, h, bend, step=0.42, lean=0.55, side=0.32, colour="ink", water=None):
    """A page with slanted stripes from x - side to x + w + side, seen through a glass with the walls x and x + w and the water to the
    height h over y. `bend` gives the shift of a stripe in cm at a height over y."""
    left, right, top = x - side, x + w + side, y + h + 0.5
    rect(c, left, y - 0.0, right, top, colour=tint(GREY, 0.4), fill=GREY, k=0.96, width=0.6, layer=BACK)
    if water:
        rect(c, x, y, x + w, y + h, colour=None, fill=water, k=0.88, width=0, layer=BACK)
    n = 90
    start = left - (top - y) / lean
    for i in range(int((right - start) / step) + 2):
        a = start + i * step + 0.1
        run = []
        for inside in (False, True):
            for j in range(n + 1):
                v = y + (top - y) * j / n
                u = a + (v - y) / lean * 1.0
                if inside:
                    if v > y + h:
                        continue
                    u += bend(v - y)
                run.append((inside, u, v))
        for inside in (False, True):
            part = []
            for k, u, v in [r for r in run if r[0] == inside] + [(None, 0, 0)]:
                ok = k is not None and (x < u < x + w if inside else left < u < right and (not x < u < x + w or v > y + h))
                if ok:
                    part.append((u, v))
                else:
                    if len(part) > 1:
                        c.path(part, color=colour, width=0.9, layer=FILL)
                    part = []


# ---------------------------------------------------------------------------------------------- water in water
def water_table():
    """(°C, D in 1e-9 m2/s) from 0 to 50 °C, the values of Easteal and others in data/F1/water-diffusion."""
    with open(ROOT / "data/F1/water-diffusion/extract/water.csv", encoding="utf-8") as f:
        rows = [(round(float(r["T_K"]) - 273.15), float(r["D_um2_per_ms"])) for r in csv.DictReader(f) if r["set"] == "easteal1989"]
    return [r for r in rows if r[0] <= 50]


__all__ = ["BACK", "BELLS", "D_SUGAR", "DAY", "FILL", "FULL", "MAIN", "MARK", "boxes", "clock", "closed", "coin", "crowd", "glass", "graph",
           "layer", "math", "next_boxes", "page", "person", "random", "reach", "rect", "steep", "striped", "ten", "under", "walk", "water_table"]
