"""Shared by the figures of T2, Chapter 11: crystals, a bed of round grains, drops, pots with a boiling liquid, the model of a drying
with two parts, the water inside a slab, the time of a filtration and the readings of the potato slices.

Each number is computed here, and an `assert` compares it with the text.
"""

import csv
import math
import random
from pathlib import Path

from _t2 import GREY, HEAT, STILL, SUGAR, WATER, tint
from chb.figlib import BACK, FILL, MAIN, MARK

ROOT = Path(__file__).resolve().parents[2]
SAND = "#C08A3E"


# ---------------------------------------------------------------------------------------------- small things to draw
def dot(c, p, colour="ink", r=0.09, ring=False):
    """A measured point; an invented one is an open ring."""
    c.circle(p, r, fill="#FFFFFF" if ring else colour, color=colour, width=1.2 if ring else 0.5, layer=MARK)


def crystal(c, x, y, s, turn=0.0, colour=SUGAR, k=0.72, layer=FILL):
    """A crystal of the width s with its middle at (x, y): a plate with six corners and one inner edge."""
    pts = [(-0.5, -0.12), (-0.18, -0.42), (0.38, -0.36), (0.5, 0.10), (0.16, 0.42), (-0.4, 0.34)]
    a, b = math.cos(turn), math.sin(turn)
    at = lambda p: (x + s * (p[0] * a - p[1] * b), y + s * (p[0] * b + p[1] * a))
    c.polygon([at(p) for p in pts], fill=tint(colour, k), color=colour, width=0.9 if s > 0.25 else 0.5, layer=layer)
    if s > 0.3:
        c.path([at((-0.4, 0.34)), at((0.02, 0.14)), at((0.5, 0.10))], color=tint(colour, 0.35), width=0.6, layer=layer)
        c.segment(at((0.02, 0.14)), at((-0.18, -0.42)), color=tint(colour, 0.35), width=0.6, layer=layer)


def drop(c, x, y, r=0.09, colour=WATER, k=0.25, down=True):
    """A falling drop with its round part at (x, y)."""
    s = 1 if down else -1
    ring = [(x + r * math.cos(math.radians(a)), y + s * r * math.sin(math.radians(a))) for a in range(150, 391, 20)]
    c.path([(x, y + s * 2.1 * r), *ring], closed=True, color=colour, width=0.6, fill=tint(colour, k), layer=MARK)


def bed(x0, y0, x1, y1, r, seed=1, shake=0.10):
    """The middles of round grains of the radius r in rows, that fill a box from below."""
    rng, out, row, y = random.Random(seed), [], 0, y0 + r
    while y + r <= y1 + 1e-6:
        x = x0 + r + (r if row % 2 else 0)
        while x + r <= x1 + 1e-6:
            out.append((x + rng.uniform(-shake, shake) * r, y + rng.uniform(-shake, shake) * r))
            x += 2.02 * r
        y += 1.76 * r
        row += 1
    return out


def grains(c, middles, r, colour=SAND, k=0.55, width=0.6, layer=FILL):
    for p in middles:
        c.circle(p, 0.96 * r, n=36, fill=tint(colour, k), color=colour, width=width, layer=layer)


def pot(c, x, y, w, h, level, colour=STILL, k=0.75, lid=False, edge="ink"):
    """A pan with round lower corners, cut open; (x, y) is its lower left corner and `level` the share that is filled."""
    r = 0.3 * min(w, h)
    low = [(x + r * (1 - math.sin(math.radians(a))), y + r * (1 - math.cos(math.radians(a)))) for a in range(90, -1, -10)]
    side = [*low, *[(2 * x + w - p, q) for p, q in reversed(low)]]
    top = y + max(level * h, r)
    c.path([(x, top), *side, (x + w, top)], closed=True, color=None, fill=tint(colour, k), layer=BACK)
    wall = [(x, y + h), *side, (x + w, y + h)]
    c.path(wall, closed=lid, color=edge, width=1.3, layer=MAIN)


def steam(c, x, y, h=0.6, colour=GREY, n=3, gap=0.28):
    """Wavy lines that rise from (x, y)."""
    for i in range(n):
        a = x + (i - (n - 1) / 2) * gap
        c.path([(a + 0.06 * math.sin(2 * math.pi * k / 10), y + h * k / 20) for k in range(21)], color=colour, width=0.8)


def fire(c, x, y, s=0.4):
    """A small flame with its foot at (x, y)."""
    c.path([(x - 0.3 * s, y + 0.15 * s), (x - 0.35 * s, y + 0.5 * s), (x - 0.1 * s, y + 0.4 * s), (x, y + s), (x + 0.2 * s, y + 0.5 * s),
            (x + 0.35 * s, y + 0.6 * s), (x + 0.3 * s, y + 0.15 * s), (x, y)], closed=True, color=HEAT, width=0.8, fill=tint(HEAT, 0.6))


# ---------------------------------------------------------------------------------------------- crystals
def grown(share, seed=1.0):
    """The width at the end for seeds that are this share of the final mass (eq:scd-seed-size)."""
    return seed * share ** (-1 / 3)


assert [round(grown(s), 1) for s in (0.001, 0.01, 0.05)] == [10.0, 4.6, 2.7] and round(grown(10), 2) == 0.46

# ---------------------------------------------------------------------------------------------- the filter
JOB_A, JOB_B = 1.0e-3 * 1.0e11 * 20 / (2 * 1.0e5), 1.0e-3 * 1.0e10 / 1.0e5         # s/m^2 and s/m, ex:scd-press
READINGS = ((0.5, 71), (1.0, 239), (1.5, 512), (2.0, 878))                         # L and s, invented, ex:scd-two-constants


