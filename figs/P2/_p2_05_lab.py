"""Shared by the figures of the data lab of P2, Chapter 5: the 28 mixtures of Larson and Dodge, with their constants."""

import math
from pathlib import Path

from _p2_05 import ATM, LARSON, SHAPE, ZERO_C, R, part_ammonia

from chb.figlib import physics as pl

FOLDER = Path(__file__).resolve().parents[2] / "data" / "P2" / "larson-dodge-1923" / "extract"
_one, _two = pl.read_table(str(FOLDER / "table-1.csv")), pl.read_table(str(FOLDER / "table-2.csv"))
PERCENT = {(int(t), int(p)): float(v) for t, p, v in zip(_one["T_C"], _one["p_atm"], _one["percent_NH3"], strict=True)}
PRINTED = {(int(t), int(p)): float(v) for t, p, v in zip(_two["T_C"], _two["p_atm"], _two["root_K_per_atm"], strict=True)}
assert len(PERCENT) == 28 and all(PRINTED[t, 10] == k for t, k in LARSON)
H2, N2, ARGON = 0.762, 0.235, 0.003                    # their gas, page 2924
assert ATM > 1


def own_root(at):
    """The root of K in 1/atm, for one part of nitrogen to three of hydrogen."""
    y = PERCENT[at] / 100
    return y / ((1 - y) ** 2 * SHAPE * at[1])


def true_root(at):
    """The same for the gas that they had."""
    y = PERCENT[at] / 100
    x = y / (2 * (1 + y))
    n2, h2 = (N2 - x) / (1 - 2 * x), (H2 - 3 * x) / (1 - 2 * x)
    return y / (math.sqrt(n2) * h2 ** 1.5 * at[1])


OWN = {at: own_root(at) for at in PERCENT}
OFF = {at: 100 * (OWN[at] / PRINTED[at] - 1) for at in PERCENT}          # in percent
TRUE = {at: 100 * (true_root(at) / PRINTED[at] - 1) for at in PERCENT}
assert f"{OWN[325, 10]:.4f}" == "0.0398"
assert f"{min(OFF.values()):.1f} {max(OFF.values()):.1f}" == "-1.0 -0.5"
assert f"{min(TRUE.values()):.1f} {max(TRUE.values()):.1f}" == "-0.2 0.6"
WARM = tuple(range(375, 501, 25))
GROWTH = {t: 100 * (OWN[t, 100] / OWN[t, 10] - 1) for t in WARM}
assert f"{min(GROWTH.values()):.0f} {max(GROWTH.values()):.0f}" == "3 11"


def line(ts):
    """The least-squares line of ln K at 10 atm against 1000 K / T: slope, start and the standard error of the slope."""
    xs, ys = [1000 / (ZERO_C + t) for t in ts], [2 * math.log(OWN[t, 10]) for t in ts]
    n, mx, my = len(xs), sum(xs) / len(xs), sum(ys) / len(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / sxx
    rest = sum((y - my - b * (x - mx)) ** 2 for x, y in zip(xs, ys, strict=True))
    return b, my - b * mx, math.sqrt(rest / (n - 2) / sxx)


TEMPS = tuple(range(325, 501, 25))
B, A, ERR = line(TEMPS)
assert f"{-B * R:.1f} {ERR * R:.1f}" == "-103.0 0.7"   # kJ/mol, since the slope is for 1000 K / T
_b, _a, _e = line(TEMPS[1:])                           # the forecast without the first row
assert f"{100 * part_ammonia(math.exp((_a + _b * 1000 / (ZERO_C + 325)) / 2), 10):.2f}" == "10.47"
assert f"{math.exp(A + B * 1000 / 298.15):.1e}" == "1.8e+06"
assert f"{100 * part_ammonia(OWN[400, 10], 100):.1f} {PERCENT[400, 100]}" == "24.0 24.91"
