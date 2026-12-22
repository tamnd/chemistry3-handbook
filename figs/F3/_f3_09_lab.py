"""Shared by the figures of the two labs of F3, Chapter 9: the simulated fills of a syringe and the drawing of a syringe.

The simulated hand has a true line of 0.980 g for each mL of the marks and a shift of -0.15 g, and each fill scatters by
0.058 g. The random numbers start at a fixed place. Each number of the lab page that comes from the simulation is checked
here with an `assert`, and `fit` finds each line in two ways.
"""

import math

import numpy as np
from _f3_09 import READ, fit, near, tint

SLOPE, SHIFT, SCATTER = 0.980, -0.15, 0.058
WATER = 0.997                                    # g of water on the display for 1 mL at 20 °C, weighed in air
MARKS = list(range(1, 11))
TURN = [7, 2, 10, 5, 1, 8, 4, 9, 3, 6]           # the order of the first ten fills


def runs(seed):
    """Ten fills in the order TURN, and then five at 1 mL and five at 10 mL."""
    rng = np.random.default_rng(seed)

    def fill(k):
        return round(SLOPE * k + SHIFT + rng.normal(0, SCATTER), 2)

    first = {k: fill(k) for k in TURN}
    return [first[k] for k in MARKS], [fill(k) for k in ENDS]


ENDS = [1] * 5 + [10] * 5
MASS, MASS_ENDS = runs(5)
assert MASS == [0.90, 1.73, 2.83, 3.74, 4.77, 5.82, 6.66, 7.70, 8.62, 9.64]
TEN_FILLS = fit(MARKS, MASS)
assert near(TEN_FILLS.b, 0.976, 3) and near(TEN_FILLS.ub, 0.006, 3) and near(TEN_FILLS.a, -0.13, 2)
assert near(TEN_FILLS.ua, 0.04, 2) and near(TEN_FILLS.u, 0.057, 3) and TEN_FILLS.sxx == 82.5
END_FILLS = fit(ENDS, MASS_ENDS)
assert near(END_FILLS.b, 0.975, 3) and near(END_FILLS.ub, 0.004, 3) and END_FILLS.sxx == 202.5 and near(END_FILLS.u, 0.054, 3)
ALL_FILLS = fit(MARKS + ENDS, MASS + MASS_ENDS)
assert near(ALL_FILLS.b, 0.975, 3) and near(ALL_FILLS.ub, 0.003, 3) and ALL_FILLS.sxx == 285
assert near(ALL_FILLS.a, -0.14, 2) and near(ALL_FILLS.ua, 0.02, 2)
# The same ten fills with a bubble of 0.3 mL in the one at 6 mL.
BUBBLE = [round(m - 0.3 * WATER * (k == 6), 2) for k, m in zip(MARKS, MASS, strict=True)]
WITH_BUBBLE = fit(MARKS, BUBBLE)

R = 0.75                                         # the radius of the barrel in cm, as in Chapter 3
CM = 1 / (math.pi * R * R)                       # the length of 1 mL in the barrel, in cm
LONG = 11.5 * CM                                 # the length of the barrel


def syringe(c, x, y, d, volume, label=False):
    """A syringe whose barrel ends at the tip (x, y); d = 1 has the tip above, d = -1 below. The plunger is at volume."""
    def p(u, v):                                 # u across, v along the barrel, away from the tip
        return (x + u, y - d * v)

    v = volume * CM
    if volume:
        c.polygon([p(-R, 0), p(R, 0), p(R, v), p(-R, v)], color=None, fill=tint(READ, 0.6))
    c.polygon([p(-0.2, 0.02), p(0.2, 0.02), p(0.2, -0.85), p(-0.2, -0.85)], color=None, fill=tint(READ, 0.6))
    c.polygon([p(-R, v), p(R, v), p(R, v + 0.45), p(-R, v + 0.45)], color=None, fill="muted")
    c.polygon([p(-0.22, v + 0.45), p(0.22, v + 0.45), p(0.22, v + LONG + 0.5), p(-0.22, v + LONG + 0.5)], width=0.7, fill="white")
    c.segment(p(-0.9, v + LONG + 0.5), p(0.9, v + LONG + 0.5), width=1.8)
    c.path([p(-R, LONG), p(-R, 0), p(-0.2, 0), p(-0.2, -0.9), p(0.2, -0.9), p(0.2, 0), p(R, 0), p(R, LONG)], width=1.0)
    c.segment(p(-1.3, LONG), p(1.3, LONG), width=1.4)
    for k in range(11):
        c.segment(p(R, k * CM), p(R - (0.6 if k % 5 == 0 else 0.35), k * CM), width=0.6)


def scale(c, x, words, w=5.4):
    """A kitchen scale on the table, with its display."""
    c.path([(x - w / 2, 0), (x + w / 2, 0), (x + w / 2, 2.0), (x - w / 2, 2.0)], closed=True, width=1.0, fill=tint("muted", 0.8))
    c.path([(x - 1.7, 0.4), (x + 1.7, 0.4), (x + 1.7, 1.65), (x - 1.7, 1.65)], closed=True, width=0.6, fill="white")
    c.text((x, 1.02), words, pos="center")
    c.segment((x - w / 2 + 0.4, 2.3), (x + w / 2 - 0.4, 2.3), width=2.0)


def cup(c, x, level):
    """A cup on the scale with water up to a level."""
    def half(h):
        return 1.5 + 0.35 * h / 3.0

    if level:
        c.polygon([(x - 1.5, 2.45), (x + 1.5, 2.45), (x + half(level), 2.45 + level), (x - half(level), 2.45 + level)], color=None,
                  fill=tint(READ, 0.6))
    c.path([(x - half(3), 5.45), (x - 1.5, 2.45), (x + 1.5, 2.45), (x + half(3), 5.45)], width=1.0)
