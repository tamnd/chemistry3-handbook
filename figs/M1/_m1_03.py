"""Shared by the figures of M1, Chapter 3: words, tables, the axes of a graph, coils, straight chains, the marks of the two averages, and the
measured curve of SRM 1475 with everything that is computed from it.

    page(c, FULL, 2.6)                              the canvas in centimetres
    say(c, 6.7, 3, ["two lines", "of words"])       words, the first line at the height 3
    g = Graph(c, (1.4, 1.0, 13, 6), (2.8, 5.9), (0, 100))    the frame of a graph; g.x(v) and g.y(v) are places on the page
    log_axis(g)                                     ticks at 1000, 10,000 and 100,000 g/mol under a graph of log M
    coil(c, 3, 2, 0.5, seed=4)                      a loose coil in a circle of radius 0.5
    mark(c, 3, 2, "n")                              the mark of an average: a blue disc for the number, an orange diamond for the mass

ROWS are the 57 lines of the certificate and STRIPS the 56 strips between them. forty() gives forty chains that are drawn by lot from the curve;
Chapters 5, 7, 10, 13 and 14 may use them too.

In all pictures of this chapter blue is the answer of the chains and orange the answer of the grams, and a disc and a diamond repeat it.
"""

import csv
import math
import os
import random

from _m1 import GREY, ONE, RIGHT, STRUT, THREE, TWO, WRONG, bead, cross, hook, page, says, tint
from _m1_numbers import SRM1475, averages

from chb.figlib import FULL, figure

W = 2.54 * FULL
NUM, MASS = ONE, TWO                                    # each chain has a voice, each gram has a voice
INK, SOFT, GRID = "ink", "#D1D5DB", "#E5E7EB"
GEL, LIQUID = "#EADFC8", "#DCEBF5"
LABEL = (SRM1475["n"][0], SRM1475["w"][0])                # the two numbers of the certificate


# ---------------------------------------------------------------------------------------------- the measured curve
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
with open(os.path.join(ROOT, "data", "M1", "srm-1475", "extract", "distribution.csv"), encoding="utf-8") as _f:
    ROWS = [(float(a), float(b)) for a, b in list(csv.reader(_f))[1:]]
with open(os.path.join(ROOT, "data", "M1", "srm-1475", "extract", "fractions.csv"), encoding="utf-8") as _f:
    FRACTIONS = list(csv.DictReader(_f))


def below(x):
    """The percentage of the mass below log M = x, with a straight line between two lines of the certificate."""
    if x <= ROWS[0][0]:
        return 0.0
    for (a, p), (b, q) in zip(ROWS, ROWS[1:], strict=False):
        if x <= b:
            return p + (q - p) * (x - a) / (b - a)
    return 100.0


def strips(rows, how="middle"):
    """The strips between these lines, each as (lower log M, upper log M, share of the mass, molar mass that stands for the strip)."""
    at = {"lower": lambda a, b: a, "middle": lambda a, b: (a + b) / 2, "upper": lambda a, b: b}[how]
    return [(a, b, (q - p) / 100, 10 ** at(a, b)) for (a, p), (b, q) in zip(rows, rows[1:], strict=False)]


def both(cut):
    """The number average and the mass average of a list of strips."""
    mass = sum(s[2] for s in cut)
    return mass / sum(w / m for _, _, w, m in cut), sum(w * m for _, _, w, m in cut) / mass


def lines(edges):
    """The lines of the curve at these values of log M."""
    return [(e, below(e)) for e in edges]


STRIPS = strips(ROWS)
EIGHT = strips(lines([2.800, 3.427, 3.725, 4.014, 4.292, 4.560, 4.868, 5.161, 5.87]))
assert len(ROWS) == 57 and [round(v) for v in both(STRIPS)] == [16801, 49961]
assert [round(v) for v in both(EIGHT)] == [15947, 55302]


def hill(cut=None, scale=0.05):
    """The outline of the strips as a step line: the height is the share of the mass in percent for each step of `scale` in log M."""
    out = []
    for a, b, w, _ in STRIPS if cut is None else cut:
        h = 100 * w * scale / (b - a)
        out += [(a, h), (b, h)]
    return out


def soft_hill(rows=None, step=0.02, width=0.045):
    """The hill as a smooth line, for a picture in which no strip is meant: the climb of the curve within `width` on both sides."""
    f = below if rows is None else rows
    return [(x, (f(x + width) - f(x - width)) * 0.05 / (2 * width)) for x in (2.7 + step * k for k in range(int(3.32 / step) + 1))]


def count(m):
    """The count at which a chain of the molar mass m leaves the column of 1972, from the three constants of Ross and Frolen."""
    return (0.106 + math.sqrt(0.106 ** 2 + 4 * 0.0051 * (7.4 - math.log10(m)))) / (2 * 0.0051)


def mass_at(v):
    """The molar mass that leaves at the count v."""
    return 10 ** (7.4 + 0.106 * v - 0.0051 * v * v)


