"""Shared by the figures of Q1, Chapter 7: guesses in a box, sums of bells for hydrogen, and the box with a step in its floor.

A positive part of a function is blue with a full line, a negative part is orange with a dashed line, and the square of a function is purple.
The right function is grey and dashed where a guess stands beside it. Energies of a box are in units of the lowest level of the flat box,
energies of hydrogen in hartree. The numbers of the text are checked here and in the programs with an `assert`.
"""

import csv
import math
import os

import numpy as np
from _q1 import GREY, KINETIC, MINUS, PLUS, POTENTIAL, SQUARE, TOTAL, page, tint

from chb.figlib import BACK, FILL, FULL
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SMALL, INK, WALL, GAIN = "footnotesize", "#1F2328", "#64748B", "#15803D"
MOST, NEAR = 4.8, 5.0                                             # inches, for blocks of 0.9 and 0.95 of the text
W = 2.54 * FULL
BELLS = ("#94A3B8", "#0D9488", "#B45309", "#1D4ED8")              # one, two, three and four bells


# ------------------------------------------------------------------------------------------------ words and lines
def text(c, x, y, words, color=INK, pos="center", **kw):
    """Words at a point; "$...$" inside them is math."""
    kw.setdefault("size", SMALL)
    c.text((x, y), words, pos=pos, color=color, **kw)


def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def area(c, f, pts, color, k=0.85):
    """A filled piece of a graph, without an edge."""
    c.path([f(*p) for p in pts], closed=True, color=None, fill=tint(color, k), layer=FILL)


def under(c, f, g, a, b, color=SQUARE, k=0.8, n=160, base=0.0):
    """The area between the curve g and the height `base`, from a to b."""
    xs = np.linspace(a, b, n)
    area(c, f, [(a, base)] + [(x, g(x)) for x in xs] + [(b, base)], color, k)


def signs(c, f, g, a, b, n=241, width=1.6, fill=True, k=0.82):
    """The graph of g in the frame f: blue and full where it is positive, orange and dashed where it is negative."""
    xs = np.linspace(a, b, n)
    ys = [float(g(x)) for x in xs]
    runs, now = [], [(xs[0], ys[0])]
    for i in range(1, n):
        p, q = (xs[i - 1], ys[i - 1]), (xs[i], ys[i])
        if p[1] * q[1] < 0 and min(abs(p[1]), abs(q[1])) > 1e-9:
            m = (p[0] + p[1] / (p[1] - q[1]) * (q[0] - p[0]), 0.0)
            runs.append([*now, m])
            now = [m]
        elif abs(p[1]) <= 1e-9 and len(now) > 1:
            runs.append(now)
            now = [p]
        now.append(q)
    runs.append(now)
    for r in runs:
        far = max(r, key=lambda p: abs(p[1]))[1]
        if len(r) < 2 or abs(far) < 1e-6:
            continue
        col = PLUS if far > 0 else MINUS
        if fill:
            area(c, f, [(r[0][0], 0), *r, (r[-1][0], 0)], col, k)
        c.path([f(*p) for p in r], color=col, width=width, dash="solid" if far > 0 else "dashed")


