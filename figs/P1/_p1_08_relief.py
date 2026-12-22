"""Shared by the figures of P1, Chapter 8, Section 8.7: the toothpicks of the lab, 2 mm for each eV."""

import random

from _p1_08 import FIRST, ROW

NAMES = ROW[:18]
MM, FOOT = 2.0, 10                     # mm for one eV, and the thickness of the clay
WANT = {s: round(MM * FIRST[s] * 2) / 2 for s in NAMES}         # mm above the clay, to half a millimetre
PLACE = {"H": (0, 0), "He": (7, 0)} | {s: (k % 8, 1 + k // 8) for k, s in enumerate(NAMES[2:])}     # column and row
_rng = random.Random(8)                # a cut that misses by 0.4 mm on average, and a ruler that is read to 0.5 mm
GOT = {s: round((MM * FIRST[s] + _rng.gauss(0, 0.4)) * 2) / 2 for s in NAMES}
DIPS = (("Be", "B"), ("N", "O"), ("Mg", "Al"), ("P", "S"))
assert [round(MM * (FIRST[a] - FIRST[b]), 1) for a, b in DIPS] == [2.0, 1.8, 3.3, 0.3]
