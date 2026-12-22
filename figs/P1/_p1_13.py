"""Shared by the figures of P1, Chapter 13: the colours, the table of Boyle, the syringe, and the numbers of the text.

The same thing has the same colour in each figure: the air blue, the mercury grey, a push or a hand orange. The table is
read from data/P1/boyle-1662, and each number that the text gives for it is checked here.
"""

import math
import os
from fractions import Fraction

import numpy as np

from chb.figlib import BACK, tint
from chb.figlib import physics as ph

AIR = "#1D4ED8"          # the air and its molecules
OXYGEN = "#A1381B"       # a molecule of oxygen, where it differs from nitrogen
PUSH = "#B45309"         # a push, a hand, a weight
MERCURY = "#6B7280"
MARK = "#0F6868"         # a line or a word that is not a thing

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
_DATA = os.path.join(ROOT, "data", "P1", "boyle-1662", "extract")
BOYLE = ph.read_table(os.path.join(_DATA, "pressure-volume.csv"))
V, P = BOYLE["V_spaces"], BOYLE["p_inHg"]        # the room in spaces of 1/4 inch, the pressure in inches of mercury
PV = V * P
MEAN = PV.mean()
LINE = ph.linear_fit(1 / V, P)
assert len(V) == 25 and round(MEAN, 1) == 1408.0 and round(PV.min(), 1) == 1395.9 and 1415.2 < PV.max() < 1415.3
assert round(100 * PV.std(ddof=1) / MEAN, 2) == 0.35 and np.abs(PV / MEAN - 1).max() < 0.009
assert abs(LINE.intercept) < 0.2 and round(LINE.slope) == 1403


def printed():
    """The rows of the table as they are printed: {A1: (A2, B, D, E)}, each one a string like 58 13/16."""
    with open(os.path.join(_DATA, "condensation.csv"), encoding="utf-8") as f:
        rows = [line.strip().split(",") for line in f][1:]
    return {int(r[0]): tuple(r[1:]) for r in rows}


def number(s):
    """The value of a printed number."""
    return float(sum(Fraction(w) for w in s.split()))


def mixed(s):
    """A printed number as TeX, with its fraction."""
    whole, _, part = s.partition(" ")
    if not part:
        return whole
    a, b = part.split("/")
    return rf"{whole}\tfrac{{{a}}}{{{b}}}"


# the syringe of the text: 10 mL and a bore of 14.5 mm
BORE = 14.5e-3                                          # m
AREA = math.pi * BORE ** 2 / 4                          # m2
assert round(AREA * 1e4, 2) == 1.65
PUSH_N = 100e3 * AREA                                   # N, the push that adds 100 kPa
assert round(PUSH_N, 1) == 16.5 and round(PUSH_N / 9.80665, 1) == 1.7


def syringe(c, x, y, ml, scale=0.42, words=True):
    """A 10 mL syringe that lies with its tip to the left. (x, y) is the middle of the inner end of the barrel, `scale`
    the length of 1 mL. Gives the x of the end of the plunger rod."""
    h, end = 0.95, x + 11.6 * scale
    face = x + ml * scale
    c.path([(x, y - h), (face, y - h), (face, y + h), (x, y + h)], color=None, fill=tint(AIR, 0.82), closed=True,
           layer=BACK)
    c.path([(end, y + h + 0.45), (end, y + h), (x, y + h), (x, y + 0.2), (x - 0.75, y + 0.2)], width=1.0)
    c.path([(end, y - h - 0.45), (end, y - h), (x, y - h), (x, y - 0.2), (x - 0.75, y - 0.2)], width=1.0)
    c.polygon([(face, y - h), (face + 0.36, y - h), (face + 0.36, y + h), (face, y + h)], fill=tint("ink", 0.35),
              width=0.8)
    rod = face + 12.0 * scale
    c.polygon([(face + 0.36, y - 0.22), (rod, y - 0.22), (rod, y + 0.22), (face + 0.36, y + 0.22)],
              fill=tint("ink", 0.85), width=0.7)
    c.polygon([(rod, y - 0.75), (rod + 0.2, y - 0.75), (rod + 0.2, y + 0.75), (rod, y + 0.75)], fill=tint("ink", 0.6),
              width=0.7)
    for m in range(11):
        long = 0.5 if m % 5 == 0 else 0.3
        c.segment((x + m * scale, y - h), (x + m * scale, y - h + long), width=0.6)
    if words:
        for m in (0, 5, 10):
            c.text((x + m * scale, y - h - 0.62), str(m), size="footnotesize")
    return rod + 0.2
