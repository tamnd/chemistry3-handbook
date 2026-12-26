"""Shared by the figures of M1, Chapter 10: chains with a living end, a cap or a dead end, the two graphs of a living growth, the crowds of
Poisson and of chance, the chains of the two moving figures, and the six samples of the data set.

    strand(c, 1.0, 2.0, 8, "pair")                  # eight beads in a row that end in a pair of electrons
    tests(c, (1.0, 1.2, 5.8, 4.6), (8.0, 1.2, 12.8, 4.6))      # the axes of the two graphs
"""

import csv
import math
import random

import numpy as np
from _m1 import CAP, GREY, ONE, RADICAL, RIGHT, STRUT, THREE, TWO, WRONG, bead, chain, cross, hook, link, page, says, tint, walk
from _m1_07 import arrow, bow, dot, graph, line_fit, lines, panel, sheet, wave, way, words

from chb import mechanism as mech
from chb.figlib import BACK, MARK, molecules
from chb.figlib.tikz import FILL


# ------------------------------------------------------------------------------------------ chains with an end
def tip(c, p, end, r=0.09, a=0.0):
    """The end of a chain at p: pair (two electrons and a minus charge), one (one electron), cap (asleep) or dead. a is the direction of the chain."""
    x, y = p
    if end == "pair":
        c.circle(p, 1.55 * r, fill=RADICAL, color=RADICAL, width=0.5)
        for s in (-1, 1):
            c.circle((x - 0.55 * s * r * math.sin(a), y + 0.55 * s * r * math.cos(a)), 0.3 * r, fill="white", color=None)
    elif end == "one":
        c.circle(p, 1.7 * r, fill=tint(RADICAL, 0.75), color=RADICAL, width=1.0)
        c.circle(p, 0.65 * r, fill=RADICAL, color=RADICAL, width=0.4)
    elif end == "cap":
        u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
        q = [(-0.9, -2.0), (0.9, -2.0), (0.9, 2.0), (-0.9, 2.0)]
        c.polygon([(x + r * (s * u[0] + t * v[0]), y + r * (s * u[1] + t * v[1])) for s, t in q], fill=tint(CAP, 0.35), color="ink", width=0.8)
    elif end == "dead":
        c.circle(p, 1.35 * r, fill="ink", color="ink", width=0.5)
    elif end:
        raise ValueError(end)


def strand(c, x, y, kinds, end="", step=0.24, r=0.09, start=True, back=False):
    """A row of beads from x on, or towards the left for back. kinds is a number of beads of the first kind or a letter for each. Gives the place
    of the end."""
    kinds = "a" * kinds if isinstance(kinds, int) else kinds
    s = -step if back else step
    places = [(x + (k + 1) * s, y) for k in range(len(kinds))]
    stop = (x + (len(kinds) + 1) * s, y)
    c.path([(x, y) if start or not places else places[0], *places, *([stop] if end else [])], color="ink", width=1.0)
    if start:
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=GREY, color=GREY, width=0.6)
    for p, k in zip(places, kinds, strict=True):
        bead(c, p, k, r)
    tip(c, stop, end, r, math.pi if back else 0.0)
    return stop


def coil(c, places, end="", kinds="a", r=0.08):
    """A chain at these places, the last of which is its end."""
    n = len(places) - (1 if end else 0)
    kinds = kinds * n if len(kinds) == 1 else kinds
    c.path(places, color="ink", width=0.9)
    for p, k in zip(places[:n], kinds, strict=True):
        bead(c, p, k, r)
    if end:
        (a, b), (x, y) = places[-2:]
        tip(c, (x, y), end, r, math.atan2(y - b, x - a))


