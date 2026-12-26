"""Shared by the figures of M1, Chapter 14: crowds of chains after cuts at random places, the ten chains of the moving figure, the simulated
peg, the PET of the data set after each round in the extruder, the books of the world, and chains as wavy lines.

    after(1.0, 2.0)                    # number average, mass average and Đ after one cut for each chain, if Đ was 2 at the start
    worm(c, 1.0, 5.0, 2.0, seed=3)     # a chain as a wavy line from x = 1 to x = 5 near the height 2
"""

import csv
import functools
import math
import random

import numpy as np
from _m1 import CAP, CRYSTAL, GREY, LOOSE, ONE, RADICAL, RIGHT, STRUT, THREE, TWO, WRONG, bead, box, cross, hook, link, page, says, tint, walk
from _m1_04 import dots, piece
from _m1_07 import arrow, dot, graph, lines, panel, scheme, sheet, wave, way, words
from _m1_numbers import CEILING

from chb.figlib import BACK, MARK
from chb.figlib.tikz import FILL


# ------------------------------------------------------------------------------------------ crowds after cuts
def after(q, d):
    """Both averages, as shares of the first number average, and Đ after q random cuts for each chain. d is Đ at the start; the crowd is one of
    equal chains for d = 1, that of Flory for d = 2, and one of the family of Schulz between and beyond."""
    if q == 0:
        return 1.0, d, d
    k = 1 / (d - 1) if d > 1 else 0
    whole = (1 + q / k) ** (-k) if k else math.exp(-q)
    mn, mw = 1 / (1 + q), 2 * (whole - 1 + q) / q ** 2
    return mn, mw, mw / mn


assert [round(after(1, d)[2], 2) for d in (1, 1.5, 2, 3)] == [1.47, 1.78, 2.0, 2.31]


def hill(y, b=1.0):
    """The mass curve of a Flory crowd on the scale of the logarithm: y is the molar mass over the first number average, b = 1 + q."""
    return (b * y) ** 2 * math.exp(-b * y)


# ------------------------------------------------------------------------------------------ ten chains of 40 beads
CHAINS, BEADS = 10, 40


def lots(seed=23):
    """The places of the cuts in the order in which chance gives them: (chain, number of beads before the cut)."""
    places = [(i, k) for i in range(CHAINS) for k in range(1, BEADS)]
    random.Random(seed).shuffle(places)
    return places[:40]


def pieces(cuts):
    """The lengths of the pieces, one list for each chain."""
    out = []
    for i in range(CHAINS):
        at = [0, *sorted(k for j, k in cuts if j == i), BEADS]
        out.append([b - a for a, b in zip(at, at[1:], strict=False)])
    return out


# ------------------------------------------------------------------------------------------ the peg, simulated
@functools.cache
def peg(q, seed=14, many=40000, units=1426):
    """The averages in g/mol of 40,000 chains of polypropylene whose lengths follow the curve of Flory, with 1426 units in the mean, after q cuts for
    each chain at random bonds of the backbone. The summers of the problem are q = 0, 0.13 and 2.09: this is our choice and no measurement."""
    dice = random.Random(seed)
    chains = [max(1, int(dice.expovariate(1 / units)) + 1) for _ in range(many)]
    out, rate = [], q / (2 * units)
    for u in chains:
        left = 2 * u
        while True:
            cut = int(dice.expovariate(rate)) + 1 if rate else 10 ** 12
            if cut >= left:
                out.append(left)
                break
            out.append(cut)
            left -= cut
    m = [v * 21.04 for v in out]
    return sum(m) / len(m), sum(v * v for v in m) / sum(m)


SUMMERS = ((0, "new"), (0.13, "one summer"), (2.09, "two summers"))


# ------------------------------------------------------------------------------------------ the data
def rounds():
    """The PET after 0 to 4 rounds: (round, number average, mass average, limiting viscosity number, crystalline share in percent)."""
    with open("data/M1/pet-four-rounds/extract/rounds.csv", newline="", encoding="utf-8") as f:
        return [tuple(float(r[k]) for k in ("rounds", "Mn", "Mw", "viscosity", "crystals")) for r in csv.DictReader(f)]


# Million tonnes: the plastic from 1950 to 2015 (Geyer 2017), its uses in 2015, and the year 2019 (Our World in Data).
WORLD = {"made": 8300, "in use": 2500, "waste": 6300, "burnt": 800, "recycled": 600, "thrown away": 4900}
USES = (("packaging", 146, 141), ("buildings", 65, 12), ("all the rest", 196, 149))
YEARS = {1950: 2, 1955: 4, 1960: 8, 1965: 17, 1970: 35, 1976: 54, 1981: 72, 1986: 96, 1991: 124, 1996: 168, 2001: 218, 2006: 280, 2011: 325, 2015: 381}
LIVES = (("packaging", 0.5), ("other things", 5), ("goods of the home", 3), ("clothes, threads", 5), ("electrical things", 8), ("cars, trains", 13), ("machines", 20), ("buildings", 35))


