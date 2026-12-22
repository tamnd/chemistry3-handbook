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


def trial(path, sample):
    """{laboratory: [results]} for one sample, in the order of the table, without empty cells and results like <0.010."""
    out = {}
    with open(os.path.join(ROOT, path), newline="", encoding="utf-8") as fh:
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
IODINE = trial("data/F3/nist-iodine-2016/extract/iodine.csv", "tablets")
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
CADMIUM = trial("data/F3/nist-cadmium-2020/extract/cadmium.csv", "chocolate")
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


# ------------------------------------------------------------------------------------------ the rule of Horwitz, and four trials
def horwitz(fraction):
    """The scatter between laboratories in percent, 2^(1 - 0.5 log C)."""
    return 2.0 ** (1 - 0.5 * math.log10(fraction))


assert [round(horwitz(x)) for x in (1, 1e-2, 1e-6, 1e-9)] == [2, 4, 16, 45] and round(horwitz(7e-8)) == 24 and near(horwitz(130e-6), 7.7, 1)


def percent(t):
    """(mass fraction, s_R in percent of the mean of the means) of a trial in mg/kg."""
    m = mean(mean(v) for v in t.values())
    return m * 1e-6, 100 * split(t)[3] / m


CAT = without(trial("data/F3/nist-iodine-2016/extract/iodine.csv", "cat-food"), "L137", "L179")
PEANUT = without(trial("data/F3/nist-cadmium-2020/extract/cadmium.csv", "peanut-butter"), "D019")
TRIALS = {"iodine, tablets": percent(EIGHT), "iodine, cat food": percent(CAT), "cadmium, chocolate": percent(TWENTY), "cadmium, peanut butter": percent(PEANUT)}
assert near(TRIALS["cadmium, chocolate"][1], 8.0, 1) and round(TRIALS["iodine, tablets"][1]) == 11 and round(percent(NINE)[1]) == 21

# ------------------------------------------------------------------------------------------ six institutes and PCB 28
# NIST TN 1900, Exhibit 13, page 44: (institute, value, standard uncertainty) in micrograms per kilogram.
PCB = [("IRMM", 34.30, 1.03), ("KRISS", 32.90, 0.69), ("NARL", 34.53, 0.83), ("NIST", 32.42, 0.29), ("NMIJ", 31.90, 0.40), ("NRC", 35.80, 0.38)]


def join(values, extra=0.0):
    """(weighted mean, its uncertainty, chi squared, shares) for (name, x, u) with a common extra scatter."""
    w = [1 / (u * u + extra * extra) for _, _, u in values]
    m = sum(a * x for a, (_, x, _) in zip(w, values, strict=True)) / sum(w)
    return m, sum(w) ** -0.5, sum(a * (x - m) ** 2 for a, (_, x, _) in zip(w, values, strict=True)), [a / sum(w) for a in w]


assert near(join(PCB)[0], 33.30, 2) and near(join(PCB)[1], 0.18, 2) and round(join(PCB)[2]) == 68 and near(math.sqrt(join(PCB)[2] / 5), 3.7, 1)
assert near(join(PCB, 1.4)[0], 33.6, 1) and near(join(PCB, 1.4)[1], 0.6, 1) and round(join(PCB, 1.4)[2]) == 5
assert round(100 * join(PCB)[3][3]) == 40 and round(100 * join(PCB, 1.4)[3][3]) == 19

# ------------------------------------------------------------------------------------------ the scores
SIGMA = 10
SCORES = {k: (mean(v) - NIST) / SIGMA for k, v in IODINE.items()}
assert near(SCORES["L137"], 7.3, 1) and near(SCORES["L139"], -2.8, 1) and near(SCORES["L103"], -2.6, 1)
assert sum(abs(z) < 2 for z in SCORES.values()) == 8


def two_decimals(x):
    """x rounded to two decimals, halves up, as a person does it."""
    return math.floor(100 * x + 0.5 + 1e-9) / 100


# The table of the data lab, in units of 0.0001 mg/kg: s_r, s_L, s_R, mean, median.
CHOICES = {"without D019": TWENTY, "all 21": CADMIUM, "without the 0.00": {**CADMIUM, "D019": [0.06, 0.06]}}


def row(t):
    r, _, between, both = split(t)
    m = [mean(v) for v in t.values()]
    return [round(1e4 * v) for v in (r, between, both, mean(m), median(m))]


assert [row(t) for t in CHOICES.values()] == [[32, 47, 56, 704, 703], [82, 67, 106, 690, 701], [31, 51, 60, 700, 701]]
ROUNDED = {k: [two_decimals(x) for x in v] for k, v in TWENTY.items()}
assert row(ROUNDED)[:2] == [41, 44] and sum(len(v) == 3 and len(set(v)) == 1 for v in ROUNDED.values()) == 10
assert near(math.sqrt(variance([mean(v) for v in TWENTY.values()]) / 20), 0.0011, 4)


__all__ = ["BOTH", "CADMIUM", "CHOICES", "EIGHT", "E_BOTH", "E_IN", "E_OUT", "IN", "IODINE", "KNOWN", "LIMIT_BOTH", "LIMIT_IN", "NINE", "NIST",
           "NIST_U95", "OUT", "PCB", "SCORES", "SIGMA", "S_BOTH", "S_IN", "S_OUT", "TRIALS", "TWENTY", "bottle", "horwitz", "house", "join",
           "mean", "median", "near", "ordered", "percent", "ph", "row", "six", "split", "stdev", "tint", "without"]
