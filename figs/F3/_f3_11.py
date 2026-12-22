"""Shared by the figures of F3, Chapter 11: the colours, the two trials of NIST, the split of a trial, and drawing helpers.

The trials are those of data/F3/nist-iodine-2016 (iodine in tablets, NIST IR 8154, Table 2) and data/F3/nist-cadmium-2020
(cadmium in chocolate, NIST IR 8308, Table 2-2). Each number that the text gives for them is checked here with an `assert`.
"""

import csv
import math
import os
from statistics import mean, median, stdev, variance

from chb.figlib import physics as ph
from chb.figlib import tint

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")

# The colours of the chapter. All have 4:1 or more on white.
IN = "#4C7391"           # results, and the scatter inside one laboratory, grey-blue
OUT = "#B3471B"          # the scatter between laboratories, and L137, red-brown
BOTH = "#5B3E8C"         # the two together, violet
KNOWN = "#2F7050"        # a value that is known from elsewhere, green

NIST, NIST_U95 = 130.9, 6.5              # certified, NIST IR 8154, page 6; the range is for 95 percent


def near(value, printed, digits):
    """True if the value rounds to the printed number with so many digits after the point."""
    return abs(value - printed) <= 0.5000001 * 10.0 ** -digits


def trial(folder, name, sample):
    """{laboratory: [results]} for one sample, in the order of the table, without empty cells and results like <0.010."""
    out = {}
    with open(os.path.join(ROOT, "data", "F3", folder, "extract", name), newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            v = [float(r[k]) for k in ("a_mg_per_kg", "b_mg_per_kg", "c_mg_per_kg") if r[k] != "nan" and "<" not in r[k]]
            if r["sample"] == sample and v:
                out[r["laboratory"]] = v
    return out


def split(t):
    """(s_r, s_means, s_L, s_R) of a trial. The squares inside are pooled; for N the mean number of results is taken."""
    v = [x for x in t.values() if len(x) > 1]
    total = sum(len(x) for x in v)
    inside = sum(sum((a - mean(x)) ** 2 for a in x) for x in v) / (total - len(v))
    means = variance([mean(x) for x in v])
    between = means - inside * len(v) / total
    return math.sqrt(inside), math.sqrt(means), math.copysign(math.sqrt(abs(between)), between), math.sqrt(max(between, 0) + inside)


def without(t, *names):
    return {k: v for k, v in t.items() if k not in names}


def ordered(t):
    """The laboratories in the order of their means."""
    return sorted(t.items(), key=lambda kv: mean(kv[1]))


# ------------------------------------------------------------------------------------------ iodine in the tablets
IODINE = trial("nist-iodine-2016", "iodine.csv", "tablets")
NINE = {k: v for k, v in IODINE.items() if len(v) == 3}
assert len(IODINE) == 11 and sum(map(len, IODINE.values())) == 30 and len(NINE) == 9
assert set(IODINE) - set(NINE) == {"L103", "L152"}
assert min(mean(v) for v in IODINE.values()) > 103 and near(mean(IODINE["L137"]), 204.3, 1)
assert [round(variance(v), 1) for v in NINE.values()] == [37, 3, 1, 114.3, 6.3, 60.3, 139, 7, 5.3]
assert near(sum(variance(v) for v in NINE.values()), 373.3, 1)
S_IN, S_MEANS, S_OUT, S_BOTH = split(NINE)
assert [round(x, 1) for x in (S_IN, S_MEANS, S_OUT, S_BOTH)] == [6.4, 27.9, 27.6, 28.4] and near(S_OUT ** 2, 762, 0)
EIGHT = without(NINE, "L137")
E_IN, _, E_OUT, E_BOTH = split(EIGHT)
assert [round(x, 1) for x in (E_IN, E_OUT, E_BOTH)] == [6.8, 12.9, 14.6]
assert near(math.sqrt(E_OUT ** 2 + E_IN ** 2 / 3), 13.5, 1) and round(E_IN / E_BOTH, 2) in (0.46, 0.47)
LIMIT_IN, LIMIT_BOTH = 2.8 * E_IN, 2.8 * E_BOTH
assert (round(LIMIT_IN), round(LIMIT_BOTH)) == (19, 41)
assert sum(abs(v[i] - v[j]) > LIMIT_IN for v in EIGHT.values() for i, j in ((0, 1), (0, 2), (1, 2))) == 2

# ------------------------------------------------------------------------------------------ cadmium in the chocolate
CADMIUM = trial("nist-cadmium-2020", "cadmium.csv", "chocolate")
TWENTY = without(CADMIUM, "D019")
assert len(CADMIUM) == 21 and near(mean(mean(v) for v in TWENTY.values()), 0.0704, 4)
assert [round(1000 * x, 1) for x in split(TWENTY)] == [3.2, 5.0, 4.7, 5.6]


# ------------------------------------------------------------------------------------------ six simulated laboratories
# Fixed random numbers from bells of the width 1: the error of each laboratory, and its three errors of the repeats.
HOUSE = [1.5, -0.6, -1.6, -0.1, -0.3, 1.1]
REPEAT = [[0.2, -0.3, 1.0], [-2.3, 0.8, 0.8], [0.3, 1.6, -0.9], [-0.3, 0.0, 1.0], [-0.8, -0.5, -1.1], [-0.7, -0.7, -1.6]]


def six(inside, between, middle=100):
    """The results of the six laboratories for the two scatters."""
    return [[middle + between * h + inside * e for e in three] for h, three in zip(HOUSE, REPEAT, strict=True)]


def house(c, x, y, w, h, color="ink", fill="white", width=0.9):
    """A small house with its foot at the middle (x, y): walls and a roof."""
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.62 * h), (x, y + h), (x - w / 2, y + 0.62 * h)], closed=True, width=width,
           color=color, fill=fill)


def bottle(c, x, y, w, h, fill, label="", size="footnotesize"):
    """A bottle with a cap, its foot at the middle (x, y). fill is the colour of the powder in it."""
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.72 * h), (x + 0.27 * w, y + 0.84 * h), (x - 0.27 * w, y + 0.84 * h),
            (x - w / 2, y + 0.72 * h)], closed=True, width=0.9, fill="white")
    c.polygon([(x - 0.45 * w, y + 0.03 * h), (x + 0.45 * w, y + 0.03 * h), (x + 0.45 * w, y + 0.55 * h), (x - 0.45 * w, y + 0.6 * h)], fill=fill,
              color=fill, width=0.2)
    c.polygon([(x - 0.33 * w, y + 0.84 * h), (x + 0.33 * w, y + 0.84 * h), (x + 0.33 * w, y + h), (x - 0.33 * w, y + h)], fill=tint("ink", 0.55),
              color=tint("ink", 0.3), width=0.6)
    if label:
        c.text((x, y + 0.3 * h), label, pos="center", size=size)


__all__ = ["BOTH", "CADMIUM", "EIGHT", "E_BOTH", "E_IN", "E_OUT", "IN", "IODINE", "KNOWN", "LIMIT_BOTH", "LIMIT_IN", "NINE", "NIST", "NIST_U95", "OUT",
           "S_BOTH", "S_IN", "S_OUT", "TWENTY", "bottle", "house", "mean", "median", "near", "ordered", "ph", "six", "split", "stdev", "tint",
           "without"]