# ------------------------------------------------------------------------------------------ the two graphs
def tests(c, left, right, time=(0, 1, 2, 3), most=3, x="time", length=100, names=True, up=0.3):
    """The axes for the logarithm against the time and for the length against the conversion."""
    f = graph(c, (0, time[-1]), (0, most), left, time, tuple(range(math.floor(most) + 1)), x if names else "", r"$\ln([\mathrm{M}]_0/[\mathrm{M}])$" if names else "", up=up)
    g = graph(c, (0, 1), (0, 1.2 * length), right, (0, 0.5, 1), (0, length // 2, length), "conversion" if names else "", "mean length" if names else "", up=up)
    return f, g


# ------------------------------------------------------------------------------------------ crowds
def poisson(k, m):
    return math.exp(-m + k * math.log(m) - math.lgamma(k + 1))


def chance(k, m):
    """The share of the chains with k units when each one ends by chance and the mean is m."""
    return (1 - 1 / m) ** (k - 1) / m


def pairs(k, m):
    """The same for chains that are two such pieces, each with the mean m/2."""
    q = 2 / m
    return (k - 1) * q * q * (1 - q) ** (k - 2) if k > 1 else 0.0


def width(share, m, most):
    """Mean and dispersity of a crowd."""
    s = [(k, share(k, m)) for k in range(1, most)]
    n, a, b = (sum(p * k ** j for k, p in s) for j in range(3))
    return a / n, b * n / a ** 2


assert [round(width(f, 100, 4000)[1], 2) for f in (poisson, pairs, chance)] == [1.01, 1.49, 1.99]


def spread(lengths):
    m = sum(lengths) / len(lengths)
    return m, sum(x * x for x in lengths) / len(lengths) / m ** 2


def two_flasks(seed=2041):
    """The chains of the moving figure living-or-dying: after each of ten steps the lengths of forty chains that began together, and the forty
    chains of the other flask, four for each step, which end by chance and hold 400 units in all."""
    dice, left, rows = random.Random(seed), [0] * 40, []
    for _ in range(10):
        for _ in range(40):
            left[dice.randrange(40)] += 1
        rows.append(list(left))
    cuts = sorted(dice.sample(range(1, 400), 39))
    return rows, [b - a for a, b in zip([0, *cuts], [*cuts, 400], strict=True)]


# The turns of the moving figure sleep-and-grow: which chain wakes in each step, and how many units it takes up.
TURNS = ((2, 3), (5, 1), (0, 2), (3, 2), (1, 1), (4, 3), (5, 2), (1, 3), (3, 1), (0, 2), (4, 1), (2, 1))


def after(step, first=2):
    out = [first] * 6
    for k, n in TURNS[:step]:
        out[k] += n
    return out


# ------------------------------------------------------------------------------------------ the data set
UNIT, AGENT = 200.35, 221.34
COLUMNS = ("monomers_per_agent", "starter_per_agent", "conversion_percent", "mn_measured_g_per_mol")


def samples():
    """The six samples: monomer and starter for each agent, conversion, measured mass and expected mass."""
    with open("data/M1/controlled-set/extract/runs.csv", newline="", encoding="utf-8") as f:
        rows = [tuple(float(r[k]) for k in COLUMNS) for r in csv.DictReader(f)]
    return [(m, s, x / 100, mass, m * x / 100 * UNIT + AGENT) for m, s, x, mass in rows]


# ------------------------------------------------------------------------------------------ curves of a gel column
def peak(x, mass, area, s=0.055):
    """A peak on the scale of the logarithm of the mass. All peaks have the same width, so the height goes with the area."""
    return area * math.exp(-((x - math.log10(mass)) ** 2) / (2 * s * s))


# ------------------------------------------------------------------------------------------ the ends of polystyrene
def _ring(p):
    """The numbers 4 to 9 for a benzene ring below the point p, and their places."""
    q = (p[0], p[1] - 1.79)
    xy = {4 + k: (q[0] + 0.84 * math.sin(math.radians(-60 * k)), q[1] + 0.84 * math.cos(math.radians(60 * k))) for k in range(6)}
    return "[C:4]1=[CH:5][CH:6]=[CH:7][CH:8]=[CH:9]1", xy


def end_of_chain(rest="", places=None, charge="", electron=False):
    """A drawing of the last unit of polystyrene. Atom 1 stands for the rest of the chain, and `rest` is what atom 3
    holds, with its places. charge="-" is an end with a pair of
    electrons, and electron=True one with a single electron."""
    ring, xy = _ring((2.1, 0))
    xy = {1: (0, 0), 2: (1.05, 0.36), 3: (2.1, 0), **xy, **(places or {})}
    smiles = f"[CH3:1][CH2:2][CH{charge}:3]{ring}" if charge or electron else f"[CH3:1][CH2:2][CH:3]({ring}){rest}"
    return mech.mechanism({"id": "end", "name": "end", "states": [{"smiles": smiles, "xy": {k: list(v) for k, v in xy.items()}}]})


def scheme(c, name, k, x, y, bond=0.8, rest=(), letters=(), arrows=True, glow=(), pairs=()):
    """The state k of a mechanism with its left side at x and its middle at y, as in _m1_07, but the atoms in pairs show their lone pair."""
    m = molecules.mechanism(f"mechanisms/{name}.yaml") if isinstance(name, str) else name
    s = m.states[k - 1]
    d = molecules._place(c, x, y, lambda cc, p: molecules.state(cc, m, k, p, bond=bond, letters=letters, arrows=arrows, pairs=pairs))

    def at(n):
        return d.at[s.index[n]]

    for n in rest:
        wave(c, at(n), d.at[s.mol._near(s.index[n])[0]])
    for n in glow:
        c.circle(at(n), 0.34, fill=tint(RADICAL, 0.82), color=None, layer=FILL)
    return d, at


def letter(c, at, k, near, what):
    """A letter in the place of the atom k, whose neighbour is the atom `near`."""
    u = at(k) - at(near)
    words(c, *(at(k) + 0.2 * u / np.linalg.norm(u)), what)


__all__ = ["AGENT", "BACK", "CAP", "FILL", "GREY", "MARK", "ONE", "RADICAL", "RIGHT", "STRUT", "THREE", "TURNS", "TWO", "UNIT", "WRONG", "after", "arrow", "bead",
           "bow", "chain", "chance", "coil", "cross", "dot", "end_of_chain", "graph", "hook", "letter", "line_fit", "lines", "link", "page", "pairs", "panel", "peak",
           "poisson", "samples", "says", "scheme", "sheet", "spread", "strand", "tests", "tint", "tip", "two_flasks", "walk", "wave", "way", "width", "words"]
