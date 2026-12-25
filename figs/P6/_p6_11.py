"""Shared by the figures of P6, Chapter 11: the measured curves of argon and water, the counted models of argon and of beads in a
tray, the rods on a line, and the things that come back on its pages: a tray with its beads, rings, a line with rods, soft rings
on a screen.

All numbers of the chapter are computed here or in the figure, and an `assert` compares them with the text.
"""

import csv
from itertools import combinations
from math import atan2, cos, dist, exp, hypot, log, pi, sin, sqrt

from _p6_04 import (BACK, ENERGY, FACTOR, FILL, FULL, GREY, MANY, MARK, MEASURED, SMALL, STORE, WAY, arrow, card, disc, graph, hatch,
                    measured, named, page, places, random, rect, tint, words)
from _p6_numbers import ROOT
from _p6_10 import NARROW, SMOOTH, WELL, ball, curve_of, smooth_energy

DATA = ROOT / "data/P6"


def rows(name):
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def columns(name, x):
    """Each column of a table as a list of points."""
    out = {}
    for r in rows(name):
        for k, v in r.items():
            if k != x:
                out.setdefault(k, []).append((float(r[x]), float(v)))
    return out


# ---------------------------------------------------------------------------------------------- the measured curves
_a = columns("liquid-argon-85k/extract/g.csv", "r_nm")
ARGON, ARGON_ERROR = _a["g"], _a["two_standard_deviations"]
WATER = columns("water-oo-2019/extract/g-oo.csv", "r_nm")
WATER_S = columns("water-oo-2019/extract/s-oo.csv", "Q_per_nm")
RHO, WARM, COLD = 21.25, "292.8K", "244.2K"
RHO_WATER = {r["T_K"] + "K": float(r["molecules_per_nm3"]) for r in rows("water-oo-2019/extract/density.csv")}


def neighbours(g, rho, a, b):
    """The number of molecules between two distances: the sum over thin shells."""
    d = g[1][0] - g[0][0]
    return sum(4 * pi * rho * x * x * v * d for x, v in g if a < x <= b)


def top(g, a, b, low=False):
    """The highest point of a curve between a and b, or the lowest."""
    return (min if low else max)(((x, v) for x, v in g if a <= x <= b), key=lambda p: p[1])


assert (round(top(ARGON, 0.3, 0.5)[0], 3), round(top(ARGON, 0.3, 0.5)[1], 2)) == (0.364, 3.13)
assert (round(top(ARGON, 0.4, 0.6, True)[0], 3), round(neighbours(ARGON, RHO, 0, 0.519), 1)) == (0.519, 12.1)

# ---------------------------------------------------------------------------------------------- the counted models
MODEL = columns("counted-liquids/extract/argon-g.csv", "r_nm")
STATE = {r["state"]: {k: float(r[k]) for k in ("T_K", "atoms_per_nm3", "energy_of_the_pairs_K")}
         for r in rows("counted-liquids/extract/argon.csv")}
ATOMS, TRAYS = {}, {}
for _r in rows("counted-liquids/extract/argon-places.csv"):
    ATOMS.setdefault(_r["state"], []).append(tuple(float(_r[k]) for k in ("x_nm", "y_nm", "z_nm")))
for _r in rows("counted-liquids/extract/beads-places.csv"):
    TRAYS.setdefault(_r["tray"], []).append((float(_r["x_mm"]), float(_r["y_mm"])))
BEADS = columns("counted-liquids/extract/beads-g.csv", "r_mm")
SIDE = {s: (500 / STATE[s]["atoms_per_nm3"]) ** (1 / 3) for s in ATOMS}
PER_MM2 = 200 / 14400


