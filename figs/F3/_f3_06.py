"""Shared by the figures of F3, Chapter 6: the colours, the numbers of the examples, and drawing helpers.

The masses are those of data/F3/rayleigh-1894. The heats of combustion are those of Prosen, Jessup and Rossini (1944). The jug
is the lab of Chapter 5. Each number that the text gives for them is checked here with an `assert`.
"""

import csv
import math
import statistics
from math import hypot, sqrt

from _f3_05 import LATER, MEAN, READ, ROOT, SPREAD, across, bar, held, reach

from chb.figlib import tint

__all__ = ["LATER", "MEAN", "READ", "SPREAD", "across", "bar", "held", "reach"]

with (ROOT / "data/F3/rayleigh-1894/extract/weighings.csv").open(encoding="utf-8") as _f:
    _ROWS = [r for r in csv.DictReader(_f) if r["electrified"] == "no"]
FROM_AIR = [float(r["mass_g"]) for r in _ROWS if r["from"] == "air"]
FROM_COMPOUNDS = [float(r["mass_g"]) for r in _ROWS if r["from"] != "air"]


def mean_and_u(xs):
    """The mean and its standard uncertainty."""
    return statistics.mean(xs), statistics.stdev(xs) / sqrt(len(xs))


M1, U1 = mean_and_u(FROM_AIR)
M2, U2 = mean_and_u(FROM_COMPOUNDS)
GAP, U_GAP = M1 - M2, hypot(U1, U2)
assert (len(FROM_AIR), len(FROM_COMPOUNDS)) == (12, 8)
assert f"{M1:.5f} {U1:.5f} {M2:.5f} {U2:.5f} {GAP:.4f} {U_GAP:.5f}" == "2.31017 0.00004 2.29947 0.00049 0.0107 0.00049"
assert f"{100 * U1 / M1:.3f} {100 * U2 / M2:.2f} {100 * U_GAP / GAP:.1f} {GAP / U_GAP:.0f}" == "0.002 0.02 4.6 22"

M_AR, M_N2 = 39.95, 28.014
FACTOR = M_N2 / (M_AR - M_N2)


def argon(m1, m2):
    """The share of argon among the molecules of "nitrogen from the air", in percent."""
    return 100 * (m1 / m2 - 1) * FACTOR


ARGON = argon(M1, M2)
_D1, _D2 = argon(M1 + U1, M2) - ARGON, argon(M1, M2 + U2) - ARGON
U_ARGON = hypot(_D1, _D2)
TODAY = 100 * 0.934 / (78.084 + 0.934)
assert f"{FACTOR:.3f} {ARGON:.2f} {U_ARGON:.2f} {TODAY:.2f} {_D1:.3f} {_D2:.3f}" == "2.347 1.09 0.05 1.18 0.004 -0.050"

DIAMOND, U_DIAMOND, GRAPHITE, U_GRAPHITE = 395.343, 0.096, 393.447, 0.045
LEVELS, U_LEVELS = DIAMOND - GRAPHITE, hypot(U_DIAMOND, U_GRAPHITE)
assert f"{LEVELS:.3f} {U_LEVELS:.3f} {100 * U_LEVELS / LEVELS:.1f}" == "1.896 0.106 5.6"
assert f"{100 * U_DIAMOND / DIAMOND:.3f} {100 * U_GRAPHITE / GRAPHITE:.3f}" == "0.024 0.011"

# The jug of the lab of Chapter 5: 142 g empty, 649 g with water, 500 mL; u in the same units.
FULL_JUG, EMPTY_JUG, VOLUME = 649, 142, 500
U_STEP = 1 / sqrt(12)
U_VOLUME = 5 * hypot(2 / sqrt(3), 100 * math.pi * 25 * 0.1 / 500 / sqrt(3))
assert f"{U_STEP:.2f} {U_VOLUME:.1f} {sqrt(2) * U_STEP:.2f}" == "0.29 7.3 0.41"


def density(full, empty, volume):
    return (full - empty) / volume


RHO = density(FULL_JUG, EMPTY_JUG, VOLUME)
PIECES = (density(FULL_JUG + 0.29, EMPTY_JUG, VOLUME) - RHO, density(FULL_JUG, EMPTY_JUG + 0.29, VOLUME) - RHO,
          density(FULL_JUG, EMPTY_JUG, VOLUME + 7.3) - RHO)
U_RHO = sqrt(sum(p * p for p in PIECES))
assert f"{RHO:.3f} {U_RHO:.3f} {100 * U_RHO / RHO:.2f}" == "1.014 0.015 1.44"
assert [f"{p:.4f}" for p in PIECES] == ["0.0006", "-0.0006", "-0.0146"]


def block(c, x, y, w, h, colour, light=0.65, width=0.8, line=True):
    """A rectangle with its lower left corner at (x, y)."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color=colour if line else None, width=width, fill=tint(colour, light))


# One pipette of 25 mL with a limit of 0.03 mL, filled three times (6.4).
U_RING, U_HAND = 0.03 / sqrt(3), 0.010
assert f"{U_RING:.3f} {3 * U_RING:.3f} {sqrt(3) * U_RING:.3f} {sqrt(3) * U_HAND:.3f}" == "0.017 0.052 0.030 0.017"
assert f"{hypot(3 * U_RING, sqrt(3) * U_HAND):.3f} {100 * hypot(3 * U_RING, sqrt(3) * U_HAND) / 75:.2f}" == "0.055 0.07"
assert f"{hypot(sqrt(3) * U_RING, sqrt(3) * U_HAND):.3f}" == "0.035"

# The bottle in the refrigerator (6.5). All its inputs are invented.
BOTTLE = {"days": (30, 2), "energy": (80, 10), "temperature": (5, 2)}


def lasts(days, energy, temperature):
    """How many days the solution is good at a temperature in °C, if it is good for `days` at 25 °C. energy in kJ/mol."""
    return days * math.exp(1000 * energy / 8.314 * (1 / (273.15 + temperature) - 1 / 298.15))


BEST = lasts(30, 80, 5)
ENDS = {}
for _k in BOTTLE:
    _v = [sorted(lasts(**{**{q: b for q, (b, _) in BOTTLE.items()}, _k: BOTTLE[_k][0] + s * BOTTLE[_k][1]}) for s in (-1, 1))]
    ENDS[_k] = tuple(_v[0])
assert f"{BEST:.0f} {BEST / 30:.1f}" == "305 10.2"
assert {k: (round(a), round(b)) for k, (a, b) in ENDS.items()} == {"days": (285, 326), "energy": (229, 408), "temperature": (239, 392)}
LEFT, RIGHT = (sqrt(sum((v[i] - BEST) ** 2 for v in ENDS.values())) for i in (0, 1))
assert f"{LEFT:.0f} {RIGHT:.0f} {BEST - LEFT:.0f} {BEST + RIGHT:.0f}" == "104 136 202 442"
