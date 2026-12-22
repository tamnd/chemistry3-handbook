"""F3, Chapter 3, fig:sca-lab-halves. Each package cut into its first and its second 125 coins: the halves agree."""

import math
import os

from _f3_03 import COINS_S, MEAN, PACKAGES, READ, ROOT, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

# The means of the first and of the second 125 coins of each package, in grams: five parts of 25 coins each.
_t = ph.read_table(os.path.join(ROOT, "data", "F3", "euro-coins-2006", "extract", "parts.csv"))
_m = [float(m) for m in _t["mean_g"]]
HALVES = [(mean(_m[i:i + 5]), mean(_m[i + 5:i + 10])) for i in range(0, 80, 10)]
assert all(abs(mean(h) - p) < 0.0001 for h, p in zip(HALVES, PACKAGES, strict=True))
assert abs(HALVES[2][1] - HALVES[2][0] - 0.0109) < 0.00005
BAR = COINS_S / math.sqrt(125)
WITHIN = math.sqrt(sum((a - b) ** 2 for a, b in HALVES) / 16)
assert abs(BAR - 0.0031) < 0.00005 and abs(WITHIN - 0.0030) < 0.00005


@figure("f3-03-lab-halves", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="Two points for each of the eight packages: the mean of its first 125 coins and of its second 125 coins, with "
            "bars of 0.0031 grams. In seven packages the two points are nearly at one height. In package 3 the second is "
            "0.011 grams higher. The packages differ from each other much more than their halves do.")
def lab_halves(c):
    f = ph.Frame(c, (0.4, 8.6), (7.499, 7.537))
    yt = [7.50, 7.51, 7.52, 7.53]
    f.axes("", "", xticks=range(1, 9), yticks=yt, yticklabels=[f"{t:.2f}" for t in yt], grid=False, over=(0.1, 0.0005),
           yat=0.4)
    for k, (a, b) in enumerate(HALVES, 1):
        c.segment(f(k - 0.17, a), f(k + 0.17, b), color="muted", width=0.8)
    f.errorbars([k - 0.17 for k in range(1, 9)], [h[0] for h in HALVES], yerr=BAR, color=READ, r=2.2, cap=3)
    f.errorbars([k + 0.17 for k in range(1, 9)], [h[1] for h in HALVES], yerr=BAR, color=MEAN, r=2.2, cap=3)
    c.text(f(0.4, 7.5395), "mean mass of 125 coins in g", pos="right", gap=0)
    c.text(f(8.6, 7.4938), "number of the package", pos="left", gap=0)
    c.text(f(6.0, 7.5345), "first half", pos="right", color=READ)
    c.text(f(7.4, 7.5345), "second half", pos="right", color=MEAN)
