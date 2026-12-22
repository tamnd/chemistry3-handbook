"""F3, Chapter 4, fig:tru-lab-shuffled. The first three shuffles of the 50 differences, with a fixed seed."""

import random

from _f3_04 import DIFFERENCES, MEAN, READ, mean

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

_g = random.Random(4)
SHUFFLED = []
for _ in range(3):
    _d = list(DIFFERENCES)
    _g.shuffle(_d)
    SHUFFLED.append([mean(_d[k::10]) for k in range(10)])
assert all(abs(mean(v) - 2.2) < 1e-9 for v in SHUFFLED)


def slope(v):
    return sum((k - 4.5) * y for k, y in enumerate(v)) / sum((k - 4.5) ** 2 for k in range(10))


assert round(slope(SHUFFLED[2]), 2) == -0.28 and round(slope([mean(DIFFERENCES[k::10]) for k in range(10)]), 2) == -0.58


@figure("f3-04-lab-shuffled", size=(FULL, 2.0), panels=3, cols=3, aspect="auto", kind="graph",
        alt="Three graphs with ten points each against the number of the spot. The points scatter about the dashed mean of "
            "2.2, and the pattern is another one each time.")
def lab_shuffled(cs):
    for k, (c, v) in enumerate(zip(cs, SHUFFLED, strict=True)):
        f = ph.Frame(c, (0.2, 10.8), (-3, 7.5))
        f.axes("", "", over=(0, 0), xticks=[1, 4, 7, 10], yticks=[-2, 0, 2, 4, 6])
        c.text(f(5.5, -5.4), "spot", pos="center")
        c.segment(f(0.2, 0), f(10.8, 0), color="ink", width=0.6)
        c.path([f(0.2, 2.2), f(10.8, 2.2)], color=MEAN, width=0.9, dash="dashed")
        for i, y in enumerate(v):
            c.point(f(i + 1, y), color=READ, r=2.3)
        c.caption = f"shuffle {k + 1}"
