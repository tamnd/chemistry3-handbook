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


# ------------------------------------------------------------------------------------------- Student's curve and the F curve
def _share(a, b, x):
    """The incomplete beta function, by its continued fraction."""
    if x <= 0 or x >= 1:
        return float(x > 0)
    if x > (a + 1) / (a + b + 2):
        return 1 - _share(b, a, 1 - x)
    front = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x)) / a
    c, d = 1.0, 1 / (1 - (a + b) * x / (a + 1))
    h = d
    for m in range(1, 400):
        for k in (m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m)), -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))):
            d = 1 / (1 + k * d)
            c = 1 + k / c
            h *= c * d
    return front * h


def p_of_t(t, nu):
    """The chance of a ratio beyond t, to either side, with nu degrees of freedom."""
    return _share(nu / 2, 0.5, nu / (nu + t * t))


def p_of_f(f, top, below):
    """The chance of a ratio of two squares above f."""
    return _share(below / 2, top / 2, below / (below + top * f))


def limit_of_t(p, nu):
    """The t that has the chance p."""
    low, high = 0.0, 1e4
    for _ in range(80):
        middle = (low + high) / 2
        low, high = (middle, high) if p_of_t(middle, nu) > p else (low, middle)
    return low


# The tables of the NIST/SEMATECH e-Handbook (refs/nistttable.yaml, refs/nistftable.yaml).
for _nu, _row in ((3, "2.353 3.182 4.541 5.841 10.215"), (9, "1.833 2.262 2.821 3.250 4.297"), (18, "1.734 2.101 2.552 2.878 3.610")):
    assert " ".join(f"{limit_of_t(p, _nu):.3f}" for p in (0.10, 0.05, 0.02, 0.01, 0.002)) == _row
assert abs(p_of_f(8.260, 7, 6) - 0.01) < 1e-5 and abs(p_of_f(4.207, 7, 6) - 0.05) < 1e-4 and abs(p_of_t(3.250, 9) - 0.01) < 1e-5


def freedom(a, b):
    """The degrees of freedom of Welch and Satterthwaite."""
    x, y = of_mean(a) ** 2, of_mean(b) ** 2
    return (x + y) ** 2 / (x * x / (len(a) - 1) + y * y / (len(b) - 1))


assert f"{freedom(COMPOUNDS, FROM_AIR):.1f}" == "7.2" and p_of_t(GLOBE_T, freedom(COMPOUNDS, FROM_AIR)) < 1.2e-7


# ----------------------------------------------------------------------------------- the ten patients of Student, in hours
_sleep = rows("student-1908", "extract", "sleep.csv")
DRUG_1, DRUG_2 = ([float(r[k]) for r in _sleep] for k in ("dextro_h", "laevo_h"))
SLEEP = [round(b - a, 1) for a, b in zip(DRUG_1, DRUG_2)]
assert SLEEP == [float(r["difference_h"]) for r in _sleep] and len(SLEEP) == 10
assert (f"{mean(SLEEP):.2f}", f"{deviation(SLEEP):.2f}", f"{of_mean(SLEEP):.2f}", f"{mean(SLEEP) / of_mean(SLEEP):.2f}") == ("1.58", "1.23", "0.39", "4.06")
assert (f"{mean(DRUG_1):.2f}", f"{mean(DRUG_2):.2f}", f"{deviation(DRUG_1):.2f}", f"{deviation(DRUG_2):.2f}") == ("0.75", "2.33", "1.79", "2.00")
PAIR_RANGE = [mean(SLEEP) + k * limit_of_t(0.05, 9) * of_mean(SLEEP) for k in (-1, 1)]
LIST_RANGE = [mean(SLEEP) + k * limit_of_t(0.05, freedom(DRUG_1, DRUG_2)) * gap_of(DRUG_1, DRUG_2)[1] for k in (-1, 1)]
assert [f"{v:.1f}" for v in PAIR_RANGE] == ["0.7", "2.5"] and [f"{v:.1f}" for v in LIST_RANGE] == ["-0.2", "3.4"]
assert f"{p_of_t(mean(SLEEP) / of_mean(SLEEP), 9):.4f}" == "0.0028" and f"{freedom(DRUG_1, DRUG_2):.1f}" == "17.8"
assert f"{p_of_t(gap_of(DRUG_1, DRUG_2)[2], freedom(DRUG_1, DRUG_2)):.2f}" == "0.08"


# --------------------------------------------------------------------------------------------------------------- drawing
def globe(c, x, y, r, fill, tap=True):
    """A glass globe with a neck and a tap; (x, y) is the centre of the globe."""
    n = 0.12 * r
    c.path([(x - n, y + 0.95 * r), (x + n, y + 0.95 * r), (x + n, y + 1.6 * r), (x - n, y + 1.6 * r)], closed=True, width=0.7, fill="white")
    c.circle((x, y), r, width=1.1, fill=fill)
    if tap:
        c.segment((x - 0.28 * r, y + 1.28 * r), (x + 0.28 * r, y + 1.28 * r), width=2.0)
