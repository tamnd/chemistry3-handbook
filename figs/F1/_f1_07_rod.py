"""Shared by the figures of F1, Section 7.6: the six readings of 1905 and the chain with two half-lives in minutes."""

import math
import os

from _f1_07 import middle, top

from chb.figlib import physics as ph

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_run = ph.read_table(os.path.join(ROOT, "data", "F1", "rutherford-1905", "extract", "short.csv"))
READINGS = [(float(t), float(y)) for t, y in zip(_run["t_min"], _run["share"])]
SLOW, FAST = 660, 55     # min, the half-lives of the book


def share(t, first, second):
    """The activity of B as a share of its top, for the two half-lives in minutes."""
    p, q = math.log(2) / first, math.log(2) / second
    if abs(p / q - 1) < 1e-6:
        return p * t * math.exp(1 - p * t)
    return middle(t, p, q) / middle(top(p, q), p, q)


def misfit(first, second):
    """The root of the mean square of the distances, in percent of the top."""
    return 100 * math.sqrt(sum((y - share(t, first, second)) ** 2 for t, y in READINGS) / len(READINGS))


assert [round(misfit(SLOW, h), 1) for h in (40, 50, 55, 56, 60, 70)] == [7.3, 2.6, 1.1, 1.1, 1.9, 4.8]
assert round(misfit(637.8, 60.54), 1) == 1.8 and min(range(40, 80), key=lambda h: misfit(SLOW, h)) == 56
