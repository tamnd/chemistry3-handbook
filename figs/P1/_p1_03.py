"""Shared by the figures of P1, Chapter 3: the colours of the chapter, the numbers of the five glasses, and the things
on the kitchen table.

The same substance has the same colour in each figure, and the same as in P2, Chapter 1. No person has done the lab
yet, so the masses of the gas are computed, and `gas` is the whole computation: the soda or the acid sets the limit.
"""

import random

from chb.figlib import BACK, FILL, tint
from chb.figlib import chem as ch

SODA = "#B45309"         # baking soda, orange
ACID = "#3F7D20"         # citric acid, green
CO2 = "#1D4ED8"          # carbon dioxide, blue
WATER = "#4C7391"        # water, grey-blue
SALT = "#86198F"         # sodium citrate, violet
MARK = "#0F6868"         # a line or a word that is not a substance
BREAD = "#B7791F"        # a slice of bread
CHEESE = "#EAB308"       # a slice of cheese

# g/mol, from the atomic weights of substances/elements.yaml
AR = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "Na": 22.990, "Fe": 55.845}


def molar(species):
    return sum(AR[e] * n for e, n in ch.atoms_of(species).items())


FOAM = ({"NaHCO3": 3, "C6H8O7": 1}, {"CO2": 3, "H2O": 3, "Na3C6H5O7": 1})
AMMONIA = ({"N2": 1, "H2": 3}, {"NH3": 2})
WATERS = ({"H2": 2, "O2": 1}, {"H2O": 2})
for _left, _right in (FOAM, AMMONIA, WATERS):
    ch.conserved(_left, _right)

SODA_G = 2.00                                # g of baking soda in each glass
ACIDS = (0.5, 1.0, 1.5, 2.0, 3.0)            # g of citric acid in the five glasses


def times(masses, left):
    """How often the reaction can run, in mol: the smallest of amount divided by coefficient."""
    return min(masses[s] / molar(s) / n for s, n in left.items())


def gas(acid, soda=SODA_G):
    """The mass of CO2 in g that the glass can make."""
    return 3 * times({"NaHCO3": soda, "C6H8O7": acid}, FOAM[0]) * molar("CO2")


BEND = SODA_G / molar("NaHCO3") / 3 * molar("C6H8O7")        # g of acid that uses up all the soda
assert round(BEND, 3) == 1.525
assert [round(gas(a), 2) for a in ACIDS] == [0.34, 0.69, 1.03, 1.05, 1.05]


def bar(c, x0, y0, x1, y1, **style):
    """A bar from corner to corner."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, **style)


# ------------------------------------------------------------------------------- things on the kitchen table, in cm
def tumbler(c, x, y, w=1.7, h=2.3, level=0.4, foam=0.0, bubbles=0, seed=1, k=1.0):
    """A wide open glass of water with the middle of its foot at (x, y). foam is the height of the foam
    in cm, and k makes the bubbles larger."""
    a, b, top = x - w / 2, x + w / 2, y + level * h
    c.path([(a, y), (b, y), (b, top), (a, top)], closed=True, color=None, fill=tint(WATER, 0.8), layer=BACK)
    rnd = random.Random(seed)
    step = 0.15 * k
    n = round(foam / step)
    cols = round(w / 0.19 / k)
    for j in range(n):
        for i in range(cols):
            r = k * (0.07 + 0.04 * rnd.random())
            px = min(max(a + w * (i + 0.5 + 0.3 * rnd.random()) / cols, a + r + 0.02), b - r - 0.02)
            c.circle((px, top + 0.08 * k + step * j), r, n=24, color="muted", width=0.35, fill="white", layer=FILL)
    if not n:
        c.segment((a, top), (b, top), color=WATER, width=0.6)
    for _ in range(bubbles):
        r = k * (0.03 + 0.035 * rnd.random())
        c.circle((a + 0.12 * k + (w - 0.24 * k) * rnd.random(), y + 0.12 * k + (level * h - 0.24 * k) * rnd.random()), r, n=24,
                 color="muted", width=0.35, fill="white", layer=FILL)
    c.path([(a - 0.06, y + h + 0.03), (a, y + h - 0.05), (a, y), (b, y), (b, y + h - 0.05), (b + 0.06, y + h + 0.03)],
           width=1.0)


def slice_of_bread(c, x, y, s=1.0):
    """A slice of bread, seen from the front, with its middle at (x, y) and about s wide."""
    pts = [(-0.40, -0.45), (0.40, -0.45), (0.40, 0.12), (0.48, 0.25), (0.42, 0.42), (0.22, 0.48), (-0.22, 0.48),
           (-0.42, 0.42), (-0.48, 0.25), (-0.40, 0.12)]
    c.path([(x + s * a, y + s * b) for a, b in pts], closed=True, color=BREAD, width=1.2, fill=tint(BREAD, 0.72))


def slice_of_cheese(c, x, y, s=1.0):
    """A square slice of cheese with three holes."""
    h = 0.4 * s
    c.path([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], closed=True, color=BREAD, width=0.7,
           fill=tint(CHEESE, 0.4))
    for a, b, r in ((-0.18, 0.14, 0.09), (0.16, -0.05, 0.07), (-0.08, -0.2, 0.06)):
        c.circle((x + s * a, y + s * b), s * r, n=30, color=BREAD, width=0.5, fill="white")


def sandwich(c, x, y, s=1.0):
    """A sandwich from the side: bread, cheese, bread."""
    for k, (colour, share, half) in enumerate(((BREAD, 0.72, 0.5), (CHEESE, 0.4, 0.54), (BREAD, 0.72, 0.5))):
        h = 0.10 if k == 1 else 0.2
        y0 = y + s * (-0.25, -0.05, 0.05)[k]
        c.rounded_rect(x - half * s, y0, x + half * s, y0 + h * s, (0.02 if k == 1 else 0.07) * s, color=BREAD,
                       width=0.9, fill=tint(colour, share))
