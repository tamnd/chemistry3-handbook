"""F2, Chapter 10, fig:mel-more-ways. In how many ways can the strangers stand on ten places? A count, for 0 to 5 strangers."""

import math

from _f2_10 import MELT, STRANGER, tint

from chb.figlib import WIDE, figure

WAYS = [math.comb(10, n) for n in range(5)]
assert WAYS == [1, 10, 45, 120, 210]


@figure("f2-10-more-ways-in-the-melt", size=(WIDE, 2.7), kind="graph",
        alt="Bars for the number of ways to place strangers on ten places. No stranger: 1 way. One stranger: 10 ways. Two: 45. Three: 120. Four: 210. Under each bar stands a "
            "row of ten circles with that number of them in another colour.")
def more_ways(c):
    c.view(-0.2, 16.2, -2.0, 7.0)
    for n, w in enumerate(WAYS):
        x, h = 1.6 + 3.2 * n, 6.0 * w / 210
        c.polygon([(x - 0.8, 0), (x + 0.8, 0), (x + 0.8, h), (x - 0.8, h)], fill=tint(STRANGER, 0.45) if n else tint(MELT, 0.5), color=STRANGER if n else MELT, width=0.8)
        c.text((x, h), str(w), pos="above", gap=3)
        for i in range(10):
            on = i in {1: (6,), 2: (2, 7), 3: (0, 4, 8), 4: (1, 3, 6, 9)}.get(n, ())
            c.circle((x - 1.08 + 0.54 * (i % 5), -0.65 - 0.54 * (i // 5)), 0.2, fill=STRANGER if on else tint(MELT, 0.6), color=STRANGER if on else MELT, width=0.5, n=24)
    c.segment((0, 0), (16, 0), width=0.9)
