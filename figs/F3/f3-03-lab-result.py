"""F3, Chapter 3, fig:sca-lab-result. Simulated masses of 20 fills, their means of four, and ten fills of a second person."""

import math
from collections import Counter
from random import Random

from _f3_03 import MEAN, READ, SPREAD, deviation, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

# Simulated with a fixed start: a bell with s = 0.10 g about 9.98 g, and about 10.12 g for the second person.
_r = Random(1)
FIRST = [round(_r.gauss(9.98, 0.10), 2) for _ in range(20)]
SECOND = [round(_r.gauss(10.12, 0.10), 2) for _ in range(10)]
GROUPS = [mean(FIRST[i:i + 4]) for i in range(0, 20, 4)]
# The numbers that the lab page prints.
assert abs(mean(FIRST) - 9.98) < 0.005 and abs(deviation(FIRST) - 0.097) < 0.0005
assert abs(deviation(GROUPS) - 0.063) < 0.0005 and abs(deviation(FIRST) / 2 - 0.049) < 0.0005
assert abs(mean(SECOND) - 10.15) < 0.005 and abs(deviation(SECOND) - 0.069) < 0.0005
GAP, U = mean(SECOND) - mean(FIRST), math.sqrt(deviation(FIRST) ** 2 / 20 + deviation(SECOND) ** 2 / 10)
assert abs(GAP - 0.17) < 0.005 and abs(U - 0.031) < 0.0005
assert FIRST[:4] == [10.11, 10.12, 9.99, 9.90] and [round(g, 2) for g in GROUPS] == [10.03, 9.89, 9.98, 9.95, 10.05]


@figure("f3-03-lab-result", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="Three rows of dots over one axis of mass, from 9.8 to 10.3 grams. Upper row: 20 single fills, spread from 9.83 "
            "to 10.22. Middle row: five means of four fills, from 9.89 to 10.05. Lower row: ten fills of a second person, "
            "from 10.01 to 10.24, with a mean that is 0.17 grams higher. A bar shows one standard deviation of the single "
            "fills.")
def lab_result(c):
    f = ph.Frame(c, (9.62, 10.3), (0, 10))
    xt = [9.8, 9.9, 10.0, 10.1, 10.2, 10.3]
    f.axes("", "", xticks=xt, xticklabels=[f"{t:.1f}" for t in xt], yticks=[], grid=False, over=(0.01, 0.2))
    for y, values, colour, name, r in ((6.6, FIRST, READ, "one fill", 2.0), (4.0, GROUPS, MEAN, "mean of four", 2.4),
                                       (1.5, SECOND, READ, "second person", 2.0)):
        seen = Counter()
        for v in sorted(values):
            k = round(v / 0.02)
            c.points([f(v if values is GROUPS else 0.02 * k, y + 0.62 * seen[k])], color=colour, r=r)
            seen[k] += 1
        c.text(f(9.625, y), name, pos="right", gap=0, color=colour)
        if values is not GROUPS:
            c.segment(f(mean(values), y - 0.35), f(mean(values), y - 0.95), color=MEAN, width=1.8)
    m = mean(FIRST)
    c.segment(f(m, 9.9), f(m + deviation(FIRST), 9.9), color=SPREAD, width=2.2)
    c.label(f(m + deviation(FIRST), 9.9), "s", pos="right", color=SPREAD)
    c.text(f(10.3, -1.9), "mass of one fill in g", pos="left", gap=0)
