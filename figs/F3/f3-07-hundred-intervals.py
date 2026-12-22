"""F3, Chapter 7, fig:rep-hundred-intervals. A hundred ranges "mean ± two standard uncertainties", each from two simulated readings."""

import math
import random

from _f3_07 import MEAN, READ, deviation, mean

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TOP = 3.6                                        # the picture ends here, in standard deviations of one reading
rng = random.Random("reporting-3")               # the first game with 30 misses, the number of an average game; the caption says so
RANGES = []
for _ in range(100):
    pair = [rng.gauss(0, 1), rng.gauss(0, 1)]
    RANGES.append((mean(pair), 2 * deviation(pair) / math.sqrt(2)))
MISSED = sum(abs(m) > w for m, w in RANGES)
assert MISSED == 30


@figure("f3-07-hundred-intervals", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A hundred upright bars side by side, of different lengths, around one horizontal line. "
            "30 of them do not reach the line and are drawn in red-brown. Most of these are short.")
def hundred_intervals(c):
    f = ph.Frame(c, (0, 101), (-TOP, TOP))
    c.path([f(0, 0), f(101, 0)], color="ink", width=0.8)
    for i, (m, w) in enumerate(RANGES, 1):
        miss = abs(m) > w
        lo, hi = max(m - w, -TOP), min(m + w, TOP)
        c.segment(tuple(f(i, lo)), tuple(f(i, hi)), color=MEAN if miss else READ, width=1.9 if miss else 1.0)
        c.point(f(i, m), color=MEAN if miss else READ, r=1.2)
    c.text(f(0, -TOP - 0.9), "a hundred chemists, one after the other", pos="right", gap=0)
    c.text(f(101, -TOP - 0.9), f"{MISSED} miss the true value", pos="left", gap=0, color=MEAN)
