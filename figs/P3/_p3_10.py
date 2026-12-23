"""Shared by the figures of P3, Chapter 10: the tables of Zawidzki, the numbers of the chapter and small molecules.

In every figure of the chapter chloroform (and the first substance of a pair) is brown and acetone (the second) is blue. The
total is in ink. Raoult's line is dashed and grey, and Henry's line is dash-dotted and green.
"""

import csv
import math
import os

import numpy as np
from _p3_numbers import R

from chb.figlib import physics as pl
from chb.figlib import tint

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIRST, SECOND, HENRY = "#B45309", "#2F6690", "#3F6212"
WATER = "#2F6690"
T = 308.32                                # K, the temperature of Tables 28, 29 and 39


def table(path):
    """The columns of a table as arrays. An empty cell (no vapour was read for a pure liquid) is nan."""
    with open(path, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    return {k: np.array([float(r[k]) if r[k] else math.nan for r in rows]) for k in rows[0]}


CS2_ACETONE = table(os.path.join(ROOT, "data/P3/zawidzki-1900/extract/table-28.csv"))
CHLOROFORM_ACETONE = table(os.path.join(ROOT, "data/P3/zawidzki-1900/extract/table-29.csv"))
BROMIDES = table(os.path.join(ROOT, "data/P3/zawidzki-1900/extract/table-30.csv"))
TABLE_39 = table(os.path.join(ROOT, "data/P3/zawidzki-1900/extract/table-39.csv"))

P_CHLOROFORM, P_ACETONE = 293.1, 344.5    # mmHg, the pure liquids of Table 39
K_HENRY = 148.0                           # mmHg, chloroform in acetone, from the first rows of Table 39
A2, A3 = -2.434, 1.478                    # the two numbers of Zawidzki's own curve through Table 39


def rows_39():
    """The 16 rows (x, p of chloroform, p of acetone, total). The paper prints 0.2630 in row 4; the mean of its own two
    measurements is 0.2680 (see CITATION.md of the data folder)."""
    t = TABLE_39
    xs = [0.2680 if abs(x - 0.2630) < 1e-9 else float(x) for x in t["x"]]
    return list(zip(xs, map(float, t["p1_mmHg"]), map(float, t["p2_mmHg"]), map(float, t["total_mmHg"]), strict=True))


ELEVEN = [r for i, r in enumerate(rows_39()) if i in (0, 1, 2, 3, 5, 7, 8, 12, 13, 14, 15)]


def chloroform(x):
    """The curve of the paper for the pressure of chloroform over its mixture with acetone, in mmHg."""
    return P_CHLOROFORM * x * math.exp(A2 / 2 * (1 - x) ** 2 + A3 / 3 * (1 - x) ** 3)


def acetone(x):
    return P_ACETONE * (1 - x) * math.exp((A2 + A3) / 2 * x ** 2 - A3 / 3 * x ** 3)


def excess(x, p1, p2, first, second, kelvin=T):
    """The excess Gibbs energy in kJ/mol from two parts of a pressure and the pressures of the pure liquids."""
    return R * kelvin / 1000 * (x * math.log(p1 / (x * first)) + (1 - x) * math.log(p2 / ((1 - x) * second)))


HENRY_25 = {"O2": (0.0013, 1700), "N2": (0.00065, 1300), "CO2": (0.035, 2400)}      # mol/(kg bar) at 298.15 K, slope in K


def henry(gas, celsius):
    """How much gas 1 kg of water takes at 1 bar of that gas, in mol, from the constants of the WebBook."""
    k, d = HENRY_25[gas]
    return k * math.exp(d * (1 / (celsius + 273.15) - 1 / 298.15))


def oxygen(celsius):
    """The most oxygen in fresh water under air of 1 atm, in mg/L: the formula of Benson and Krause that the USGS uses."""
    t = celsius + 273.15
    return math.exp(-139.34411 + 1.575701e5 / t - 6.642308e7 / t ** 2 + 1.243800e10 / t ** 3 - 8.621949e11 / t ** 4)


assert [round(oxygen(t), 2) for t in (10, 20, 25, 35)] == [11.29, 9.09, 8.26, 6.95]


def ball(c, p, colour, r=0.16, letter=""):
    """One molecule as a round thing."""
    c.circle(p, r, fill=tint(colour, 0.35), color=colour, width=0.7)
    if letter:
        c.text(p, letter, size="footnotesize")


def lines(c, p, words, pos="center", colour="ink", size="", gap=0.42):
    """Some lines of words, one below the other, with their middle at p."""
    for k, t in enumerate(words):
        c.text((p[0], p[1] + gap * ((len(words) - 1) / 2 - k)), r"\strut " + t, pos=pos, color=colour, size=size)


def key(c, p, colour, words, r=0.13, size="footnotesize"):
    ball(c, p, colour, r)
    c.text((p[0] + r, p[1]), words, pos="right", size=size)


def tick_list(a, b, step):
    n = round((b - a) / step)
    return [a + k * step for k in range(n + 1)]


__all__ = ["BROMIDES", "CHLOROFORM_ACETONE", "CS2_ACETONE", "ELEVEN", "FIRST", "HENRY", "K_HENRY", "P_ACETONE", "P_CHLOROFORM",
           "R", "ROOT", "SECOND", "T", "WATER", "acetone", "ball", "chloroform", "excess", "henry", "key", "lines", "oxygen", "pl",
           "rows_39", "tick_list", "tint"]
