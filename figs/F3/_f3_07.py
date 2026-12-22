"""Shared by the figures of F3, Chapter 7: the colours, the four weighings of Rayleigh, the factors of Student, and helpers.

The four masses are those of nitrogen from nitric oxide in data/F3/rayleigh-1894, in grams. Each number that the text gives
for them is checked here with an `assert`.
"""

import csv
import math
import os

from chb.figlib import tint

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")

# The colours of the chapter. All have 4:1 or more on white.
READ = "#4C7391"         # a reading, grey-blue
MEAN = "#B3471B"         # the mean and one standard uncertainty of it, red-brown
SPREAD = "#5B3E8C"       # the standard deviation of single readings, violet
RANGE = "#8A5A00"        # a range that is meant to hold 95 of 100, brown
GOOD = "#2F6B4F"         # what is right in a table or a rule, green


def mean(v):
    return sum(v) / len(v)


def deviation(v):
    """The standard deviation, with N - 1."""
    m = mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))


def inside(z):
    """The share of the bell below z standard deviations."""
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


with open(os.path.join(ROOT, "data", "F3", "rayleigh-1894", "extract", "weighings.csv")) as _file:
    FOUR = [float(row["mass_g"]) for row in csv.DictReader(_file) if row["from"] == "nitric oxide"]
assert FOUR == [2.30143, 2.29890, 2.29816, 2.30182]

# The factor for 95 cases in 100 against the degrees of freedom, from Table G.2 of the guide (jcgm2008).
T95 = {1: 12.71, 2: 4.30, 3: 3.18, 4: 2.78, 5: 2.57, 6: 2.45, 7: 2.36, 8: 2.31, 9: 2.26, 10: 2.23, 14: 2.14, 19: 2.09, 30: 2.04,
       100: 1.984}

M, S = mean(FOUR), deviation(FOUR)
U = S / 2                                       # the standard uncertainty of the mean of four
assert abs(M - 2.3000775) < 1e-9 and abs(S - 0.0018192) < 5e-8 and abs(U - 0.00090962) < 5e-9
assert f"{M:.4f}" == "2.3001" and f"{S:.4f}" == "0.0018" and f"{U:.4f}" == "0.0009" and f"{T95[3] * U:.4f}" == "0.0029"


def chance(k, m=M, u=U):
    """The chance that a value from the bell of width u at m is equal to m when both are rounded to k decimals."""
    d, r = 10 ** -k, round(m, k)
    return inside((r + d / 2 - m) / u) - inside((r - d / 2 - m) / u)


assert [round(100 * chance(k), 1) for k in (1, 2, 3, 4, 5)] == [100.0, 100.0, 41.6, 4.4, 0.4]


def grown(ratio):
    """The doubt after rounding to steps of d, in units of the doubt before; ratio is d/u."""
    return math.sqrt(1 + ratio ** 2 / 12)


def ruler(c, f, ticks, labels=None):
    """The horizontal axis of the frame f and no other, for a picture that has nothing to read upward."""
    y0 = f.yr[0]
    c.path([f(f.xr[0], y0), f(f.xr[1], y0)], color="ink", width=0.7)
    for i, t in enumerate(ticks):
        c.tick(f(t, y0), (0, 1))
        c.label(f(t, y0), labels[i] if labels else str(t), pos="below", size="footnotesize", gap=2.6, tick=True)


assert [round(grown(r), 4) for r in (0.1, 1, 10)] == [1.0004, 1.0408, 3.0551]

__all__ = ["FOUR", "GOOD", "MEAN", "RANGE", "READ", "SPREAD", "T95", "M", "S", "U", "chance", "deviation", "grown", "inside", "mean", "ruler", "tint"]