def rings(p, i, low=6, width=2, n=6):
    """The beads around bead number i in n rings."""
    out = [0] * n
    for j, q in enumerate(p):
        k = int((dist(p[i], q) - low) // width)
        if j != i and 0 <= k < n:
            out[k] += 1
    return out


def by_chance(low=6, width=2, n=6, rho=PER_MM2):
    return [rho * pi * ((low + width * (k + 1)) ** 2 - (low + width * k) ** 2) for k in range(n)]


def inner(p, edge=20, side=120):
    """The beads that are at least `edge` away from the walls."""
    return [i for i, q in enumerate(p) if all(edge <= v <= side - edge for v in q)]


def ratios(p, some, **kw):
    """The mean count around some beads, over the one of chance."""
    total = [sum(v) for v in zip(*(rings(p, i, **kw) for i in some))]
    return [t / len(some) / e for t, e in zip(total, by_chance(**kw))]


TRAY = TRAYS["walls-1"]
RED = min(range(200), key=lambda i: dist(TRAY[i], (60, 60)))
assert rings(TRAY, RED, 0, n=8) == [0, 0, 0, 1, 0, 4, 2, 3] and len(inner(TRAY)) == 88
assert [round(v, 2) for v in by_chance(0, n=8)] == [0.17, 0.52, 0.87, 1.22, 1.57, 1.92, 2.27, 2.62]
PAPER = TRAYS["walls-5"]
TEN = [46, 51, 159, 37, 8, 25, 108, 14, 21, 191]                                  # the marked beads of the paper form
assert [sum(v) for v in zip(*(rings(PAPER, i, n=5) for i in TEN))] == [21, 18, 14, 27, 30]


# ---------------------------------------------------------------------------------------------- the rods
def ways(rods, places_, length=2):
    """All ways of rods on a line, as the left ends from 1 on."""
    ends = range(1, places_ - length + 2)
    return [w for w in combinations(ends, rods) if all(b - a >= length for a, b in zip(w, w[1:]))]


THREE = ways(3, 10)
assert len(THREE) == 35 and [sum(w[1] - w[0] == s for w in THREE) for s in range(2, 7)] == [15, 10, 6, 3, 1]


def rod_g(share, end, length=5):
    """g for rods on a long line that cover a share of it, at the steps 1 to end: the exact count."""
    q = (1 - share) / (1 - share + share / length)
    first = [0.0] * length + [q ** (s - length) * (1 - q) for s in range(length, end + 1)]
    total, more = [0.0] * (end + 1), first[:]
    while any(more):
        total = [a + b for a, b in zip(total, more)]
        more = [sum(first[a] * more[s - a] for a in range(s + 1)) for s in range(end + 1)]
        more = [v if v > 1e-15 else 0 for v in more]
    return [v / (share / length) for v in total]


assert [round(rod_g(s, 10)[5], 2) for s in (0.1, 0.2, 0.5, 0.8)] == [1.09, 1.19, 1.67, 2.78]
assert [round(rod_g(0.8, 10)[s], 2) for s in (9, 10)] == [0.26, 1.38]


def crowd(seed=1, n=150, w=10, h=7.5, apart=0.5):
    """People at random places on a square of w by h metres, none nearer than `apart` to another."""
    rnd, p = random.Random(seed), []
    while len(p) < n:
        q = (rnd.uniform(0, w), rnd.uniform(0, h))
        if all(dist(q, o) >= apart for o in p):
            p.append(q)
    return p


def scatter(seed, box, apart, tries=6000):
    """Points at random in a box (x0, y0, x1, y1), as many as chance finds room for."""
    rnd, p = random.Random(seed), []
    for _ in range(tries):
        q = (rnd.uniform(box[0], box[2]), rnd.uniform(box[1], box[3]))
        if all(dist(q, o) >= apart for o in p):
            p.append(q)
    return p


# ---------------------------------------------------------------------------------------------- drawing
def through(c, f, points, color=WAY, width=1.6, dash="solid", least=None, most=None):
    """A line through the points of a table, inside the frame."""
    lo, hi = f.xr
    c.path([f(x, v if most is None else min(v, most)) for x, v in points if lo <= x <= hi and (least is None or x >= least)],
           color=color, width=width, dash=dash)


def under(c, f, points, a, b, color=FACTOR, k=0.72):
    """The coloured area between a line and zero."""
    pts = [f(x, v) for x, v in points if a <= x <= b]
    c.path([(pts[0][0], f(a, 0)[1]), *pts, (pts[-1][0], f(b, 0)[1])], closed=True, color=None, fill=tint(color, k), layer=BACK)


def steps(c, f, values, low, width, color=WAY, k=0.6, line=1.0):
    """The mean of each ring as a column."""
    for i, v in enumerate(values):
        if v > 0:
            (x0, y0), (x1, y1) = f(low + width * i, 0), f(low + width * (i + 1), v)
            rect(c, x0, y0, x1, y1, color=color, fill=color, k=k, width=line, layer=FILL)


def one(c, f, name="chance", x=None):
    """The line for one: as by chance."""
    c.segment(f(f.xr[0], 1), f(f.xr[1], 1), color=GREY, width=0.9, dash="dashed")
    if name:
        words(c, f(f.xr[1], 1)[0] + 0.12 if x is None else x, f(0, 1)[1], name, pos="right", color=GREY)


def tray(c, x0, y0, k, p, window, red=(), dots=False, color=WAY, d=6, light=0.72, edge=True):
    """A part of a tray: the beads whose middle is in the window (x0, y0, x1, y1) in mm. k is centimetres for each mm."""
    a, b, a1, b1 = window
    if edge:
        rect(c, x0, y0, x0 + k * (a1 - a), y0 + k * (b1 - b), color=GREY, width=1.2)
    r = k * d / 2
    for i, (x, y) in enumerate(p):
        if a <= x - d / 2 + 1e-6 and x + d / 2 <= a1 + 1e-6 and b <= y - d / 2 + 1e-6 and y + d / 2 <= b1 + 1e-6:
            q, hot = (x0 + k * (x - a), y0 + k * (y - b)), i in red
            c.circle(q, r, color=ENERGY if hot else color, width=0.7, fill=tint(ENERGY if hot else color, 0.35 if hot else light), layer=FILL)
            if dots:
                c.circle(q, 0.035, color=None, fill="ink", layer=MARK)


def slice_of(state, axis, low, high):
    """The atoms of a model in a slice, as points of the plane."""
    a, b = [i for i in range(3) if i != axis]
    return [(p[a], p[b]) for p in ATOMS[state] if low <= p[axis] < high]


def line_with_rods(c, x0, y0, a, n, rods, length=2, h=None, colors=(WAY, ENERGY, MANY), thin=False):
    """A line of n places with rods on it. rods are the left ends, from 1 on."""
    h = h or a
    for i in range(n):
        rect(c, x0 + a * i, y0, x0 + a * (i + 1), y0 + h, color=GREY, width=0.35 if thin else 0.6)
    g = 0.06 * a
    for r, color in zip(rods, colors):
        rect(c, x0 + a * (r - 1) + g, y0 + 0.16 * h, x0 + a * (r + length - 1) - g, y0 + 0.84 * h, color=color, fill=color,
             k=0.45 if thin else 0.55, width=0.6 if thin else 1.0, layer=FILL)


def screen(c, x, y, r, s, end, strength=0.62, n=46):
    """What arrives behind a liquid: circles that are the darker the higher S(Q) is. The beam is in the middle."""
    c.circle((x, y), r, color=None, fill="white", layer=BACK)
    at = dict((round(q, 2), v) for q, v in s)
    keys = sorted(at)
    for i in range(n, 0, -1):
        q = end * (i - 0.5) / n
        near = min(keys, key=lambda v: abs(v - q))
        dark = 0.0 if q < keys[0] else max(0.0, min(1.0, strength * at[near] ** 1.6 / (1 + (q / 60) ** 2)))
        c.circle((x, y), r * i / n, color=None, fill=tint("#111827", 1 - 0.75 * dark), layer=BACK)
    c.circle((x, y), r, color=GREY, width=1.0)
    c.circle((x, y), 0.09 * r, color=GREY, width=0.8, fill="white", layer=MARK)


__all__ = ["ARGON", "ARGON_ERROR", "ATOMS", "BACK", "BEADS", "COLD", "ENERGY", "FACTOR", "FILL", "FULL", "GREY", "MANY", "MARK",
           "MEASURED", "MODEL", "NARROW", "PAPER", "PER_MM2", "RED", "RHO", "RHO_WATER", "SIDE", "SMALL", "SMOOTH", "STATE", "STORE",
           "TEN", "THREE", "TRAY", "TRAYS", "WARM", "WATER", "WATER_S", "WAY", "WELL", "arrow", "atan2", "ball", "by_chance", "card",
           "combinations", "cos", "crowd", "curve_of", "disc", "dist", "exp", "graph", "hatch", "hypot", "inner", "line_with_rods", "log", "measured",
           "named", "neighbours", "one", "page", "pi", "places", "random", "ratios", "rect", "rings", "rod_g", "rows", "scatter", "screen", "sin",
           "slice_of", "smooth_energy", "sqrt", "steps", "through", "tint", "top", "tray", "under", "ways", "words"]
