"""F3, Chapter 7, fig:rep-rounded-to-steps. The hundred results of Youden's rod in steps of 0.001 and rounded to 0.01 percent."""

import csv
import os
from collections import Counter
from decimal import ROUND_HALF_UP, Decimal

from _f3_07 import MEAN, READ, ROOT, SPREAD, deviation, mean, ruler

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

with open(os.path.join(ROOT, "data", "F3", "youden-sp672", "extract", "rod.csv")) as _file:
    ROD = [Decimal(row[k]) for row in csv.DictReader(_file) for k in ("first_percent", "second_percent")]
CUT = [x.quantize(Decimal("0.01"), ROUND_HALF_UP) for x in ROD]
A, B = [float(x) for x in ROD], [float(x) for x in CUT]
assert len(A) == 100 and Counter(B) == {0.06: 12, 0.07: 85, 0.08: 3}
assert round(mean(A), 4) == 0.0678 and round(mean(B), 4) == 0.0691
assert round(deviation(A), 4) == 0.0030 and round(deviation(B), 4) == 0.0038 and (mean(B) - mean(A)) / (deviation(A) / 10) > 4


@figure("f3-07-rounded-to-steps", size=(WIDE, 3.2), aspect="auto", panels=2, cols=1, kind="graph",
        alt="Two dot pictures over the same axis from 0.058 to 0.084 percent. Above, the results make a hill with its top between 0.067 "
            "and 0.069 and the mean at 0.0678. Below, they stand in three heaps, 12 at 0.06, 85 at 0.07 and 3 at 0.08, and the mean is at "
            "0.0691.")
def rounded_to_steps(cs):
    for c, values, colour, words in ((cs[0], A, READ, "steps of 0.001 percent"), (cs[1], B, SPREAD, "steps of 0.01 percent")):
        f = ph.Frame(c, (0.0575, 0.0845), (0, 21))
        ruler(c, f, [0.06, 0.065, 0.07, 0.075, 0.08], ["0.060", "0.065", "0.070", "0.075", "0.080"])
        for x, n in Counter(values).items():
            wide = 1 if values is A else 6                   # the heaps are drawn six dots wide, so that they fit into the picture
            for i in range(n):
                shift = 0 if wide == 1 else (i % wide - (min(n, wide) - 1) / 2) * 0.00042
                c.point(f(x + shift, 0.9 + (i // wide) * 1.05), color=colour, r=1.7)
        c.text(f(0.0575, 18.5), words, pos="right", gap=0, color=colour)
        m = mean(values)
        c.polygon([f(m, 17.4), f(m - 0.0004, 19.5), f(m + 0.0004, 19.5)], fill=MEAN, color=MEAN, width=0.5)
        c.text(f(0.0845, 18.5), f"mean {m:.4f}", pos="left", gap=0, color=MEAN)
