"""Shared by the figures of P6, Chapter 8: the heat of a crystal from one step and from all tones, the measured heats of solids, the
twelve points of diamond, the tones of a row of balls, and the things that come back on the pages.

All numbers are computed here from the data folders `diamond-weber-1907` and `heats-of-solids`, and an `assert` compares them
with the text. A measured number is a filled dot, a computed one is a line, and an invented one is an open ring.
"""

import csv
from functools import lru_cache
from math import cos, exp, expm1, log, log10, pi, radians, sin, sqrt

from _p6 import invented
from _p6_05 import part, shaking
from _p6_07 import (BACK, DATA, ENERGY, FACTOR, FILL, FULL, GREY, KELVIN_CM, MANY, MARK, MASS, MEASURED, R, SMALL, STORE, WAY, arrow, card, curve,
                    dots, elements, equal_steps, graph, hatch, many_bar, named, page, places, power, rect, rungs, scale, spring, tint, words)

ROOM = 298.15
THREE_R = 3 * R
CAL = 4.184                                       # J, for the units of 1907
C2 = 0.01 * KELVIN_CM                             # hc/k in m K


# ---------------------------------------------------------------------------------------------- the two models, in parts of 3R
def one_step(t):
    """One step for all atoms. t is the temperature divided by the step."""
    return shaking(1.0, t)


@lru_cache(maxsize=None)
def all_tones(t, n=400):
    """All tones up to an edge, by the rule of Simpson. t is the temperature divided by that of the edge."""
    top = min(1 / t, 60.0)

    def f(x):
        return x**4 * exp(-x) / (1 - exp(-x)) ** 2 if x > 1e-4 else x * x
    d = top / n
    return 3 * t**3 * d / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(i * d) for i in range(n + 1))


def einstein(theta, t):
    """J/(K mol) for one mole of atoms."""
    return THREE_R * one_step(t / theta)


def debye(theta, t):
    return THREE_R * all_tones(t / theta)


CUBE = 12 * pi**4 / 5 * R                         # the factor of the third power
assert f"{CUBE:.0f}" == "1944"
TABLE = {0.05: (0.000, 0.010), 0.1: (0.005, 0.076), 0.2: (0.171, 0.369), 0.25: (0.304, 0.503), 0.3: (0.426, 0.608), 0.4: (0.609, 0.746),
         0.5: (0.724, 0.825), 0.7: (0.846, 0.905), 1: (0.921, 0.952), 2: (0.979, 0.988)}
assert all((f"{one_step(t):.3f}", f"{all_tones(t):.3f}") == (f"{a:.3f}", f"{b:.3f}") for t, (a, b) in TABLE.items())


def solve(f, low, high):
    """The place where the rising function f is zero."""
    for _ in range(60):
        m = (low + high) / 2
        low, high = (m, high) if f(m) < 0 else (low, m)
    return low


def theta_from(model, t, heat):
    """The number of a model that gives this heat at this temperature."""
    return t / solve(lambda u: model(u) - heat / THREE_R, 0.01, 50)


