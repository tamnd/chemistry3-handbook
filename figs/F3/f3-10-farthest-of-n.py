"""F3, Chapter 10, fig:odd-farthest-of-n. How far the farthest of N honest readings lies, for 5, 24 and 100 readings."""

import random

from _f3_10 import FAR, MID, READ, columns, farthest, limit, median, near

from chb.figlib import FULL, figure

SETS = 300
# The median of G for honest sets, from 400000 simulated sets of 5 and of 24 readings and 100000 of 100 readings.
EXACT = {5: 1.441, 24: 2.169, 100: 2.696}


def crowd(n):
    draw = random.Random(100 + n)
    return [farthest([draw.gauss(0, 1) for _ in range(n)]) for _ in range(SETS)]


CROWDS = {n: crowd(n) for n in EXACT}
PAST = {n: sum(g > limit(n) for g in v) for n, v in CROWDS.items()}
assert all(abs(median(CROWDS[n]) - m) < 0.06 for n, m in EXACT.items())
assert all(6 <= k <= 24 for k in PAST.values())           # 15 of 300 are expected, with a scatter of 3.8


@figure("f3-10-farthest-of-n", size=(FULL, 3.2), kind="graph", aspect="auto",
        alt="Three heaps of 300 dots each on one axis, the distance of the farthest reading in standard deviations. For sets of 5 the heap lies "
            "between 1.1 and 1.8 with its median at 1.4, for sets of 24 around 2.2, and for sets of 100 around 2.7. A short line in each "
            "row marks the limit, 1.72, 2.80 and 3.38, with few dots beyond it.")
def farthest_of_n(c):
    def x(v):
        return 3.7 * (v - 0.9)
    for row, n in enumerate(EXACT):
        y = 5.0 - 2.5 * row
        c.segment((x(0.9), y), (x(4.6), y), color="muted", width=0.5)
        cut = limit(n)
        for v, k in columns(CROWDS[n], 0.04):
            c.point((x(v), y + 0.07 + 0.085 * k), color=FAR if v > cut + 0.02 else READ, r=1.35)
        c.segment((x(cut), y - 0.1), (x(cut), y + 1.0), color=FAR, width=1.1)
        c.text((x(cut), y + 0.9), f"limit {cut:.2f}", pos="right", color=FAR, gap=4)
        m = EXACT[n]
        c.polygon([(x(m), y), (x(m) - 0.12, y - 0.24), (x(m) + 0.12, y - 0.24)], fill=MID, color=MID, width=0.4)
        c.text((x(3.75), y + 1.3), f"{n} readings in a set", pos="right", gap=0)
    for t in (1, 2, 3, 4):
        c.tick((x(t), 0))
        c.label((x(t), 0), str(t), pos="below", size="footnotesize", tick=True, gap=9)
    c.text((x(2.75), -0.95), "distance of the farthest reading from the mean, in units of $s$", pos="center", gap=0)
    c.text((x(EXACT[5]) - 0.25, 4.8), "median", pos="left", color=MID, gap=0)
    assert near(limit(5), 1.72, 2) and near(limit(100), 3.38, 2)
