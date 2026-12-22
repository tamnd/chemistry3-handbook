"""F3, Chapter 3, fig:sca-lab-tens. The 2000 coins in the order of the list, as 80 means of 25 coins."""

import math
import os

from _f3_03 import COINS_S, MEAN, PACKAGES, READ, ROOT, deviation, mean, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

# The means of 25 coins each, in the order of the list, in grams.
_t = ph.read_table(os.path.join(ROOT, "data", "F3", "euro-coins-2006", "extract", "parts.csv"))
TENS = [[float(m) for k, m in zip(_t["package"], _t["mean_g"], strict=True) if k == n] for n in range(1, 9)]
assert all(abs(mean(t) - p) < 0.0001 for t, p in zip(TENS, PACKAGES, strict=True))
INSIDE = math.sqrt(mean([deviation(t) ** 2 for t in TENS]))
assert abs(INSIDE - 0.0109) < 0.00005 and abs(COINS_S / 5 - 0.0069) < 0.00005
assert sum(abs(v - p) <= COINS_S / 5 for t, p in zip(TENS, PACKAGES, strict=True) for v in t) == 38


@figure("f3-03-lab-tens", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Eighty dots from left to right, ten for each of the eight packages, from 7.49 to 7.55 grams. A level line in each "
            "package is its mean. The band around it is 0.0069 grams wide on each side. The lines jump from package to "
            "package, and inside the packages about half of the dots lie outside the band.")
def lab_tens(c):
    f = ph.Frame(c, (0, 80), (7.486, 7.557))
    yt = [7.49, 7.51, 7.53, 7.55]
    f.axes("", "", xticks=[], yticks=yt, yticklabels=[f"{t:.2f}" for t in yt], grid=False, over=(1, 0.001))
    d = COINS_S / 5
    for k, (t, p) in enumerate(zip(TENS, PACKAGES, strict=True)):
        a, b = 10 * k + 0.4, 10 * k + 9.6
        c.polygon([f(a, p - d), f(b, p - d), f(b, p + d), f(a, p + d)], color=None, fill=tint(MEAN, 0.8), layer=BACK)
        c.segment(f(a, p), f(b, p), color=MEAN, width=1.3)
        for i, v in enumerate(t):
            c.points([f(10 * k + 0.95 + 0.9 * i, v)], color=READ, r=1.9)
        c.text(f(10 * k + 5, 7.4825), str(k + 1), pos="center")
    c.text(f(0, 7.5612), "mean mass of 25 coins in g", pos="right", gap=0)
    c.text(f(80, 7.4765), "number of the package", pos="left", gap=0)
