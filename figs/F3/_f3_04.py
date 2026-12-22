"""Shared by the figures of F3, Chapter 4: the colours, the two rounds of the rod, the four scales, and drawing helpers.

The results of the rod are those of data/F3/youden-sp672 (Youden 1984, Table 6), in thousandths of one percent of
magnesium. FIRST and SECOND are the two rounds, in the order of the table. The table does not say in which order the
50 spots of one round were analysed. Each number that the text gives for them is checked here with an `assert`.
"""

import csv
import math
import os
from datetime import date

from chb.figlib import physics as ph
from chb.figlib import tint

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")

# The colours of the chapter. All have 4:1 or more on white.
READ = "#4C7391"         # a reading, and the first round, grey-blue
MEAN = "#B3471B"         # the mean, and what a bias does, red-brown
SPREAD = "#5B3E8C"       # the standard deviation, violet
LATER = "#8A5A00"        # the second round, brown

_rod = ph.read_table(os.path.join(ROOT, "data", "F3", "youden-sp672", "extract", "rod.csv"))
BAR = [int(b) for b in _rod["bar"]]
FIRST = [round(1000 * v) for v in _rod["first_percent"]]
SECOND = [round(1000 * v) for v in _rod["second_percent"]]
DIFFERENCES = [a - b for a, b in zip(FIRST, SECOND, strict=True)]


def mean(v):
    return sum(v) / len(v)


def deviation(v):
    """The standard deviation, with N - 1."""
    m = mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))


assert len(FIRST) == len(SECOND) == 50
UP, DOWN, EQUAL = (sum(d < 0 for d in DIFFERENCES), sum(d > 0 for d in DIFFERENCES), DIFFERENCES.count(0))
assert (DOWN, UP, EQUAL) == (38, 8, 4)
assert abs(mean(FIRST) - 68.86) < 1e-9 and abs(mean(SECOND) - 66.66) < 1e-9
assert abs(deviation(FIRST) - 2.63) < 0.005 and abs(deviation(SECOND) - 3.03) < 0.005


def percent(k):
    """The label of k thousandths of one percent."""
    return f"{k / 1000:.3f}"


# The four scales of Section 4.1 with a standard mass of 100.0 g. The numbers are made up. SIDE is the place of each hole
# of the target across the line of the readings; it has no meaning in grams.
TRUE = 100.0
SCALES = {"A": [100.3, 99.7, 100.1, 100.3, 99.6], "B": [102.4, 101.8, 102.1, 101.6, 102.1],
          "C": [98.4, 101.5, 100.9, 99.0, 100.2], "D": [103.5, 100.9, 100.4, 102.2, 103.0]}
SIDE = {"A": [0.2, 0.25, -0.35, -0.2, -0.1], "B": [-0.1, 0.25, 0.4, -0.05, -0.4],
        "C": [0.6, 1.1, -1.4, -1.0, 0.7], "D": [0.5, 1.3, -0.7, -1.4, -0.3]}
for _k, (_m, _s) in {"A": (100.0, 0.3), "B": (102.0, 0.3), "C": (100.0, 1.3), "D": (102.0, 1.3)}.items():
    assert abs(mean(SCALES[_k]) - _m) < 1e-9 and abs(deviation(SCALES[_k]) - _s) < 0.05, _k


def rings(c, x, y, unit, k=0.82):
    """A target with its centre at (x, y). unit is the length of 1 g; the rings are 1 g apart."""
    for r in (4, 3, 2, 1):
        c.circle((x, y), r * unit, color="muted", width=0.5, fill=tint("muted", k) if r % 2 == 0 else "white")
    c.segment((x - 0.25 * unit, y), (x + 0.25 * unit, y), color="muted", width=0.5)
    c.segment((x, y - 0.25 * unit), (x, y + 0.25 * unit), color="muted", width=0.5)


