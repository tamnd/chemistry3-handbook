"""Shared by the figures of P2, Chapter 1: the colours of the chapter, the numbers of the glass, and the kitchen scale.

The same substance has the same colour in each figure. Each number that the text of the chapter gives for the glass is
checked here with an `assert`. No person has done the lab yet, so the readings come from the small model below.
"""

import math
import random

from chb.figlib import BACK, FILL, tint
from chb.figlib import chem as ch

# The colours of the chapter, one for each substance.
SODA = "#B45309"         # baking soda, orange
ACID = "#3F7D20"         # citric acid, green
CO2 = "#1D4ED8"          # carbon dioxide, blue
WATER = "#4C7391"        # water, grey-blue
SALT = "#86198F"         # sodium citrate, violet
OXYGEN = "#BE123C"       # oxygen, red
MARK = "#0F6868"         # a line that is not a substance

# g/mol, from the atomic weights of substances/elements.yaml
AR = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "Na": 22.990, "Ca": 40.078, "K": 39.098}


def molar(species):
    return sum(AR[e] * n for e, n in ch.atoms_of(species).items())


LEFT = {"NaHCO3": 3, "C6H8O7": 1}
RIGHT = {"CO2": 3, "H2O": 3, "Na3C6H5O7": 1}
ch.conserved(LEFT, RIGHT)

SODA_G = 10.0                                          # g of baking soda in the glass
XI = SODA_G / molar("NaHCO3") / 3                      # mol, how far the reaction goes when all the soda is used
GRAMS = {s: n * XI * molar(s) for s, n in {**LEFT, **RIGHT}.items()}
assert {s: round(m, 2) for s, m in GRAMS.items()} == {
    "NaHCO3": 10.0, "C6H8O7": 7.62, "CO2": 5.24, "H2O": 2.14, "Na3C6H5O7": 10.24}

# The model of the reading: all things together have 300.0 g, the gas leaves with a time constant of 25 s, and 0.15 g
# of it stay in the 100 mL of water. The time constant is a choice, not a measurement.
START, TAU, KEPT = 300.0, 25.0, 0.15


def reading(t):
    """The reading of the scale in g, t seconds after the powders fall into the water."""
    return START - (GRAMS["CO2"] - KEPT) * (1 - math.exp(-t / TAU))


assert [round(reading(t), 1) for t in (0, 10, 30, 60, 120)] == [300.0, 298.3, 296.4, 295.4, 295.0]


class Larger:
    """A canvas on which the things of the kitchen table are drawn k times larger, with their origin at `at`."""

    def __init__(self, c, k, at):
        self.c, self.k, self.at = c, k, at

    def p(self, q):
        return self.at[0] + self.k * q[0], self.at[1] + self.k * q[1]

    def path(self, pts, **kw):
        self.c.path([self.p(q) for q in pts], **kw)

    def segment(self, p, q, **kw):
        self.c.segment(self.p(p), self.p(q), **kw)

    def circle(self, p, r, **kw):
        self.c.circle(self.p(p), self.k * r, **kw)

    def rounded_rect(self, x0, y0, x1, y1, r, **kw):
        self.c.rounded_rect(*self.p((x0, y0)), *self.p((x1, y1)), self.k * r, **kw)

    def text(self, p, words, **kw):
        self.c.text(self.p(p), words, **kw)


# ------------------------------------------------------------------------------- things on the kitchen table, in cm
def scale(c, x, y, words, w=2.9, display=0.78, tall=1.0):
    """A kitchen scale with the middle of its foot at (x, y). Gives the height of its pan."""
    foot = 0.62 * tall
    c.path([(x - w / 2 + 0.25, y), (x + w / 2 - 0.25, y), (x + w / 2 - 0.1, y + foot), (x - w / 2 + 0.1, y + foot)],
           closed=True, fill=tint("ink", 0.86), width=0.8)
    c.rounded_rect(x - w / 2, y + foot, x + w / 2, y + foot + 0.14, 0.05, width=0.8, fill=tint("ink", 0.7))
    c.rounded_rect(x - display, y + 0.1, x + display, y + foot - 0.1, 0.06, width=0.5, fill="white")
    c.text((x, y + foot / 2), words)
    return y + foot + 0.14


def tumbler(c, x, y, w=1.7, h=2.3, level=0.45, foam=0.0, bubbles=0, seed=1):
    """A wide glass of water with the middle of its foot at (x, y). foam is the height of the foam as a part of h."""
    a, b, top = x - w / 2, x + w / 2, y + level * h
    c.path([(a, y), (b, y), (b, top), (a, top)], closed=True, color=None, fill=tint(WATER, 0.8), layer=BACK)
    rnd = random.Random(seed)
    if foam:
        n = max(1, round(foam * h / 0.17))
        for j in range(n):
            for i in range(9):
                r = 0.075 + 0.045 * rnd.random()
                px = min(max(a + w * (i + 0.5 + 0.3 * rnd.random()) / 9, a + r + 0.02), b - r - 0.02)
                c.circle((px, top + 0.08 + 0.17 * j), r, n=24, color="muted", width=0.35, fill="white", layer=FILL)
    else:
        c.segment((a, top), (b, top), color=WATER, width=0.6)
    for _ in range(bubbles):
        r = 0.035 + 0.04 * rnd.random()
        c.circle((a + 0.12 + (w - 0.24) * rnd.random(), y + 0.12 + (level * h - 0.24) * rnd.random()), r, n=24,
                 color="muted", width=0.35, fill="white", layer=FILL)
    c.path([(a - 0.06, y + h + 0.03), (a, y + h - 0.05), (a, y), (b, y), (b, y + h - 0.05), (b + 0.06, y + h + 0.03)],
           width=1.0)


def heap(c, x, y, w, colour):
    """A heap of white powder on a paper."""
    c.segment((x - 0.72 * w, y + 0.02), (x + 0.72 * w, y + 0.02), color="muted", width=1.4)
    if colour:
        c.path([(x - w / 2, y + 0.05), (x - 0.2 * w, y + 0.32 * w), (x + 0.1 * w, y + 0.36 * w), (x + w / 2, y + 0.05)],
               closed=True, color=colour, width=0.7, fill=tint(colour, 0.85))