assert round(count(mass_at(36.0)), 6) == 36 and round(mass_at(34), -3) == 128_000


def forty(seed=1475):
    """Forty chains out of the bottle, each drawn by lot, so that each chain has the same chance. The longest comes first."""
    dice, weight = random.Random(seed), [w / m for _, _, w, m in STRIPS]
    out = []
    for a, b, _, _ in dice.choices(STRIPS, weights=weight, k=40):
        out.append(10 ** dice.uniform(a, b))
    return sorted(out, reverse=True)


# ---------------------------------------------------------------------------------------------- words, frames and tables
def say(c, x, y, words, pos="center", color=INK, size="footnotesize", lead=0.42):
    """Words on one or several lines. words is a string or a list of strings; y is the height of the first line."""
    for k, line in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - k * lead), line if line.startswith("$") else STRUT + line, pos=pos, gap=0, color=color, size=size)


def bold(words):
    return rf"\textbf{{{words}}}"


def frame(c, x0, y0, x1, y1, color=GREY, fill="white", width=0.8, dash="solid", r=0.09):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, dash=dash)


def rect(c, x0, y0, x1, y1, color=GREY, fill="white", width=0.8, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=fill, width=width, **kw)


def table(c, x0, top, widths, rows, h=0.6, head=1, lead=0.4, align=None, inks=None):
    """A table from the height top down. A cell is a string or a list of lines, and h is the height of a row or a list of heights. align has l, r
    or c for each column, and inks a colour for each column. Gives the middle of each row."""
    hs, y, mids = [h] * len(rows) if isinstance(h, int | float) else h, top, []
    x1, align, inks = x0 + sum(widths), align or "l" * len(widths), inks or [INK] * len(widths)
    for k, (row, hh) in enumerate(zip(rows, hs, strict=True)):
        if k < head:
            rect(c, x0, y - hh, x1, y, None, "#F1F3F6", 0)
        x, mid = x0, y - hh / 2
        for w, cell, a, ink in zip(widths, row, align, inks, strict=True):
            cell = [cell] if isinstance(cell, str) else cell
            if cell and cell[0]:
                p, side = {"l": (x + 0.12, "right"), "r": (x + w - 0.15, "left"), "c": (x + w / 2, "center")}[a]
                say(c, p, mid + lead * (len(cell) - 1) / 2, cell, pos=side, lead=lead, color=ink)
            x += w
        y -= hh
        mids.append(mid)
        c.segment((x0, y), (x1, y), color=SOFT, width=0.7)
    return mids


class Graph:
    """A frame for a graph: rect is (x0, y0, x1, y1) in centimetres, xs and ys are the ranges of the two axes."""

    def __init__(self, c, rect, xs, ys):
        self.c, self.r, self.xs, self.ys = c, rect, xs, ys

    def x(self, v):
        return self.r[0] + (self.r[2] - self.r[0]) * (v - self.xs[0]) / (self.xs[1] - self.xs[0])

    def y(self, v):
        return self.r[1] + (self.r[3] - self.r[1]) * (v - self.ys[0]) / (self.ys[1] - self.ys[0])

    def at(self, points):
        return [(self.x(a), self.y(b)) for a, b in points]

    def frame(self, yticks=(), xticks=(), grid=True, low=0.33):
        """The two axes. A tick is a number, or a pair of the number and its word."""
        c, (x0, y0, x1, y1) = self.c, self.r
        for t in yticks:
            v, w = t if isinstance(t, tuple) else (t, f"{t:,}")
            if grid:
                c.segment((x0, self.y(v)), (x1, self.y(v)), color=GRID, width=0.6)
            c.segment((x0 - 0.08, self.y(v)), (x0, self.y(v)), color=GREY, width=1.0)
            say(c, x0 - 0.15, self.y(v), w, pos="left", color=GREY)
        for t in xticks:
            v, w = t if isinstance(t, tuple) else (t, f"{t:,}")
            c.segment((self.x(v), y0 - 0.08), (self.x(v), y0), color=GREY, width=1.0)
            say(c, self.x(v), y0 - low, w, color=GREY)
        c.segment((x0, y0), (x1, y0), color=GREY, width=1.1)
        c.segment((x0, y0), (x0, y1), color=GREY, width=1.1)

    def names(self, x="", y="", low=0.78):
        """The names of the axes: x under the axis at its right end, y over the axis at its left end."""
        if x:
            say(self.c, self.r[2], self.r[1] - low, x, pos="left", color=GREY)
        if y:
            say(self.c, self.r[0] - 0.1, self.r[3] + 0.3, y, pos="right", color=GREY)

    def area(self, points, color, light=0.75, width=0.0):
        """The area between a line and the lower axis."""
        a, b = self.x(points[0][0]), self.x(points[-1][0])
        self.c.polygon([(a, self.r[1]), *self.at(points), (b, self.r[1])], fill=tint(color, light), color=color, width=width)

    def line(self, points, color=INK, width=1.5, dash="solid"):
        self.c.path(self.at(points), color=color, width=width, dash=dash)

    def rule(self, v, color, y=None, dash="solid", width=1.3):
        """An upright line at the value v, up to the value y of the other axis."""
        self.c.segment((self.x(v), self.r[1]), (self.x(v), self.r[3] if y is None else self.y(y)), color=color, width=width, dash=dash)