def block(c, x0, y0, x1, y1, step=0.24, k=0.82):
    """A wall: a grey piece with hatching."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(WALL, k), layer=BACK)
    n = int((x1 - x0 + y1 - y0) / step) + 1
    for i in range(1, n):
        s = i * step
        a = (x0 + s, y0) if s <= x1 - x0 else (x1, y0 + s - (x1 - x0))
        b = (x0, y0 + s) if s <= y1 - y0 else (x0 + s - (y1 - y0), y1)
        c.path([a, b], color=tint(WALL, 0.45), width=0.4, layer=BACK)


def walls(c, x0, x1, y0, y1, w=0.16, floor=True):
    """The two hard walls of a box between x0 and x1, in centimetres."""
    block(c, x0 - w, y0, x0, y1)
    block(c, x1, y0, x1 + w, y1)
    if floor:
        c.segment((x0, y0), (x1, y0), color=WALL, width=0.9)


def bar(c, x, y0, y1, w=0.5, color=TOTAL, k=0.35):
    """A bar from the height y0 to y1 with its middle at x."""
    c.path([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y1), (x - w / 2, y1)], closed=True, color=color, width=0.7, fill=tint(color, k), layer=FILL)


# ------------------------------------------------------------------------------------------------ guesses in a flat box
def psi(j, x):
    return math.sqrt(2) * math.sin(j * math.pi * x)


tent = lambda x: 1 - abs(1 - 2 * x)
parabola = lambda x: 4 * x * (1 - x)
fin = lambda x: 6.75 * x * x * (1 - x)
feet = lambda x: math.sin(math.pi * x) ** 2


def table(a):
    """The curve with two straight ramps of the width a and a flat top."""
    return lambda x: min(1.0, x / a, (1 - x) / a)


def energy(g, n=6000):
    """The energy of any curve in the flat box, eq:gue-steepness, from n straight pieces."""
    y = np.array([g(x) for x in np.linspace(0, 1, n + 1)])
    return pieces(y)


def pieces(y):
    """The same for a curve of straight pieces with the heights y at equal distances: exact."""
    y = np.asarray(y, float)
    d, h = np.diff(y), 1 / (len(y) - 1)
    return float((d @ d) / h / (h * np.sum(y[:-1] ** 2 + y[:-1] * y[1:] + y[1:] ** 2) / 3) / math.pi ** 2)


assert [round(energy(g), 3) for g in (tent, parabola, fin, feet, table(3 / 8))] == [1.216, 1.013, 1.418, 1.333, 1.081]


# ------------------------------------------------------------------------------------------------ the box with a step
def step_matrix(n, high=2.0, a=0.5, b=1.0):
    """The energy matrix of the states 1 to n when the floor lies higher by `high` between a and b."""
    part = lambda m: (b - a) if m == 0 else (math.sin(m * math.pi * b) - math.sin(m * math.pi * a)) / (m * math.pi)
    return np.array([[(i * i if i == j else 0) + high * (part(i - j) - part(i + j)) for j in range(1, n + 1)] for i in range(1, n + 1)], float)


def solve(m):
    """The energies and the best mixtures (as columns), with a positive first share of the lowest one."""
    e, v = np.linalg.eigh(m)
    return e, v * np.where(v[0] < 0, -1, 1)


def mixture(c):
    return lambda x: sum(a * psi(j + 1, x) for j, a in enumerate(c))


STEP = step_matrix(4)
assert np.allclose(STEP[0], [2, -0.8488, 0, 0.3395], atol=1e-4) and abs(STEP[1, 2] + 0.5093) < 1e-4
TRUE, _SHAPES = solve(step_matrix(80))
assert round(TRUE[0], 4) == 1.7658 and round(TRUE[1], 4) == 5.1701


# ------------------------------------------------------------------------------------------------ hydrogen from bells
def read(name):
    with open(os.path.join(ROOT, "data", "Q1", "trial-energies", "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


SUMS = {int(r["bells"]): r for r in read("bells")}


def bells(n):
    """The best sum of n bells for hydrogen, normalized, as a function of the distance in bohr."""
    g = [float(v) for v in SUMS[n]["exponents"].split()]
    k = [float(v) for v in SUMS[n]["coefficients"].split()]
    return lambda r: sum(a * (2 * b / math.pi) ** 0.75 * math.exp(-b * r * r) for a, b in zip(k, g))


right = lambda r: math.exp(-abs(r)) / math.sqrt(math.pi)
bell = lambda g: (lambda r: (2 * g / math.pi) ** 0.75 * math.exp(-g * r * r))
motion = lambda g: 1.5 * g
pull = lambda g: -2 * math.sqrt(2 * g / math.pi)
BEST = 8 / (9 * math.pi)
assert round(motion(BEST) + pull(BEST), 4) == -0.4244 and abs(bells(1)(0) / bell(BEST)(0) - 1) < 1e-4

__all__ = ["BACK", "BELLS", "BEST", "FILL", "FULL", "GAIN", "GREY", "INK", "KINETIC", "MINUS", "MOST", "NEAR", "PLUS", "POTENTIAL", "ROOT", "SMALL", "SQUARE", "STEP", "SUMS",
           "TOTAL", "TRUE", "W", "WALL", "area", "bar", "bell", "bells", "block", "energy", "feet", "fin", "frame", "math", "mixture", "motion", "np", "page", "parabola",
           "pieces", "pl", "psi", "pull", "read", "right", "signs", "solve", "step_matrix", "table", "tent", "text", "tint", "under", "walls"]