def holes(c, name, x, y, unit, r=2.1):
    """The five readings of one scale as holes; (x, y) is the place of the true value."""
    for v, w in zip(SCALES[name], SIDE[name], strict=True):
        c.point((x + (v - TRUE) * unit, y + w * unit), color=READ, r=r)


def kitchen_scale(c, x, y, display, w=6.4, coin=False):
    """A flat kitchen scale with its foot at (x, y), the middle of its lower edge. Gives back the height of its pan (or
    of the card, when a coin lies under the card)."""
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2 - 0.3, y + 1.5), (x - w / 2 + 0.3, y + 1.5)], closed=True, width=1.0,
           fill=tint("muted", 0.8))
    c.path([(x - 1.75, y + 0.28), (x + 1.75, y + 0.28), (x + 1.75, y + 1.22), (x - 1.75, y + 1.22)], closed=True,
           width=0.6, fill="white")
    c.text((x, y + 0.75), display, pos="center")
    top = y + 1.75
    c.segment((x - w / 2 + 0.1, top), (x + w / 2 - 0.1, top), width=2.0)
    if not coin:
        return top + 0.06
    c.polygon([(x - 0.65, top + 0.08), (x + 0.65, top + 0.08), (x + 0.65, top + 0.32), (x - 0.65, top + 0.32)], fill=MEAN,
              color=MEAN, width=0.4)
    c.segment((x - w / 2 + 0.5, top + 0.42), (x + w / 2 - 0.5, top + 0.42), width=1.2)
    return top + 0.48


# The weighings of nitrogen of Lord Rayleigh, in g (data/F3/rayleigh-1894), without the four with electricity.
GAS = {}
with open(os.path.join(ROOT, "data", "F3", "rayleigh-1894", "extract", "weighings.csv"), newline="", encoding="utf-8") as _f:
    for _r in csv.DictReader(_f):
        if _r["electrified"] == "no":
            GAS.setdefault((_r["from"], _r["way"]), []).append(float(_r["mass_g"]))
assert sum(len(v) for v in GAS.values()) == 20


# The weighings of the globe by Lord Rayleigh in 1892, in g (data/F3/rayleigh-1892-globe): the day, counted from
# 24 September, and the weights on the side of the globe, for the full globe those corrected to 15 degrees.
EMPTY, FILLED = [], []
with open(os.path.join(ROOT, "data", "F3", "rayleigh-1892-globe", "extract", "globe.csv"), newline="", encoding="utf-8") as _f:
    for _r in csv.DictReader(_f):
        _day = (date.fromisoformat(_r["date"]) - date(1892, 9, 24)).days
        (EMPTY if _r["state"] == "empty" else FILLED).append((_day, float(_r["corrected_g"])))
assert (len(EMPTY), len(FILLED)) == (8, 7)


def air_in_globe(way):
    """The seven masses of air in g. way is "one", "before" or "both": the empty weighings that are used."""
    out = []
    for day, full in FILLED:
        before = [w for d, w in EMPTY if d < day]
        after = [w for d, w in EMPTY if d > day]
        if way == "one":
            empty = EMPTY[0][1]
        elif way == "before" or not after:
            empty = before[-1]
        else:
            empty = (before[-1] + after[0]) / 2
        out.append(empty - full)
    return out


for _w, _s in (("one", 0.81), ("before", 0.33), ("both", 0.16)):
    assert abs(1000 * deviation(air_in_globe(_w)) - _s) < 0.005, _w


# The acid of one apple juice in g/L, five results each (Section 4.5). The numbers are made up.
JUICE = {"morning": [6.41, 6.43, 6.42, 6.40, 6.44], "days": [6.36, 6.47, 6.42, 6.31, 6.49],
         "laboratories": [6.21, 6.48, 6.62, 6.35, 6.54]}
for _k, (_m, _s) in {"morning": (6.42, 0.016), "days": (6.41, 0.075), "laboratories": (6.44, 0.16)}.items():
    assert abs(mean(JUICE[_k]) - _m) < 1e-9 and abs(deviation(JUICE[_k]) - _s) < 0.0025, _k
