"""Shared by the figures of A1, Chapter 6: ions with their signs, the chances of the simple theory of the crowd, the rules for
the activity coefficient, and the measured numbers of Hamer and Wu (1972) and of Bower and Bates (1955).

A plus ion is orange and has a plus on it, a minus ion is blue and has a minus on it, so that a figure reads in grey too.
"""

import csv
import math
from pathlib import Path

import numpy as np
from _a1 import ANALYTE, GREY, PRODUCT, RIGHT, STRUT, TITRANT, WRONG, page, tint
from _a1_numbers import PKA, davies

W = 13.46                                # the width of a page across the text, in centimetres
PLUS, MINUS, WATER = TITRANT, ANALYTE, "#A9CDE6"
ONE, TWO, THREE = "#1D4ED8", "#B45309", "#86198F"          # the curves for one, two and three charges
A = 0.509                                # the factor of the limiting law in water at 25 °C
BJERRUM = 0.715                          # nm, the distance at which two single charges in water have the energy kT, at 25 °C
DATA = Path("data/A1/hamer-wu-nacl/extract")

# The pH and the mL of sodium hydroxide of 0.1 mol/L in 100 mL with 50 mL of potassium hydrogen phthalate of 0.1 mol/L, at 25 °C:
# Bower and Bates 1955, Table 3; the reference of the book is bower1955
BOWER = ((4.1, 1.3), (4.2, 3.0), (4.3, 4.7), (4.4, 6.6), (4.5, 8.7), (4.6, 11.1), (4.7, 13.6), (4.8, 16.5), (4.9, 19.4), (5.0, 22.6),
         (5.1, 25.5), (5.2, 28.8), (5.3, 31.6), (5.4, 34.1), (5.5, 36.6), (5.6, 38.8), (5.7, 40.6), (5.8, 42.3), (5.9, 43.7))
# Citric acid in the collection of IUPAC, hydronium as a concentration: the reference is iupac2026
CITRIC = {0.0: (3.13, 4.76, 6.40), 0.1: (2.87, 4.35, 5.68), 1.0: (2.63, 4.11, 5.34)}


def measured(name):
    """The molality and the mean activity coefficient of nacl, hcl or kno3 at 25 °C, as two lists."""
    with open(DATA / f"{name}.csv", newline="", encoding="utf-8") as f:
        rows = [(float(r["molality_mol_per_kg"]), float(r["gamma"])) for r in csv.DictReader(f)]
    return [m for m, _ in rows], [g for _, g in rows]


def salt(m):
    """The mean activity coefficient of sodium chloride at the molality m, by the equation that Hamer and Wu print with their table."""
    r = math.sqrt(m)
    return 10 ** (-0.5108 * r / (1 + 1.4495 * r) + 2.0442e-2 * m + 5.7927e-3 * m ** 2 - 2.8860e-4 * m ** 3)


def limiting(z, i):
    """The limiting law."""
    return 10 ** (-A * z * z * math.sqrt(i))


def guntelberg(z, i):
    """The rule with the first correction only."""
    r = math.sqrt(i)
    return 10 ** (-A * z * z * r / (1 + r))


def step(i):
    """The step s of the chapter: minus the logarithm of the coefficient of an ion with one charge by the rule of Davies."""
    return -math.log10(davies(1, i))


def thickness(i):
    """The thickness of the cloud in nm."""
    return 0.304 / math.sqrt(i)


def chance(r, i, sign):
    """How many times more often than by chance an ion with one charge is at r nm from a plus ion: sign is -1 or 1."""
    return math.exp(-sign * BJERRUM / r * math.exp(-r / thickness(i)))


def moment(rng, i, reach, near=0.3):
    """One moment round a plus ion: the ions of both kinds in a ball of `reach` nm, as (x, y, z, sign). The number in each place
    follows the chance above, and no ion comes nearer than `near` nm."""
    each, out = i * 0.602214 * 4 / 3 * math.pi * reach ** 3, []
    for sign in (1, -1):
        top = chance(near, i, sign) if sign < 0 else 1.0
        for _ in range(rng.poisson(each * top)):
            v = rng.normal(size=3)
            r = reach * rng.random() ** (1 / 3)
            if r > near and rng.random() * top < chance(r, i, sign):
                out.append((*(r * v / np.linalg.norm(v)), sign))
    return out


