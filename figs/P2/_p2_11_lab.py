"""Shared by the figures of the home lab of P2, Chapter 11: the guesses of the text and the simulated readings.

No person has done this lab. The readings come from this program, with a fixed seed.
"""

import math

import numpy as np

NERNST = 0.05916                                       # V for a factor of ten at 25 degrees Celsius, one electron
KA = 1.75e-5                                           # acetic acid, the value of Chapter 8
C_VINEGAR = 50 / 60.05                                 # mol/L of acetic acid, 5 g in 100 mL
ZN = 1e-4                                              # mol/L of zinc ions, the guess of the text


def acid_ph(c):
    """The pH of acetic acid with c mol/L, without the salt."""
    return -math.log10((-KA + math.sqrt(KA**2 + 4 * KA * c)) / 2)


def hydrogen_rule(ph):
    """The voltage of a cup in V when H+ at 1 bar of hydrogen takes the electrons at the copper."""
    return -NERNST * ph - (-0.7618 + NERNST / 2 * math.log10(ZN))


PH = {4: acid_ph(C_VINEGAR), 3: acid_ph(C_VINEGAR / 10), 2: acid_ph(C_VINEGAR / 100), 1: 7.0}
RULE = {cup: hydrogen_rule(ph) for cup, ph in PH.items()}

rng = np.random.default_rng(1954)
SINGLE = np.round(0.70 + rng.normal(0, 0.02, 4), 2)    # V, four cups that are not quite the same
ROW = np.round(np.cumsum(SINGLE) + rng.normal(0, 0.005, 4), 2)
N = np.arange(1, 5)
SLOPE = float((N * ROW).sum() / (N**2).sum())          # V for each cup, a line through zero

# a lamp of 1.7 V at 0.3 mA, 100 ohm, and cups that sag by 0.12 V for each factor of ten in the current
SAG, REST, LAMP, OHM = 0.12, 1.0e-6, 1.70, 100.0       # V, A for the whole face, V, ohm


def lamp(cups, area=1.0, e=SLOPE):
    """The current in A and the voltage of the row in V with the lamp on."""
    lo, hi = 0.0, 0.1
    for _ in range(200):
        i = (lo + hi) / 2
        row = cups * (e - SAG * math.log10(1 + i / (REST * area)))
        need = OHM * i + LAMP + 0.05 * math.log(max(i, 1e-12) / 3e-4)
        lo, hi = (i, hi) if row > need else (lo, i)
    return i, cups * (e - SAG * math.log10(1 + i / (REST * area)))
