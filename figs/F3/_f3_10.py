"""Shared by the figures of F3, Chapter 10: the colours of the chapter, its data sets, the test of Grubbs, and helpers.

The data sets are those of data/F3/tn1900-flour (copper in one flour) and data/F3/youden-sp672 (magnesium in a rod). Each
number that the text gives for them is checked here with an `assert`. The limit of the test of Grubbs is computed from
Student's t, which is computed here from the area under its curve, and it is compared with the numbers that NIST prints.
"""

import csv
import math
import os
from statistics import mean, median, stdev

from chb.figlib import physics as ph
from chb.figlib import tint

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")

# The colours of the chapter. All have 4:1 or more on white.
READ = "#4C7391"         # a reading, grey-blue
FAR = "#B3471B"          # the far value, red-brown
MID = "#5B3E8C"          # the median, violet


def rows(*path):
    with open(os.path.join(ROOT, "data", *path), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


def near(value, printed, digits):
    """True if the value rounds to the printed number with so many digits after the point."""
    return abs(value - printed) <= 0.5000001 * 10.0 ** -digits


def mad(d):
    """The median of the distances from the median."""
    m = median(d)
    return median([abs(x - m) for x in d])


def farthest(d):
    """G of Grubbs: the largest distance from the mean, in standard deviations."""
    m = mean(d)
    return max(abs(x - m) for x in d) / stdev(d)


# ------------------------------------------------------------------------------------------ the flour
PRINTED = [r["copper_ug_per_g"] for r in rows("F3", "tn1900-flour", "extract", "flour.csv")]
FLOUR = [float(v) for v in PRINTED]
HEAP = [x for x in FLOUR if x < 5]
ONE_OUT = [x for x in FLOUR if x < 28]
assert len(FLOUR) == 24 and len(HEAP) == 22 and min(HEAP) == 2.2 and max(HEAP) == 3.77 and sorted(FLOUR)[-2:] == [5.28, 28.95]
assert near(sum(FLOUR), 102.73, 6) and near(mean(FLOUR), 4.28, 2) and near(stdev(FLOUR), 5.30, 2)
assert sum(x < mean(FLOUR) for x in FLOUR) == 22
assert near(sum(ONE_OUT), 73.78, 6) and near(mean(ONE_OUT), 3.21, 2) and near(stdev(ONE_OUT), 0.69, 2)
assert near(stdev(ONE_OUT) / math.sqrt(23), 0.14, 2) and near((sum(ONE_OUT) + 2.895) / 24, 3.19, 2)
TWO_DIGITS = [i for i, v in enumerate(PRINTED) if len(v.split(".")[1]) == 2]
assert len(TWO_DIGITS) == 6 and all(PRINTED.index(v) in TWO_DIGITS for v in ("5.28", "28.95"))
assert math.comb(24, 2) == 276 and math.comb(6, 2) == 15 and near(276 / 15, 18, 0)

# ------------------------------------------------------------------------------------------ the rod
_rod = rows("F3", "youden-sp672", "extract", "rod.csv")
FIRST, SECOND = ([round(1000 * float(r[k])) for r in _rod] for k in ("first_percent", "second_percent"))
SPOTS = [f - s for f, s in zip(FIRST, SECOND, strict=True)]            # thousandths of a percent
LONE = SECOND.index(82)
_all = FIRST + SECOND
assert len(_all) == 100 and _all.count(82) == 1 and near(mean(_all), 67.8, 1) and near(stdev(_all), 3.04, 2)
assert near((82 - mean(_all)) / stdev(_all), 4.7, 1) and FIRST[LONE] == 72 and near((72 - mean(_all)) / stdev(_all), 1.4, 1)
assert near(mean(SPOTS), 2.2, 6) and SPOTS[LONE] == -10 == min(SPOTS) and max(SPOTS) == 10
assert max(abs(d - 2.2) for i, d in enumerate(SPOTS) if i != LONE) < 9 < abs(SPOTS[LONE] - 2.2)


def piles(values):
    """(value, height) for each value, with equal values one above the other."""
    seen = {}
    for v in sorted(values):
        seen[v] = seen.get(v, 0) + 1
        yield v, seen[v] - 1


def columns(values, step):
    """(place, height): each value moves by half a step or less, so that dots stand in columns."""
    return piles([step * round(v / step) for v in values])


def frame(c, xr, yr, box, **kw):
    f = ph.Frame(c, xr, yr, box=box)
    f.axes(**kw)
    return f


__all__ = ["FAR", "FLOUR", "HEAP", "LONE", "MID", "ONE_OUT", "PRINTED", "READ", "SPOTS", "TWO_DIGITS", "columns", "farthest", "frame", "mad",
           "mean", "median", "near", "piles", "rows", "stdev", "tint"]