# ------------------------------------------------------------------------------------------ chains as lines
def worm(c, x0, x1, y, seed=1, rise=0.16, colour=ONE, width=1.3, slope=0.0, **kw):
    """A chain as a wavy line from x0 to x1 near the height y. Gives its points."""
    dice = random.Random(seed)
    a, b, p, q = dice.uniform(0.7, 1.1), dice.uniform(1.7, 2.6), dice.uniform(0, 6), dice.uniform(0, 6)
    t = np.linspace(x0, x1, max(12, int((x1 - x0) * 16)))
    pts = [(float(x), float(y + slope * (x - x0) + rise * (0.65 * math.sin(2 * math.pi * x / (1.9 * a) + p) + 0.35 * math.sin(2 * math.pi * x / b * 2.1 + q)))) for x in t]
    c.path(pts, color=colour, width=width, **kw)
    return pts


def tangle(c, box, n, units, seed, colour=ONE, width=1.0, step=0.11, turn=48):
    """n chains as lines that bend by chance and stay in the box."""
    dice = random.Random(seed)
    x0, y0, x1, y1 = box
    for _ in range(n):
        x, y, a = dice.uniform(x0, x1), dice.uniform(y0, y1), dice.uniform(0, 360)
        pts = [(x, y)]
        for _ in range(units):
            for _ in range(80):
                b = a + dice.uniform(-turn, turn)
                p, q = x + step * math.cos(math.radians(b)), y + step * math.sin(math.radians(b))
                if x0 <= p <= x1 and y0 <= q <= y1:
                    break
                a += 25
            else:
                break
            x, y, a = p, q, b
            pts.append((x, y))
        c.path(pts, color=colour, width=width)


def bar(c, x0, y0, x1, y1, colour=ONE, k=0.45, width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(colour, k), color=colour, width=width)


def stream(c, x0, x1, low0, low1, high, colour, k=0.6):
    """A band of the height `high` that goes from the lower edge low0 at x0 to low1 at x1."""
    t = np.linspace(0, 1, 40)
    s = 3 * t ** 2 - 2 * t ** 3
    down = [(float(x0 + (x1 - x0) * a), float(low0 + (low1 - low0) * b)) for a, b in zip(t, s, strict=True)]
    c.polygon([*down, *[(x, y + high) for x, y in reversed(down)]], fill=tint(colour, k), color=colour, width=0.7)


def ring(c, x, y, r=0.34, n=7, colour=ONE, bead_r=0.085):
    """A small ring of n beads: a monomer of a chain that grew from rings."""
    pts = [(x + r * math.cos(2 * math.pi * k / n + 1.57), y + r * math.sin(2 * math.pi * k / n + 1.57)) for k in range(n)]
    c.path([*pts, pts[0]], color="ink", width=1.0)
    for p in pts:
        c.circle(p, bead_r, fill=colour, color=colour, width=0.5)


def beads(c, x, y, n, step=0.24, r=0.085, colour=ONE):
    """A row of n beads with the first one at x. Gives the x of the last one."""
    pts = [(x + step * k, y) for k in range(n)]
    if n > 1:
        c.path(pts, color="ink", width=0.9)
    for p in pts:
        c.circle(p, r, fill=colour, color=colour, width=0.5)
    return pts[-1][0]


def scissors(c, x, y, size=0.3, colour=WRONG):
    """A cut: two short strokes across a chain."""
    for s in (-0.06, 0.06):
        c.segment((x + s - 0.18 * size, y - size), (x + s + 0.18 * size, y + size), color=colour, width=1.3, layer=MARK)


__all__ = ["BACK", "BEADS", "CAP", "CEILING", "CHAINS", "CRYSTAL", "FILL", "GREY", "LIVES", "LOOSE", "MARK", "ONE", "RADICAL", "RIGHT", "STRUT", "SUMMERS", "THREE", "TWO", "USES",
           "WORLD", "WRONG", "YEARS", "after", "arrow", "bar", "bead", "beads", "box", "cross", "dot", "dots", "graph", "hill", "hook", "lines", "link", "lots", "page", "panel",
           "peg", "piece", "pieces", "ring", "rounds", "says", "scheme", "scissors", "sheet", "stream", "tangle", "tint", "walk", "wave", "way", "words", "worm"]