# ---------------------------------------------------------------------------------------------- the measured heats
def read(path):
    with open(DATA / path, encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


WEBER = [(float(r["T_K"]), float(r["c_cal_per_mol_K"]), r["x_printed"]) for r in read("P6/diamond-weber-1907/extract/table-page-190.csv")]
STONE = [(t, CAL * c) for t, c, _ in WEBER]


def miss(theta, model=one_step):
    """How far a curve misses the twelve points in the mean, in J/(K mol)."""
    return sqrt(sum((THREE_R * model(t / theta) - c) ** 2 for t, c in STONE) / len(STONE))


BEST = min(range(1200, 1400), key=miss)
assert len(STONE) == 12 and BEST == 1296 and f"{miss(BEST):.1f}" == "0.5" and f"{einstein(1300, 306.4):.2f}" == "6.64"

HEAT = {}                                         # solid -> temperature -> J/(K mol), for one mole of atoms
for _r in read("P6/heats-of-solids/extract/solids.csv"):
    HEAT.setdefault(_r["solid"], {})[float(_r["T_K"])] = float(_r["Cp_J_per_K_mol"]) / int(_r["atoms_in_formula"])
STEP_OF = {s: theta_from(one_step, 100, h[100]) for s, h in HEAT.items()}
EDGE_OF = {s: theta_from(all_tones, 100, h[100]) for s, h in HEAT.items()}
DIAMOND = 6.115                                   # J/(K mol) at 298.15 K, wagman1968: 1.4615 cal, page 106
TEN = ("Pb", "KCl", "NaCl", "W", "Cu", "Mg", "Al", "Fe", "Si", "Be")
assert [round(EDGE_OF[s]) for s in TEN] == [65, 225, 278, 312, 313, 319, 388, 412, 572, 1014], [EDGE_OF[s] for s in TEN]
assert round(EDGE_OF["B"]) == 1215 and round(STEP_OF["B"]) == 705
assert [round(STEP_OF[s]) for s in ("Pb", "Cu", "Al", "Si")] == [50, 236, 289, 408]

COPPER = [(float(r["T_K"]), float(r["Cp_J_per_K_mol"])) for r in read("P6/heats-of-solids/extract/cold-metals.csv") if r["metal"] == "Cu"]
GAMMA = 6.94722e-4                                # J/(K2 mol), the electrons of copper
COPPER_EDGE = 344.33                              # K, from the heat below 5 K


def atoms_of_copper(t):
    """The measured heat without the part of the electrons."""
    return dict(COPPER)[t] - GAMMA * t


assert f"{atoms_of_copper(10):.4f} {atoms_of_copper(20):.3f} {atoms_of_copper(50):.2f}" == "0.0486 0.448 6.12"


# ---------------------------------------------------------------------------------------------- a row of balls
BALLS = 10


def tone(n, size=BALLS):
    """The frequency of a tone of a row, in units of the slowest one."""
    return sin(n * pi / (2 * size + 2)) / sin(pi / (2 * size + 2))


def way_of(n, j, size=BALLS):
    """How far the ball j = 1, 2 ... is from its place, with the largest way about 1."""
    return sin(j * n * pi / (size + 1))


assert [f"{tone(n):.1f}" for n in (1, 2, 3, 6, 10)] == ["1.0", "2.0", "2.9", "5.3", "7.0"]


# ---------------------------------------------------------------------------------------------- drawing
def ball(c, x, y, r=0.16, color=WAY, light=False):
    """An atom without a letter."""
    c.circle((x, y), r, color=color, width=0.8, fill=tint(color, 0.80 if light else 0.35), layer=MARK)


def row(c, x0, x1, y, n, high, r=0.12, color=WAY, wave=True):
    """The tone n of a row, with the ways of the balls drawn upwards and downwards. The walls are at x0 and x1."""
    d = (x1 - x0) / (BALLS + 1)
    c.segment((x0, y), (x1, y), color=GREY, width=0.5, dash="dashed", layer=BACK)
    for x in (x0, x1):
        c.segment((x, y - 0.3), (x, y + 0.3), width=1.6)
    pts = [(x0 + d * j, y + high * way_of(n, j)) for j in range(BALLS + 2)]
    if wave:
        m = 200
        c.path([(x0 + (x1 - x0) * i / m, y + high * sin(pi * n * i / m)) for i in range(m + 1)], color=tint(color, 0.55), width=0.7, layer=BACK)
    c.path(pts, color=GREY, width=0.8)
    for p in pts[1:-1]:
        ball(c, *p, r=r, color=color)


def place3(p, turn, tilt):
    """A point of space on the paper, and its depth. Turn is about the upright axis, tilt towards the reader; as in interactive/space."""
    x, y, z = p
    a, b = radians(turn), radians(tilt)
    u, w = x * cos(a) + z * sin(a), -x * sin(a) + z * cos(a)
    return u, y * cos(b) - w * sin(b), y * sin(b) + w * cos(b)


def valley(c, x, y, wide, deep, color="ink", width=1.6, left=0.62, right=1.6):
    """The energy of a pair that is steep towards the neighbour: a Morse curve with its bottom at (x, y). wide is the length 1/a."""
    pts, n = [], 160
    for i in range(n + 1):
        u = -left + (left + right) * i / n
        pts.append((x + wide * u, y + deep * (1 - exp(-u)) ** 2))
    c.path(pts, color=color, width=width)


def cross(c, x0, y0, x1, y1):
    """The sign of a wrong picture."""
    c.segment((x0, y0), (x1, y1), color=ENERGY, width=2.0, layer=MARK)
    c.segment((x0, y1), (x1, y0), color=ENERGY, width=2.0, layer=MARK)


def logs(c, where, low, high, down, up, xticks, xname, yname, xnames=None):
    """A graph on which both axes go by powers of ten. low, high, down and up are the powers. xticks are numbers."""
    g = graph(c, where, (low, high), (down, up), [log10(v) for v in xticks], list(range(down, up + 1)), xname, yname,
              xticklabels=xnames or [f"{v:g}" for v in xticks], yticklabels=[ten(p) for p in range(down, up + 1)])
    return lambda x, y: g(log10(x), log10(y)), g


def ten(p):
    return {0: "1", 1: "10", 2: "100", -1: "0.1", -2: "0.01"}.get(p, f"$10^{{{p}}}$")


def line_of(c, at, f, a, b, color, width=1.8, dash=None, n=160):
    """A computed line on a graph of powers of ten, from a to b."""
    pts = [at(x, f(x)) for x in (a * (b / a) ** (i / n) for i in range(n + 1))]
    c.path(pts, color=color, width=width, **({"dash": dash} if dash else {}))


__all__ = ["BACK", "BALLS", "BEST", "C2", "CAL", "COPPER", "COPPER_EDGE", "CUBE", "DIAMOND", "EDGE_OF", "ENERGY", "FACTOR", "FILL", "FULL",
           "GAMMA", "GREY", "HEAT", "MANY", "MARK", "MASS", "MEASURED", "R", "ROOM", "SMALL", "STEP_OF", "STONE", "STORE", "TEN", "THREE_R",
           "WAY", "WEBER", "all_tones", "arrow", "atoms_of_copper", "ball", "card", "cos", "cross", "curve", "debye", "dots", "einstein",
           "elements", "equal_steps", "exp", "expm1", "graph", "hatch", "invented", "line_of", "log", "log10", "logs", "many_bar", "miss",
           "named", "one_step", "page", "part", "pi", "place3", "places", "power", "radians", "rect", "row", "rungs", "scale", "shaking", "sin",
           "solve", "spring", "sqrt", "ten", "theta_from", "tint", "tone", "valley", "way_of", "words"]