def filter_time(v):
    """The seconds for v cubic metres on one square metre."""
    return JOB_A * v * v + JOB_B * v


assert [round(filter_time(v) / 60, 1) for v in (0.1, 0.2, 0.4, 0.8)] == [1.8, 7.0, 27.3, 108.0]


def filter_line():
    """The slope and the height at zero of the line through the readings."""
    x, y = [v for v, _ in READINGS], [t / v for v, t in READINGS]
    slope = (y[-1] - y[0]) / (x[-1] - x[0])
    return slope, y[0] - slope * x[0]


assert [round(v) for v in filter_line()] == [198, 43]


def left_in_cake(fillings, cells):
    """What is left in a cake of so many cells in a row, each of them well mixed."""
    out, term, below = 0.0, math.exp(-cells * fillings), 0.0
    for k in range(cells):
        below += term
        out += below / cells
        term *= cells * fillings / (k + 1)
    return out


assert [round(100 * left_in_cake(f, 5), 1) for f in (1, 2)] == [17.5, 0.9]


# ---------------------------------------------------------------------------------------------- a drying with two parts
class Drying:
    """thm:scd-drying-time: k is the dry mass by the area and the first speed, in hours."""

    def __init__(self, x0, xc, xs, k):
        self.x0, self.xc, self.xs, self.k = x0, xc, xs, k
        self.bend = k * (x0 - xc)
        self.tau = k * (xc - xs)

    def water(self, t):
        return self.x0 - t / self.k if t < self.bend else self.xs + (self.xc - self.xs) * math.exp(-(t - self.bend) / self.tau)

    def speed(self, x):
        """As a share of the first speed."""
        return 1.0 if x > self.xc else max((x - self.xs) / (self.xc - self.xs), 0)


TRAY = Drying(0.60, 0.15, 0.02, 20 / 1.5)                                           # ex:scd-dryer
assert round(TRAY.bend, 1) == 6.0 and round(TRAY.water(8.54), 3) == 0.050
OPENING = Drying(20, 8, 0, 1)                                                      # g of water, 1 g in an hour, the bend is invented
TOWELS = ((0, 8.00), (1, 6.50), (2, 5.00), (3, 3.50), (4, 2.32), (5, 1.60), (6, 1.17), (8, 0.75), (10, 0.59), (15, 0.51))


# ---------------------------------------------------------------------------------------------- the inside of a slab
def slab(z, clocks, bi, terms=24):
    """The share of the water that can leave at the height z (0 at the closed side, 1 at the skin) after so many clocks L^2/2D. `bi`
    is the wind: the resistance of the inside by that of the air."""
    out = 0.0
    for n in range(terms):
        a, b = n * math.pi, (n + 0.5) * math.pi
        for _ in range(70):
            m = (a + b) / 2
            if (m * math.sin(m) - bi * math.cos(m)) * (-1) ** n < 0:
                a = m
            else:
                b = m
        b = (a + b) / 2
        out += 4 * math.sin(b) / (2 * b + math.sin(2 * b)) * math.cos(b * z) * math.exp(-b * b * clocks / 2)
    return out


def slab_mean(clocks, bi, n=60):
    return sum(slab((i + 0.5) / n, clocks, bi) for i in range(n)) / n


assert abs(slab(0, 0.1, 10) - 1) < 0.01 and slab(1, 0.1, 20) < 0.2 and abs(slab_mean(0.393, 1e6) - 0.5) < 0.004


# ---------------------------------------------------------------------------------------------- the potato slices
def potato(number):
    """(hours, °C of the skin, g) of one slice: 1 for 5 mm, 2 for 10 mm, 3 for 15 mm [boutelba2018]."""
    with open(ROOT / "data/T2/potato-slices/extract/readings.csv", encoding="utf-8") as f:
        return [(float(r["time_min"]) / 60, float(r["surface_C"]), float(r["mass_g"])) for r in csv.DictReader(f) if r["slice"] == str(number)]


# ---------------------------------------------------------------------------------------------- water that stays
def wood(rh, celsius=21.0):
    """The percent of water in wood in air of the relative humidity rh (percent), a fitted formula [wikipediaemc2026]."""
    t, h = 1.8 * celsius + 32, rh / 100
    w = 330 + 0.452 * t + 0.00415 * t * t
    k = 0.791 + 4.63e-4 * t - 8.44e-7 * t * t
    k1 = 6.34 + 7.75e-4 * t - 9.35e-5 * t * t
    k2 = 1.09 + 2.84e-2 * t - 9.04e-5 * t * t
    a = k * h
    return 1800 / w * (a / (1 - a) + (k1 * a + 2 * k1 * k2 * a * a) / (1 + k1 * a + k1 * k2 * a * a))


assert all(abs(wood(h) - v) < 0.12 for h, v in ((30, 6.2), (50, 9.2), (65, 12.0), (80, 16.0), (90, 20.5)))
CORN = ((25, 7.9), (35, 9.5), (45, 11.0), (55, 12.6), (65, 14.2), (75, 16.0), (85, 18.2))
WHEAT = ((25, 7.7), (35, 8.9), (45, 10.1), (55, 11.4), (65, 12.8), (75, 14.7))

__all__ = ["CORN", "OPENING", "READINGS", "SAND", "TOWELS", "TRAY", "WHEAT", "Drying", "bed", "crystal", "dot", "drop", "filter_line", "filter_time",
           "fire", "grains", "grown", "left_in_cake", "pot", "potato", "slab", "slab_mean", "steam", "wood"]
