"""Shared by the figures of the data lab of F1, Chapter 6: a pressure from two columns of densities.

The two columns are water at 1 bar and water at 25 °C (data/F1/nist-water, from nistfluid2026). The third table, water in a closed volume,
is only the judge. Every number that the lab prints is checked here.
"""

import csv
import os

from _f1_06 import CLOSED, ROOT


def column(name):
    with open(os.path.join(ROOT, "data", "F1", "nist-water", "extract", name + ".csv"), encoding="utf-8") as f:
        return {int(float(a)): float(b) for a, b in list(csv.reader(f))[1:]}


WARM, PRESS = column("density-1bar"), column("density-25C")
TS = tuple(range(25, 70, 5))


def share(a, b):
    """The change from a to b as a share of their mean."""
    return abs(b - a) / ((a + b) / 2)


KAPPAS = {p + 5: share(PRESS[p], PRESS[p + 10]) / 10 for p in range(1, 100, 10)}      # per bar, at the middle of each step
K0, K9 = KAPPAS[6], KAPPAS[96]
FALL = (K0 - K9) / 90                                                                # per bar, for each bar
assert (round(1e5 * K0, 2), round(1e5 * K9, 2), round(1e8 * FALL, 2)) == (4.52, 4.41, 1.17)

GROW = [share(WARM[t], WARM[t + 5]) for t in TS[:-1]]
assert [round(1e3 * g, 2) for g in GROW] == [1.40, 1.62, 1.83, 2.02, 2.20, 2.37, 2.54, 2.69] and round(1e3 * sum(GROW), 2) == 16.68

FIRST, SECOND = [1.0], [1.0]                                                         # bar, at the temperatures TS
for g in GROW:
    FIRST.append(FIRST[-1] + g / K0)
    mean = SECOND[-1] + g / K0 / 2
    SECOND.append(SECOND[-1] + g / (K0 - FALL * (mean - 6)))
assert [round(p) for p in FIRST] == [1, 32, 68, 108, 153, 202, 254, 311, 370]
assert [round(p) for p in SECOND] == [1, 32, 68, 110, 156, 207, 263, 323, 389]
assert [round(CLOSED[t]) for t in TS] == [1, 32, 70, 112, 160, 212, 269, 330, 394]
# The same end in one step, as the text does it: the compressibility at the mean pressure of 190 bar.
assert round(1e5 * (K0 - FALL * (190 - 6)), 2) == 4.30 and round(1 + sum(GROW) / (K0 - FALL * 184)) == 389
