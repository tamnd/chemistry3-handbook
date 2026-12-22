"""S13, Chapter 4, fig:iso-lab-beans-table. A simulated run of the bean lab: the mean mass of a bean from 5, 10, 20 and 40 beans.

The beans are made by the program with a fixed seed: 60 small ones around 60 mg and 40 large ones around 200 mg. The three draws of
each size are drawn from all 100, and the beans go back each time."""

import random

from _s13 import page
from _s13_04 import LIGHT, MEAN

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

g = random.Random(4)
SMALL = [max(0.03, g.gauss(0.060, 0.008)) for _ in range(60)]
LARGE = [max(0.10, g.gauss(0.200, 0.030)) for _ in range(40)]
A, B = round(sum(SMALL[:20]), 2), round(sum(LARGE[:20]), 2)
LINE = 1000 * (0.6 * A / 20 + 0.4 * B / 20)
BAG = SMALL + LARGE
RUNS = {n: [round(1000 * round(sum(BAG[i] for i in g.sample(range(100), n)), 2) / n) for _ in range(3)] for n in (5, 10, 20, 40)}
assert (A, B, f"{LINE:.0f}") == (1.22, 4.08, "118")
assert RUNS == {5: [90, 86, 140], 10: [118, 113, 99], 20: [113, 114, 122], 40: [119, 102, 118]}


@figure("s13-04-lab-beans-table", size=(FULL, 2.6), kind="graph",
        alt="A simulated run. Along the bottom the number of beans in a draw, 5, 10, 20 and 40; upward the mean mass from 60 to 160 mg. A dashed line "
            "stands at 118 mg. The three dots for 5 beans lie at 86, 90 and 140. The others lie nearer to the line, but one dot for 40 beans "
            "lies at 102.")
def run(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 45), (60, 160), box=(2.0, 1.35, 12.2, 6.1))
    f.axes(r"\text{beans in one draw}", r"\text{mean mass of a bean}", "", "mg", xticks=(5, 10, 20, 40), yticks=(60, 80, 100, 120, 140, 160), grid=False)
    c.segment(f(0, LINE), f(45, LINE), color=MEAN, width=1.2, dash="dashed")
    c.text(f(45, LINE + 7), "computed: 118 mg", pos="left", gap=0, color=MEAN)
    for n, means in RUNS.items():
        for m in means:
            c.point(f(n, m), r=3.6, color=LIGHT)
    c.text(f(45, 150), "simulated", pos="left", gap=0, color="mutedtext")
