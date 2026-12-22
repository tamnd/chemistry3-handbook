"""Shared by the figures of the home lab of P2, Chapter 5: the blue of starch with iodine, warmed and cooled. Simulated."""

import math
import random
from statistics import mean, stdev

from _p2_05 import ZERO_C, R

HEAT, HALF, FULL_BLUE = -60e3, 35.0, 0.50              # J/mol, °C and absorbance: all three are assumed, no source has them
LOSS, SCATTER, SEED = 0.05, 0.015, 1                   # iodine lost before the way down, and the scatter of one reading
WARMING, COOLING = (8, 14, 20, 26, 32, 40), (32, 26, 20, 14, 8)


def share(t):
    """The part of the iodine that is blue at t in °C, when there is much more starch than iodine."""
    k = math.exp(-HEAT / R_J * (1 / (ZERO_C + t) - 1 / (ZERO_C + HALF)))
    return k / (1 + k)


R_J = R if R > 1 else 1000 * R                         # J/(mol K)
assert f"{R_J:.3f}" == "8.314"
_r = random.Random(SEED)
UP = {t: round(FULL_BLUE * share(t) + _r.gauss(0, SCATTER), 2) for t in WARMING}
DOWN = {t: round(FULL_BLUE * (1 - LOSS) * share(t) + _r.gauss(0, SCATTER), 2) for t in COOLING}
GAPS = [DOWN[t] - UP[t] for t in COOLING]
GAP, GAP_ERR = mean(GAPS), stdev(GAPS) / math.sqrt(len(GAPS))


def straight(top):
    """The line of ln K against 1000 K / T for the way up, when the whole iodine would give the absorbance `top`: points, slope, start."""
    xs, ys = [1000 / (ZERO_C + t) for t in WARMING], [math.log(UP[t] / (top - UP[t])) for t in WARMING]
    mx, my = mean(xs), mean(ys)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / sum((x - mx) ** 2 for x in xs)
    return list(zip(xs, ys, strict=True)), b, my - b * mx


assert [f"{g:.2f}" for g in GAPS] == ["-0.01", "-0.02", "-0.02", "-0.05", "-0.03"] and f"{GAP:.3f} {GAP_ERR:.3f}" == "-0.026 0.007"
assert f"{UP[8] - UP[40]:.2f}" == "0.27"
TOPS = {top: straight(top) for top in (0.50, 0.55, 0.70)}
assert [f"{b * R_J:.0f}" for _p, b, _a in TOPS.values()] == ["76", "57", "39"]        # kJ/mol given out
BLUE, FREE, STARCH = "#1E3A8A", "#B45309", "#6B7280"
SEATED = {t: round(12 * share(t)) for t in (8, 40)}
assert SEATED == {8: 11, 40: 5}
