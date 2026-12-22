"""Shared by the figures of P2, Chapter 4: the colours of the chapter and the numbers of the text.

The system is always teal (the accent), its surroundings are always orange, and water is always the same light blue.
Each number that the text of the chapter gives is checked here with an `assert`.
"""

import math

from chb.figlib import BACK, tint

SURR = "#B45309"         # the surroundings, and the heat that goes to them
WATER = "#2B6CB0"        # ice and water
DYE = "#86198F"          # a dye
ZERO_C = 273.15          # K

# ---------------------------------------------------------------------------------------- energies of Section 4.1, kJ/mol
M_WATER = 18.015                                       # g/mol
DH_FUS = 333.427 * M_WATER                             # J/mol, ice to water at 0 °C (feistel2006, table 19)
assert round(DH_FUS) == 6007
HF = {"H2O(l)": -285.830, "H2O(g)": -241.826, "NH4+(aq)": -133.26, "NO3-(aq)": -206.85}     # cox1989
HF_NH4NO3 = -365.56                                    # flowers2019, Appendix G
DH_VAP = HF["H2O(g)"] - HF["H2O(l)"]
DH_PACK = HF["NH4+(aq)"] + HF["NO3-(aq)"] - HF_NH4NO3
assert round(DH_VAP) == 44 and round(DH_PACK) == 25


# ------------------------------------------------------------------------------------------------- things that you can see
def cube(c, x, y, a=1.0, melt=0.0, **kw):
    """An ice cube with the lower left corner of its front at (x, y). melt > 0 makes it lower and rounder, and gives it
    a puddle of the volume that it has lost."""
    if melt:
        puddle(c, x + 0.62 * a, y + 0.02 * a, a * (0.75 + 0.4 * melt))
    k = 1 - melt
    if k <= 0.02:
        return
    s = a * k ** (1 / 3)
    x += (a - s) / 2
    d = 0.36 * s
    faces = (([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], 0.80),
             ([(x, y + s), (x + s, y + s), (x + s + d, y + s + d), (x + d, y + s + d)], 0.92),
             ([(x + s, y), (x + s + d, y + d), (x + s + d, y + s + d), (x + s, y + s)], 0.66))
    for pts, t in faces:
        c.path(pts, closed=True, color=WATER, width=0.8, fill=tint(WATER, t))
    c.segment((x + 0.2 * s, y + 0.55 * s), (x + 0.2 * s, y + 0.8 * s), color="white", width=1.4)


def puddle(c, x, y, r):
    """Water on a table, seen a little from above."""
    pts = [(x + r * (1 + 0.06 * math.sin(3 * t)) * math.cos(t), y + 0.24 * r * math.sin(t))
           for t in (2 * math.pi * i / 60 for i in range(60))]
    c.path(pts, closed=True, color=WATER, width=0.8, fill=tint(WATER, 0.8), layer=BACK)