def log_axis(g, yticks=(), name="molar mass in g/mol, logarithmic", grid=True):
    """Ticks at the powers of ten under a graph whose lower axis is log M, with small ticks at 2 to 9."""
    a, b = g.xs
    words = {2: "100", 3: "1000", 4: "10,000", 5: "100,000", 6: "1,000,000", 7: "10,000,000"}
    for n in range(math.floor(a), math.ceil(b)):
        for k in range(2, 10):
            v = n + math.log10(k)
            if a <= v <= b:
                g.c.segment((g.x(v), g.r[1] - 0.05), (g.x(v), g.r[1]), color=GREY, width=0.6)
    g.frame(yticks, [(n, words[n]) for n in words if a <= n <= b], grid=grid)
    g.names(x=name)


# ---------------------------------------------------------------------------------------------- marks and chains
def mark(c, x, y, kind="n", r=0.1, line=1.1):
    """The mark of an average: "n" is a blue disc and "w" an orange diamond."""
    if kind == "n":
        c.circle((x, y), r, n=24, color=NUM, fill=NUM, width=line)
    else:
        r *= 1.35
        c.polygon([(x - r, y), (x, y - r), (x + r, y), (x, y + r)], color=MASS, fill="white", width=1.4 * line)


def straight(c, x, y, n, step=0.25, r=0.1, colour=NUM, light=0.55, num=False):
    """A chain of n beads in a row, with the first bead at (x, y)."""
    c.segment((x, y), (x + (n - 1) * step, y), color=colour, width=1.2)
    for k in range(n):
        c.circle((x + k * step, y), r, n=18, color=colour, fill=tint(colour, light), width=0.8)


def thread(c, x, y, long, colour=NUM, width=1.3, wave=0.03, pitch=0.3):
    """A thin chain without beads from (x, y) to the right, `long` centimetres, with a small wave."""
    n = max(2, round(long / 0.05))
    c.path([(x + long * k / n, y + wave * math.sin(2 * math.pi * long * k / n / pitch)) for k in range(n + 1)], color=colour, width=width)


def _way(seed, n, turns):
    rng = random.Random(seed)
    f = [turns * rng.uniform(a, b) for a, b in ((0.5, 0.75), (1.5, 2.0), (0.62, 0.9), (1.6, 2.2))]
    q = [rng.uniform(0, 2 * math.pi) for _ in range(4)]
    return [(0.62 * math.sin(f[0] * t + q[0]) + 0.38 * math.sin(f[1] * t + q[1]), 0.6 * math.sin(f[2] * t + q[2]) + 0.4 * math.sin(f[3] * t + q[3]))
            for t in (k * 0.12 for k in range(n))]


def coil(c, x, y, r=0.5, seed=1, colour=MASS, width=1.2, n=None, dash="solid"):
    """A loose coil round (x, y), as a thread that somebody dropped. Its way fills a circle of the radius r, and a larger coil is a longer thread."""
    way = _way(seed, n or max(60, round(230 * r)), 1.0)
    cx, cy = (sum(p[k] for p in way) / len(way) for k in (0, 1))
    far = max(math.dist(p, (cx, cy)) for p in way)
    c.path([(x + (a - cx) * r / far, y + (b - cy) * r / far) for a, b in way], color=colour, width=width, dash=dash)


def places(seed, box, n, apart, away=()):
    """n places inside a box (x0, y0, x1, y1), no two of them nearer than `apart`, and none nearer than d to a point of away = [(x, y, d)]."""
    rng, out = random.Random(seed), []
    x0, y0, x1, y1 = box
    for _ in range(90000):
        p = rng.uniform(x0, x1), rng.uniform(y0, y1)
        if all(math.dist(p, q) >= apart for q in out) and all(math.dist(p, q[:2]) >= q[2] for q in away):
            out.append(p)
            if len(out) == n:
                return out
    raise ValueError("no room for so many")


__all__ = ["EIGHT", "FRACTIONS", "FULL", "GEL", "GREY", "GRID", "Graph", "INK", "LABEL", "LIQUID", "MASS", "NUM", "RIGHT", "ROWS", "SOFT", "STRIPS", "STRUT", "THREE",
           "W", "WRONG", "averages", "bead", "below", "bold", "both", "coil", "count", "cross", "figure", "forty", "frame", "hill", "hook", "lines", "log_axis", "mark",
           "mass_at", "math", "page", "places", "random", "rect", "say", "says", "soft_hill", "straight", "strips", "table", "thread", "tint"]
