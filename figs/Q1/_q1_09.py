"""Shared by the figures of Q1, Chapter 9: a box with a disturbed floor, two levels with a coupling, and atoms in a field.

A positive part of a function is blue with a full line, a negative part is orange with a dashed line, and the square of a function is purple.
What was there before the disturbance is grey. The box is 1 nm long, its energies are in eV, and those of hydrogen are in hartree with the
field F in units of 5.142e11 V/m. The numbers of the text are checked here and in the programs with an `assert`.
"""

import csv
import math
import os
import random

import numpy as np
from _q1 import GREY, KINETIC, MINUS, PLUS, POTENTIAL, SQUARE, TOTAL, page, tint

from chb.figlib import BACK, FILL, FULL, WIDE
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SMALL, INK, WALL, GAIN, FIELD = "footnotesize", "#1F2328", "#64748B", "#15803D", "#0F6868"
MOST, NEAR = 4.8, 5.0                                             # inches, for blocks of 0.9 and 0.95 of the text
W = 2.54 * FULL
EH, BOHR = 27.2114, 0.0529177                                     # eV and nm
E1 = 0.376030                                                     # eV, the lowest level of an electron in a box of 1 nm


# ------------------------------------------------------------------------------------------------ words, lines, areas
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
    area(c, f, [(a, base)] + [(x, g(x)) for x in np.linspace(a, b, n)] + [(b, base)], color, k)


def line(c, f, g, a, b, color=TOTAL, width=1.6, dash="solid", n=200):
    """The graph of g from a to b."""
    c.path([f(x, g(x)) for x in np.linspace(a, b, n + 1)], color=color, width=width, dash=dash)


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


