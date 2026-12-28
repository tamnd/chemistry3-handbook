"""Shared by the figures of T6, Chapter 2: the invented readings of the opening table, the fits of the two laws, and the open data of the labs.

Everything is computed here, and `same` compares each number with the one that the chapter prints. The table is a second-order law with
k c0 = 0.020 per minute and a random error of 0.01 in each reading (random.Random(1), the first table that the program made).
"""

import csv
import math
import os

from _t6 import BACK, GREY, MAIN, ring, tint, words

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ONE, TWO = "#0F6868", "#9D174D"                                               # the first-order law is dashed, the second-order law is plain
GAS = 8.314462618e-3                                                          # kJ/(mol K)

EARLY = [(0, 1.00), (3, 0.96), (6, 0.91), (9, 0.85), (12, 0.80), (15, 0.76), (18, 0.74), (21, 0.69), (24, 0.66)]
LATE = [(50, 0.50), (75, 0.40), (100, 0.34), (150, 0.24), (200, 0.20)]


def same(a, b, digits):
    assert round(a, digits) == b, (a, b)


def law(n, k):
    """c/c0 against the time for the order n, with k as the first rate over c0."""
    if abs(n - 1) < 1e-9:
        return lambda t: math.exp(-k * t)
    return lambda t: max(1 + (n - 1) * k * t, 1e-12) ** (-1 / (n - 1))


def miss(n, k, rows):
    return math.sqrt(sum((c - law(n, k)(t)) ** 2 for t, c in rows if t) / (len(rows) - 2))


def fit(n, rows):
    """The best constant for the order n, and the mean miss of a reading. The first reading is the known start."""
    a, b = 0.002, 0.06
    for _ in range(90):
        p, q = a + 0.382 * (b - a), a + 0.618 * (b - a)
        a, b = (a, q) if miss(n, p, rows) < miss(n, q, rows) else (p, b)
    return (a + b) / 2, miss(n, (a + b) / 2, rows)


def tank90(n, k):
    """The space time of a stirred tank for 90 percent, in minutes."""
    return 0.9 / (k * 0.1 ** n)


K1, S1 = fit(1, EARLY)
K2, S2 = fit(2, EARLY)
ALL = EARLY + LATE
same(K1, 0.0175, 4)
same(K2, 0.0205, 4)
same(S1, 0.009, 3)
same(S2, 0.012, 3)
same(fit(1, ALL)[1], 0.066, 3)
same(fit(2, ALL)[1], 0.010, 3)
same(tank90(1, K1) / 100, 5.14, 2)
same(tank90(2, K2) / 1000, 4.39, 2)


def readings(c, at, rows, f=lambda v: v, colour="ink", r=0.09):
    """Invented readings: open rings."""
    for t, v in rows:
        ring(c, *at(t, f(v)), colour=colour, r=r)


def line(rows):
    """Slope, foot and error of the slope of the least squares line through (x, y)."""
    n = len(rows)
    mx, my = sum(x for x, _ in rows) / n, sum(y for _, y in rows) / n
    sxx = sum((x - mx) ** 2 for x, _ in rows)
    s = sum((x - mx) * (y - my) for x, y in rows) / sxx
    return s, my - s * mx, sxx


# ------------------------------------------------------------------------------------------ the short step
def bend(x, n):
    """How far the chord of a step x is from the rate at the mean concentration, as a share."""
    t = -math.log(1 - x) if n == 1 else x / (1 - x)
    return x / t / (1 - x / 2) ** n - 1


def noise(x, a=0.01):
    return math.sqrt(2) * a / x


# ------------------------------------------------------------------------------------------ the open data
def dye():
    """(temperature in degrees C, hydroxide in mol/L, constant per minute)"""
    with open(os.path.join(ROOT, "data", "P4", "crystal-violet-2020", "extract", "rate-constants.csv"), encoding="utf-8") as f:
        return [(int(r["temperature_C"]), float(r["hydroxide_mol_per_L"]), float(r["k_per_min"])) for r in csv.DictReader(f)]


def enzyme():
    """run -> list of (time in s, dye left in micromol/L), from the absorbance and its end."""
    here = os.path.join(ROOT, "data", "P4", "frere-enzyme", "extract")
    with open(os.path.join(here, "runs.csv"), encoding="utf-8") as f:
        end = {r["run"]: float(r["absorbance_end"]) for r in csv.DictReader(f)}
    out = {}
    with open(os.path.join(here, "readings.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out.setdefault(r["run"], []).append((float(r["time_s"]), (end[r["run"]] - float(r["absorbance"])) / 0.015))
    return out


def eats(s):
    """The law of the enzyme in micromol/(L min)."""
    return 33 * s / (31 + s)


def chords(rows, step=4):
    """(mean concentration, rate per minute) of the chords of `step` readings."""
    return [((rows[i][1] + rows[i + step][1]) / 2, (rows[i][1] - rows[i + step][1]) / (rows[i + step][0] - rows[i][0]) * 60) for i in range(0, len(rows) - step, step)]


# ------------------------------------------------------------------------------------------ small things
def card(c, x0, y0, x1, y1, title="", colour=GREY):
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=0.9, fill=tint(colour, 0.94), layer=BACK)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.3, title)


def bar(c, x0, y0, x1, y1, colour, share=0.6):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=0.9, fill=tint(colour, share), layer=MAIN)


def whisker(c, p, q, colour="ink", r=0.1, width=1.1):
    """An error from p to q, with a small line across each end."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    c.segment(p, q, color=colour, width=width)
    for e in (p, q):
        c.segment((e[0] - r * u[1], e[1] + r * u[0]), (e[0] + r * u[1], e[1] - r * u[0]), color=colour, width=width)


def band(c, at, x0, x1, low, high, colour=GREY, share=0.82, n=60):
    """The area between two curves, behind everything."""
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    c.path([at(x, low(x)) for x in xs] + [at(x, high(x)) for x in reversed(xs)], closed=True, color=None, width=0, fill=tint(colour, share), layer=BACK)


__all__ = ["ALL", "EARLY", "GAS", "K1", "K2", "LATE", "ONE", "TWO", "band", "bar", "bend", "card", "chords", "dye", "eats", "enzyme", "fit", "law", "line", "miss", "noise", "readings", "same", "tank90", "whisker"]
