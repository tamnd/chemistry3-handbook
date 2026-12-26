"""Shared by the figures of P6, Chapter 10: the measured second virial coefficients, the valley with straight walls, the smooth
pair curve with its hole and its hill, a gas of hard balls that a program moves about, and the things that come back on its
pages: the two areas, a bottle with its gauge, a ball with a light spot.

All numbers of the chapter are computed here or in the figure, and an `assert` compares them with the text.
"""

import csv
from math import atan2, cos, exp, hypot, log, pi, sin, sqrt

from _p6_04 import (BACK, ENERGY, FACTOR, FILL, FULL, GREY, MANY, MARK, MEASURED, R, SMALL, STORE, WAY, arrow, card, disc, graph,
                    hatch, measured, named, page, places, random, rect, tint, words)
from _p6_numbers import N_A, ROOT

NARROW = 4.77                                              # inches, for a picture with 0.9 of the width
FOLDER = ROOT / "data/P6/argon-second-virial/extract"
WELL = (0.307, 1.70, 93.0)                                 # nm, no unit, K
SMOOTH = (0.3486, 118.0)                                   # nm, K
PER_NM3 = 2 * pi * N_A * 1e-21                             # cm3/mol for each nm3 of an area


# ---------------------------------------------------------------------------------------------- the measured numbers
def rows(name):
    with open(FOLDER / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


ARGON = [(float(r["T_K"]), float(r["B_cm3_mol"])) for r in rows("argon.csv")]
NINE = [(float(r["T_K"]), float(r["B_cm3_mol"])) for r in rows("argon.csv") if r["in_the_table_of_nine"] == "yes"]
PRESSED = [(float(r["p_bar"]), float(r["V_cm3_mol"])) for r in rows("argon-300K.csv")]
GASES = {}
for _r in rows("gases.csv"):
    GASES.setdefault(_r["gas"], []).append((float(_r["T_K"]), float(_r["B_cm3_mol"])))
CRITICAL = {r["gas"]: (float(r["critical_T_K"]), float(r["critical_p_bar"])) for r in rows("gases.csv")}
CRITICAL["Ar"] = (150.687, 48.63)
assert all(abs(b - v) < 0.0501 for (_, b), v in zip(NINE, (-182.7, -86.3, -48.0, -21.2, -15.2, -0.8, 7.0, 11.9, 15.1)))


def zero(row):
    """The temperature at which a row of B changes its sign, by a straight line in 1/T."""
    for (t0, b0), (t1, b1) in zip(row, row[1:]):
        if b0 < 0 <= b1:
            return 1 / (1 / t0 + (1 / t1 - 1 / t0) * b0 / (b0 - b1))
    raise AssertionError("no change of the sign")


# ---------------------------------------------------------------------------------------------- the two valleys
def closed(d):
    """b in cm3/mol for hard balls with the diameter d in nm."""
    return 2 / 3 * pi * N_A * 1e-21 * d**3


def well(t, valley=WELL):
    """B of the valley with straight walls in cm3/mol."""
    d, lam, e = valley
    return closed(d) * (1 - (lam**3 - 1) * (exp(e / t) - 1))


def smooth_energy(r, curve=SMOOTH):
    """The energy of the smooth curve over k, in K. r is in nm."""
    s = (curve[0] / r) ** 6
    return 4 * curve[1] * (s * s - s)


def f_smooth(r, t):
    """The factor less one."""
    return -1.0 if r < 0.2 else exp(-smooth_energy(r) / t) - 1


def f_well(r, t, valley=WELL):
    d, lam, e = valley
    return -1.0 if r < d else exp(e / t) - 1 if r < lam * d else 0.0


def areas(t, end=2.5, n=2500):
    """The hole and the hill of the smooth curve in cm3/mol, by the rule of the middle, with the tail beyond `end`."""
    hole, hill, h = 0.0, 4 * SMOOTH[1] * SMOOTH[0] ** 6 / (3 * end**3 * t), end / n
    for i in range(n):
        r = (i + 0.5) * h
        y = f_smooth(r, t) * r * r * h
        hole, hill = (hole - y, hill) if y < 0 else (hole, hill + y)
    return PER_NM3 * hole, PER_NM3 * hill


def smooth(t):
    hole, hill = areas(t)
    return hole - hill


assert [round(well(t), 1) for t, _ in NINE] == [-182.6, -86.2, -48.0, -21.4, -15.4, -0.9, 7.3, 12.6, 16.2]
assert [round(v, 1) for v in areas(300)] == [46.0, 61.6] and abs(smooth(403.3)) < 0.05


# ---------------------------------------------------------------------------------------------- a gas of hard balls
def hard(phi, n=64, sweeps=400, seed=10, start=60):
    """p V/(N k T) of n hard balls with the diameter 1 that fill the share phi of a box. The box goes on at its walls. A
    program moves one ball at a time and undoes the move if two overlap. The number of near pairs gives the pressure."""
    rho, rnd = 6 * phi / pi, random.Random(seed)
    side, m = (n / rho) ** (1 / 3), round(n ** (1 / 3))
    a = side / m
    balls = [[a * i, a * j, a * k] for i in range(m) for j in range(m) for k in range(m)]
    step, near, looks, widths = min(0.5, 0.35 * (a - 1) + 0.12), [0, 0], 0, (0.04, 0.08)

    def apart(p, q):
        return sum(min(abs(u - v), side - abs(u - v)) ** 2 for u, v in zip(p, q))

    for s in range(sweeps):
        for i in range(n):
            new = [(u + rnd.uniform(-step, step)) % side for u in balls[i]]
            if all(j == i or apart(new, q) >= 1 for j, q in enumerate(balls)):
                balls[i] = new
        if s >= start and s % 2 == 0:
            looks += 1
            for i in range(n):
                for j in range(i):
                    x = apart(balls[i], balls[j])
                    for u, w in enumerate(widths):
                        near[u] += x < (1 + w) ** 2
    g = [near[u] / looks / ((n - 1) / 2 * rho * 4 * pi / 3 * ((1 + w) ** 3 - 1)) for u, w in enumerate(widths)]
    return 1 + 2 / 3 * pi * rho * (2 * g[0] - g[1])


# ---------------------------------------------------------------------------------------------- drawing
def curve_of(fn, a, b, n=400):
    """The points of a curve."""
    return [(a + (b - a) * i / n, fn(a + (b - a) * i / n)) for i in range(n + 1)]


def area(c, f, fn, a, b, plus, step=0.16, n=200):
    """The area between a curve and zero, from a to b. The hill is coloured, and the hole is grey with upright lines."""
    pts = [f(x, y) for x, y in curve_of(fn, a, b, n)]
    c.path([f(a, 0), *pts, f(b, 0)], closed=True, color=None, fill=tint(FACTOR, 0.72) if plus else tint(GREY, 0.78), layer=BACK)
    if not plus:
        x, end = f(a, 0)[0] + step / 2, f(b, 0)[0]
        while x < end:
            v = f.xr[0] + (x - f.box[0]) / f.kx
            if abs(f(v, fn(v))[1] - f(v, 0)[1]) > 0.04:
                c.segment(f(v, 0), f(v, fn(v)), color=GREY, width=0.5, layer=BACK)
            x += step


def hole_and_hill(c, f, t, end, width=1.8, step=0.16, line=True):
    """f(r) r r of the smooth curve at the temperature t with its two areas."""
    def fn(r):
        return f_smooth(r, t) * r * r

    area(c, f, fn, 0, SMOOTH[0], False, step)
    area(c, f, fn, SMOOTH[0], end, True)
    if line:
        c.segment(f(f.xr[0], 0), f(f.xr[1], 0), width=0.9)
    f.curve(fn, 0, end, color=FACTOR, width=width, n=500)


def ball(c, x, y, r, color=WAY, light=0.55):
    """A ball with a light spot."""
    c.circle((x, y), r, color=color, width=0.9, fill=tint(color, light), layer=MARK)
    c.circle((x - 0.32 * r, y + 0.34 * r), 0.24 * r, color=None, fill="white", layer=MARK)


def gauge(c, x, y, r, share, name):
    """A round gauge on a short pipe, with its needle at a share of the way round."""
    c.circle((x, y), r, width=1.1, fill="white", layer=MARK)
    for k in range(9):
        a = pi * (1.25 - 1.5 * k / 8)
        c.segment((x + 0.78 * r * cos(a), y + 0.78 * r * sin(a)), (x + 0.93 * r * cos(a), y + 0.93 * r * sin(a)), width=0.7, layer=MARK)
    a = pi * (1.25 - 1.5 * share)
    c.segment((x, y), (x + 0.7 * r * cos(a), y + 0.7 * r * sin(a)), color=ENERGY, width=1.5, layer=MARK)
    c.circle((x, y), 0.07 * r + 0.02, fill="ink", layer=MARK)
    if name:
        words(c, x + r + 0.12, y, name, pos="right", size=SMALL)


def bottle(c, x0, y0, w, h, fill=None):
    """A steel bottle with round shoulders and a neck. Gives back the top of the neck."""
    m, n, s = x0 + w / 2, 0.16 * w, 0.28 * w
    left = [(x0 + s * (1 - cos(pi * i / 24)), y0 + h - s + s * sin(pi * i / 24)) for i in range(13)]
    left = [(min(x, m - n), y) for x, y in left] + [(m - n, y0 + h), (m - n, y0 + h + 0.35)]
    right = [(2 * m - x, y) for x, y in reversed(left)]
    c.path([(x0, y0), *left, *right, (x0 + w, y0)], closed=True, width=1.4, fill=tint(fill, 0.92) if fill else None)
    return m, y0 + h + 0.35


__all__ = ["ARGON", "BACK", "CRITICAL", "ENERGY", "FACTOR", "FILL", "FULL", "GASES", "GREY", "MANY", "MARK", "MEASURED", "NARROW",
           "NINE", "PRESSED", "R", "SMALL", "SMOOTH", "STORE", "WAY", "WELL", "area", "areas", "arrow", "atan2", "ball", "bottle", "card",
           "closed", "cos", "curve_of", "disc", "exp", "f_smooth", "f_well", "gauge", "graph", "hard", "hatch", "hole_and_hill",
           "hypot", "log", "measured", "named", "page", "pi", "places", "random", "rect", "rows", "sin", "smooth", "smooth_energy",
           "sqrt", "tint", "well", "words", "zero"]