def block(c, x0, y0, x1, y1, step=0.24, k=0.82, color=WALL):
    """A wall: a piece with hatching."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(color, k), layer=BACK)
    for i in range(1, int((x1 - x0 + y1 - y0) / step) + 1):
        s = i * step
        a = (x0 + s, y0) if s <= x1 - x0 else (x1, y0 + s - (x1 - x0))
        b = (x0, y0 + s) if s <= y1 - y0 else (x0 + s - (y1 - y0), y1)
        c.path([a, b], color=tint(color, 0.45), width=0.4, layer=BACK)


def walls(c, x0, x1, y0, y1, w=0.16, floor=True):
    """The two hard walls of a box between x0 and x1, in centimetres."""
    block(c, x0 - w, y0, x0, y1)
    block(c, x1, y0, x1 + w, y1)
    if floor:
        c.segment((x0, y0), (x1, y0), color=WALL, width=0.9)


def bar(c, x, y0, y1, w=0.5, color=TOTAL, k=0.35):
    """A bar from the height y0 to y1 with its middle at x."""
    c.path([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y1), (x - w / 2, y1)], closed=True, color=color, width=0.7, fill=tint(color, k), layer=FILL)


def level(c, x0, x1, y, color=TOTAL, width=2.0, dash="solid"):
    c.segment((x0, y), (x1, y), color=color, width=width, dash=dash)


def cards(c, height, y0=0.85, top=0.55):
    """The two frames of a wrong idea and the right one; gives the left edges and the inner width."""
    out = []
    for x0, col, words in ((0.3, KINETIC, "not this"), (6.98, GAIN, "but this")):
        c.rounded_rect(x0, y0, x0 + 6.18, 2.54 * height - top - 0.2, 0.2, color=col, width=1.3)
        text(c, x0 + 3.09, 2.54 * height - top / 2 - 0.05, words, col)
        out.append(x0)
    return out


# ------------------------------------------------------------------------------------------------ the box of 1 nm
def psi(j, x):
    return math.sqrt(2) * math.sin(j * math.pi * x)


def share(i, j, a, b):
    """The area of psi_i psi_j from a to b."""
    part = lambda m: (b - a) if m == 0 else (math.sin(m * math.pi * b) - math.sin(m * math.pi * a)) / (m * math.pi)
    return part(i - j) - part(i + j)


def tilted(i, j):
    """The area of psi_i x psi_j over the box."""
    return 0.5 if i == j else 0.0 if (i - j) % 2 == 0 else -8 * i * j / (math.pi * (i * i - j * j)) ** 2


def solve(part, n=60):
    """Levels and mixtures (as columns) of the flat box with the disturbance part(i, j) in eV."""
    m = np.array([[(E1 * i * i if i == j else 0) + part(i, j) for j in range(1, n + 1)] for i in range(1, n + 1)])
    e, v = np.linalg.eigh(m)
    return e, v * np.where(v[0] < 0, -1, 1)


def mixture(c):
    return lambda x: sum(a * psi(j + 1, x) for j, a in enumerate(c))


TILT = 0.2                                                        # eV from wall to wall
COUPLING, GAP = TILT * tilted(1, 2), 3 * E1
assert round(tilted(1, 2), 4) == -0.1801 and round(1000 * COUPLING ** 2 / GAP, 2) == 1.15
TE, TV = solve(lambda i, j: TILT * tilted(i, j))
assert round(TE[0], 5) == 0.47488 and round(E1 + 0.1 - COUPLING ** 2 / GAP, 5) == 0.47488


def three(c, a, b, shares=None):
    """The clouds of the states 1, 2 and 3 with a bump from a to b, and under each the share of the cloud on it."""
    for i, n in enumerate((1, 2, 3)):
        x0 = 0.5 + 4.45 * i
        f = frame(c, (0, 1), (0, 2.5), (x0, 1.65, x0 + 3.55, 5.6))
        cloud = lambda x, n=n: psi(n, x) ** 2
        area(c, f, [(a, 0), (b, 0), (b, 2.4), (a, 2.4)], KINETIC, 0.82)
        under(c, f, cloud, 0, 1, SQUARE, 0.9)
        under(c, f, cloud, a, b, SQUARE, 0.35, 40)
        line(c, f, cloud, 0, 1, SQUARE)
        for x in (a, b):
            c.segment(f(x, 0), f(x, 2.4), color=KINETIC, width=1.0)
        walls(c, x0, x0 + 3.55, 1.65, 5.8)
        text(c, x0 + 1.78, 1.2, f"state {n}")
        if shares:
            text(c, x0 + 1.78, 0.6, rf"{shares[i]:.1f}\,\% on the bump", KINETIC)


# ------------------------------------------------------------------------------------------------ atoms
def lean(c, x, y, r, move=0.0, angle=0.0, charge=True, rings=7, color=SQUARE, dot=0.075):
    """An atom from outside: a cloud whose middle has moved by `move` (cm) in the direction `angle`, and the nucleus at (x, y)."""
    d = (math.cos(math.radians(angle)), math.sin(math.radians(angle)))
    for k in range(rings):
        s = 1 - k / rings
        c.circle((x + move * d[0] * (0.35 + 0.65 * s), y + move * d[1] * (0.35 + 0.65 * s)), r * s, n=72, color=tint(color, 0.45) if k == 0 else None, width=0.6, fill=tint(color, 0.9 - 0.62 * k / rings), layer=FILL)
    c.circle((x, y), dot, n=24, color=None, fill=INK)
    if charge:
        text(c, x + move * d[0] + (r - 0.17) * d[0], y + move * d[1] + (r - 0.17) * d[1], "$-$", INK)
        text(c, x + move * d[0] - (r - 0.17) * d[0], y + move * d[1] - (r - 0.17) * d[1], "$+$", INK)


def second(n):
    """The coefficients of F^2, F^4 and so on in the lowest level of hydrogen; the first three are fractions (eq:nud-long-series)."""
    return (9 / 4, 3555 / 64, 2512779 / 512)[n]


def read(name):
    with open(os.path.join(ROOT, "data", "Q1", "soft-atoms", "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


__all__ = ["BACK", "BOHR", "COUPLING", "E1", "EH", "FIELD", "FILL", "FULL", "GAIN", "GAP", "GREY", "INK", "KINETIC", "MINUS", "MOST", "NEAR", "PLUS", "POTENTIAL", "ROOT", "SMALL", "SQUARE",
           "TE", "TILT", "TOTAL", "TV", "W", "WALL", "WIDE", "area", "bar", "block", "cards", "frame", "lean", "level", "line", "math", "mixture", "np", "page", "pl", "psi", "random",
           "read", "second", "share", "signs", "solve", "text", "three", "tilted", "tint", "under", "walls"]
