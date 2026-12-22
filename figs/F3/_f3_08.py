"""Shared by the figures of F3, Chapter 8: the colours, the fillings of the globe, the t of two groups, and drawing helpers.

The masses are those of data/F3/rayleigh-1894, the results of the rod those of data/F3/youden-sp672 (Table 6). Each number
that the text gives for them is checked here with an `assert`.
"""

import csv
import itertools
import math
import os

from chb.figlib import tint  # noqa: F401

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")

# The colours of the chapter. All have 4:1 or more on white.
AIR = "#4C7391"          # the first group: nitrogen from air, grey-blue
MADE = "#B3471B"         # the second group: nitrogen from compounds, red-brown
GAP = "#5B3E8C"          # the gap and its uncertainty, violet
OTHER = "#8A5A00"        # a third thing, brown


def rows(*path):
    with open(os.path.join(ROOT, "data", "F3", *path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def mean(v):
    return sum(v) / len(v)


def deviation(v):
    """The standard deviation, with N - 1."""
    m = mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))


def of_mean(v):
    return deviation(v) / math.sqrt(len(v))


def gap_of(a, b):
    """The gap mean(b) - mean(a), its uncertainty and t."""
    u = math.hypot(of_mean(a), of_mean(b))
    return mean(b) - mean(a), u, (mean(b) - mean(a)) / u


# ----------------------------------------------------------------------------------------- the globe of Lord Rayleigh, in g
WEIGHINGS = [(r["date"], r["from"], r["electrified"] == "yes", float(r["mass_g"])) for r in rows("rayleigh-1894", "extract", "weighings.csv")]
COMPOUNDS = [m for d, g, e, m in sorted(WEIGHINGS) if g != "air" and not e]
FROM_AIR = [m for d, g, e, m in sorted(WEIGHINGS) if g == "air" and not e and d > "1893"]
assert COMPOUNDS == [2.30143, 2.29890, 2.29816, 2.30182, 2.29869, 2.29940, 2.29849, 2.29889]
assert FROM_AIR == [2.31017, 2.30986, 2.31010, 2.31001, 2.31024, 2.31010, 2.31028]
M_MADE, M_AIR = mean(COMPOUNDS), mean(FROM_AIR)
assert (f"{M_MADE:.5f}", f"{M_AIR:.5f}") == ("2.29947", "2.31011")
assert (f"{deviation(COMPOUNDS):.5f}", f"{deviation(FROM_AIR):.5f}") == ("0.00138", "0.00014")
assert (f"{of_mean(COMPOUNDS):.5f}", f"{of_mean(FROM_AIR):.5f}") == ("0.00049", "0.00005")
GLOBE_GAP, GLOBE_U, GLOBE_T = gap_of(COMPOUNDS, FROM_AIR)
assert (f"{GLOBE_GAP:.4f}", f"{GLOBE_U:.5f}", f"{GLOBE_T:.0f}") == ("0.0106", "0.00049", "22")
assert f"{1000 * (max(COMPOUNDS) - min(COMPOUNDS)):.1f}" == "3.7" and 0.46 < 100 * GLOBE_GAP / M_MADE < 0.47
assert 9 < of_mean(COMPOUNDS) / of_mean(FROM_AIR) < 9.1 and 9.6 < deviation(COMPOUNDS) / deviation(FROM_AIR) < 9.7

# By the compound: the first four are from nitric oxide, the next two from nitrous oxide, the last two from ammonium nitrite.
_kinds = [g for d, g, e, m in sorted(WEIGHINGS) if g != "air" and not e]
assert _kinds == ["nitric oxide"] * 4 + ["nitrous oxide"] * 2 + ["ammonium nitrite"] * 2
FROM_NO, FROM_OTHERS = COMPOUNDS[:4], COMPOUNDS[4:]
assert (f"{1000 * deviation(FROM_NO):.1f}", f"{1000 * deviation(FROM_OTHERS):.1f}") == ("1.8", "0.4")
assert 3.2 < 100 * GLOBE_GAP / M_MADE * 28.013 / (31.998 - 28.013) < 3.3      # percent of oxygen that would make the gap


def deals(a, b):
    """The gap mean(second) - mean(first) for each way to put the labels on the readings, in the units of the readings.
    It works with whole numbers of 0.00001, so that no gap is large or small by rounding."""
    v = [round(1e5 * x) for x in a + b]
    n, m, total = len(a), len(b), sum(round(1e5 * x) for x in a + b)
    sums = (sum(c) for c in itertools.combinations(v, m))
    return [(s * n - (total - s) * m) / (n * m) / 1e5 for s in sums]


# ------------------------------------------------------------------------------------------------ the gaps inside the rod
_rod = rows("youden-sp672", "extract", "rod.csv")
EMPTY_T = []
for _b in range(5):
    for _r in ("first_percent", "second_percent"):
        _v = [round(1000 * float(x[_r])) for x in _rod[10 * _b:10 * _b + 10]]
        assert len({x["bar"] for x in _rod[10 * _b:10 * _b + 10]}) == 1
        EMPTY_T.append(abs(gap_of(_v[:5], _v[5:])[2]))
EMPTY_T.sort()
assert [f"{t:.1f}" for t in EMPTY_T] == ["0.2", "0.4", "0.5", "0.6", "0.6", "1.0", "1.7", "1.7", "2.0", "2.4"]
_first, _second = ([1000 * float(x[k]) for x in _rod] for k in ("first_percent", "second_percent"))
assert 3.2 < 100 * (mean(_first) - mean(_second)) / 67.76 < 3.3        # percent of the value: 7 times that of the globe
assert 6.9 < (mean(_first) - mean(_second)) / 67.76 / (GLOBE_GAP / M_MADE) < 7.1

# ------------------------------------------------------------------------------------ the argon behind the gap, as a share
N2, ARGON = 28.014, 39.95
SHARE = GLOBE_GAP / M_MADE * N2 / (ARGON - N2)
U_SHARE = SHARE * GLOBE_U / GLOBE_GAP
IN_AIR = 0.934 / (78.084 + 0.934)                                      # refs/noaa1976.yaml, Table 3
assert (f"{100 * SHARE:.2f}", f"{100 * U_SHARE:.2f}", f"{100 * IN_AIR:.2f}") == ("1.09", "0.05", "1.18")
assert f"{(IN_AIR - SHARE) / U_SHARE:.1f}" == "1.9"


# --------------------------------------------------------------------------------------------------------------- drawing
def globe(c, x, y, r, fill, tap=True):
    """A glass globe with a neck and a tap; (x, y) is the centre of the globe."""
    n = 0.12 * r
    c.path([(x - n, y + 0.95 * r), (x + n, y + 0.95 * r), (x + n, y + 1.6 * r), (x - n, y + 1.6 * r)], closed=True, width=0.7, fill="white")
    c.circle((x, y), r, width=1.1, fill=fill)
    if tap:
        c.segment((x - 0.28 * r, y + 1.28 * r), (x + 0.28 * r, y + 1.28 * r), width=2.0)
