"""F3, Chapter 10, fig:odd-three-middles. Mean, median and the mean without the far value, each with its standard uncertainty."""

import math
import random

from _f3_10 import FAR, FLOUR, MID, ONE_OUT, READ, mad, mean, median, near, stdev

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

# The median of 24 honest readings scatters 1.22 times as much as their mean: 20000 simulated sets, 1.22 +- 0.01.
_draw = random.Random(10)
_sets = [[_draw.gauss(0, 1) for _ in range(24)] for _ in range(20000)]
COST = stdev([median(s) for s in _sets]) * math.sqrt(24)
assert abs(COST - 1.22) < 0.02
ROWS = [("mean of all 24", mean(FLOUR), stdev(FLOUR) / math.sqrt(24), FAR, "4.28 \\pm 1.08"),
        ("median of all 24", median(FLOUR), 1.22 * 1.4826 * mad(FLOUR) / math.sqrt(24), MID, "3.39 \\pm 0.13"),
        ("mean without 28.95", mean(ONE_OUT), stdev(ONE_OUT) / math.sqrt(23), READ, "3.21 \\pm 0.14")]
assert near(ROWS[0][2], 1.08, 2) and near(ROWS[1][2], 0.13, 2) and near(ROWS[2][2], 0.14, 2)


@figure("f3-10-three-middles", size=(WIDE, 1.8), kind="graph",
        alt="Three points with bars on an axis from 2.5 to 6 micrograms per gram. The mean of all 24 is 4.28 with a bar of 1.08 to each side. "
            "The median is 3.39 with 0.13, and the mean without 28.95 is 3.21 with 0.14. The last two bars overlap.")
def three_middles(c):
    f = ph.Frame(c, (2.5, 6), (0, 3), box=(0, 0, 6.6, 2.7))
    c.segment(f(2.5, 0), f(6, 0), width=0.6)
    for t in (3, 4, 5, 6):
        c.tick(f(t, 0))
        c.label(f(t, 0), str(t), pos="below", size="footnotesize", tick=True, gap=3)
    c.text(f(4.25, 0), "copper, µg/g", pos="below", gap=16)
    for k, (name, value, u, color, words) in enumerate(ROWS):
        y = 2.5 - k
        f.errorbars([value], [y], xerr=u, color=color, r=2.6, cap=6)
        c.text(f(2.5, y), name, pos="left", gap=8)
        c.label(f(value + u, y), f"${words}$", pos="right", gap=6, color=color)