def titrated(ph, crowd):
    """Phthalate with sodium hydroxide in 100 mL, 0.05 mol/L in all: the mL of hydroxide of 0.1 mol/L at a pH and the ionic
    strength, with the table constants as they are or corrected by the rule of Davies for the crowd."""
    k1, k2, h, i = 10 ** -PKA["phthalic acid"][0], 10 ** -PKA["phthalic acid"][1], 10 ** -ph, 0.05
    for _ in range(40):
        g1, g2 = (davies(1, i), davies(2, i)) if crowd else (1, 1)
        free, a, b = h / g1, k1 / g1, k2 * g1 / g2           # hydronium as a concentration, and the two mixed constants
        d = h * h + a * h + a * b
        x, y = a * h / d, a * b / d
        soda = 0.05 * (x + 2 * y) - 0.05 - free
        i = 0.5 * (0.05 + soda + free + 0.05 * x + 0.2 * y)
    return 1000 * soda, i


def ion(c, x, y, z, r=0.2, faint=False, width=0.8):
    """An ion with its charge drawn as strokes: z = 1, 2, 3 or -1, -2, -3."""
    ink = PLUS if z > 0 else MINUS
    c.circle((x, y), r, n=28, fill=tint(ink, 0.82 if not faint else 0.94), color=ink, width=width)
    n, a = abs(z), {1: 0.5, 2: 0.28, 3: 0.2}[abs(z)] * r
    for k in range(n):
        u = x + (k - (n - 1) / 2) * {1: 0, 2: 0.74, 3: 0.56}[n] * r
        c.segment((u - a, y), (u + a, y), color=ink, width=1.1 if r > 0.12 else 0.8)
        if z > 0:
            c.segment((u, y - a), (u, y + a), color=ink, width=1.1 if r > 0.12 else 0.8)


def water(c, x, y, r=0.1):
    """A water molecule as one small ball."""
    c.circle((x, y), r, n=18, fill=WATER, color="#3B6E91", width=0.45)


def dot(c, x, y, colour="ink", r=0.075):
    """A measured value."""
    c.circle((x, y), r, n=18, fill=colour, color="white", width=0.5)


def panel(c, x0, y0, x1, y1, colour="light", fill=None):
    """A frame for one part of a figure."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=colour, width=0.8, closed=True, layer=0, **({"fill": fill} if fill else {}))


def beaker(c, x, y, w, h, full=0.7, colour="#2F7FB5"):
    """A beaker with its floor in the middle at (x, y), filled to the part `full` of its height."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + full * h), (x - w / 2, y + full * h)], fill=tint(colour, 0.84), color=None)
    c.segment((x - w / 2, y + full * h), (x + w / 2, y + full * h), color=colour, width=0.8)
    c.path([(x - w / 2 - 0.1, y + h + 0.05), (x - w / 2, y + h - 0.05), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h - 0.05),
            (x + w / 2 + 0.1, y + h + 0.05)], color="ink", width=1.4)


def meter(c, x, y, words, w=2.1, h=0.85, colour="ink"):
    """A meter with its middle at (x, y) and the number on its window."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color="ink", width=1.1, fill="#E5E7EB")
    c.rounded_rect(x - w / 2 + 0.14, y - h / 2 + 0.13, x + w / 2 - 0.14, y + h / 2 - 0.13, 0.05, color=GREY, width=0.6, fill="white")
    c.text((x, y), STRUT + words, color=colour)


def probe(c, x, top, low):
    """The glass stick of a meter from the height top down to low."""
    c.rounded_rect(x - 0.13, low, x + 0.13, top, 0.12, color="ink", width=0.9, fill="#F3F4F6")
    c.circle((x, low + 0.12), 0.14, n=24, fill="#CBD5E1", color="ink", width=0.8)


__all__ = ["A", "ANALYTE", "BJERRUM", "BOWER", "CITRIC", "GREY", "MINUS", "ONE", "PLUS", "PRODUCT", "RIGHT", "STRUT", "THREE", "TITRANT",
           "TWO", "W", "WATER", "WRONG", "beaker", "chance", "davies", "dot", "guntelberg", "ion", "limiting", "measured", "meter", "moment", "page", "panel",
           "probe", "salt", "step", "thickness", "tint", "titrated", "water"]
