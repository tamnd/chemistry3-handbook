"""F3, Chapter 3, fig:sca-problem-class-of-paper. 92 results of a school class for the thickness of one sheet."""

import csv
import math
import os
from collections import Counter

from _f3_03 import ROOT, bars, deviation, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

with open(os.path.join(ROOT, "data", "F3", "youden-sp672", "extract", "paper.csv"), encoding="utf-8") as _f:
    CLASS = [[float(r[f"trial_{k}_mm"]) for k in (1, 2, 3, 4)] for r in csv.DictReader(_f) if r["student"] != "U"]
ALL = [v for four in CLASS for v in four]
assert len(ALL) == 92 and abs(deviation(ALL) - 0.0038) < 0.00005 and abs(mean(ALL) - 0.0771) < 0.00005
assert abs(deviation([mean(four) for four in CLASS]) - 0.0032) < 0.00005
BINS = Counter(math.floor((v - 0.064) / 0.002 + 1e-6) for v in ALL)
assert sum(BINS.values()) == 92 and min(BINS) == 0


@figure("f3-03-problem-class-of-paper", size=(WIDE, 2.3), aspect="auto", kind="graph",
        alt="A histogram of the thickness of a sheet from 0.064 to 0.088 mm with bins of 0.002 mm. The bars have the "
            "heights 1, 0, 2, 8, 6, 14, 20, 24, 9, 6, 1 and 1. The highest is the bin from 0.078 to 0.080 mm.")
def class_of_paper(c):
    f = ph.Frame(c, (62, 90), (0, 26))
    ticks = [64, 68, 72, 76, 80, 84, 88]
    f.axes("", "", xticks=ticks, xticklabels=[f"{t / 1000:.3f}" for t in ticks], yticks=[0, 10, 20], grid=False,
           over=(0.4, 0.5))
    bars(f, {64 + 2 * k: n for k, n in BINS.items()}, width=2, first=64)
    c.text(f(62.6, 28.3), "how many", pos="right", gap=0)
    c.text(f(90, -6), "thickness of one sheet, in mm", pos="left", gap=0)
    assert [BINS[k] for k in range(12)] == [1, 0, 2, 8, 6, 14, 20, 24, 9, 6, 1, 1]
