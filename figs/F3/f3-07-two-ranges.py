"""F3, Chapter 7, fig:rep-two-ranges. The hundred results of Youden's rod, the range for the mean and the range for one more result."""

import csv
import math
import os
from collections import Counter

from _f3_07 import MEAN, READ, ROOT, SPREAD, T95, deviation, mean, ruler

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

with open(os.path.join(ROOT, "data", "F3", "youden-sp672", "extract", "rod.csv")) as _file:
    ROD = [float(row[k]) for row in csv.DictReader(_file) for k in ("first_percent", "second_percent")]
M, S = mean(ROD), deviation(ROD)
A = T95[100] * S / 10                            # for the mean of the hundred; 99 and 100 free distances give the same factor here
B = T95[100] * S * math.sqrt(1 + 1 / 100)        # for one more result
assert (f"{M - A:.4f}", f"{M + A:.4f}", f"{M - B:.4f}", f"{M + B:.4f}") == ("0.0672", "0.0684", "0.0617", "0.0738")
assert sum(abs(x - M) <= A for x in ROD) == 15 and sum(abs(x - M) <= B for x in ROD) == 97


@figure("f3-07-two-ranges", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="A hill of a hundred dots over an axis of magnesium in percent, from 0.060 to 0.080. Above it are two horizontal bars around the mean 0.0678. The "
            "short one, for the mean, covers one column of 15 dots. The long one, for one more result, covers nearly the whole hill.")
def two_ranges(c):
    f = ph.Frame(c, (0.0575, 0.0845), (0, 25))
    ruler(c, f, [0.06, 0.065, 0.07, 0.075, 0.08], ["0.060", "0.065", "0.070", "0.075", "0.080"])
    c.text(f(0.0845, -4.6), "magnesium in percent", pos="left", gap=0, size="footnotesize")
    for x, n in Counter(ROD).items():
        for i in range(n):
            c.point(f(x, 0.9 + i * 1.05), color=MEAN if abs(x - M) <= A else READ, r=1.7)
    for y, w, colour, words in ((19.5, A, MEAN, "for the mean: 15 results inside"), (23, B, SPREAD, "for one more: 97 inside")):
        c.segment(tuple(f(M - w, y)), tuple(f(M + w, y)), color=colour, width=2.2)
        c.point(f(M, y), color=colour, r=2.2)
        c.text(f(M + w + 0.0006, y), words, pos="right", gap=0, color=colour)
