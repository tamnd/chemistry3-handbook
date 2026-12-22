"""P1, Chapter 9, fig:bon-solution-zigzag. The sums along a row of ions, and the middles of the steps between them."""

import math

from _p1_09 import MARK, PUSH

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SUMS = []
for k in range(1, 12):
    SUMS.append((SUMS[-1] if SUMS else 0) + (2 if k % 2 else -2) / k)
assert [round(s, 4) for s in SUMS[:10]] == [2, 1, 1.6667, 1.1667, 1.5667, 1.2333, 1.5190, 1.2690, 1.4913, 1.2913]
MEAN = [(a + b) / 2 for a, b in zip(SUMS, SUMS[1:], strict=False)]
END = 2 * math.log(2)
assert round(MEAN[8], 4) == 1.3913 and round(MEAN[9], 4) == 1.3822


@figure("p1-09-solution-zigzag", size=(FULL, 2.6), kind="graph",
        alt="The sum against the number of steps, from 1 to 11. The points jump up and down between 2 and 1 and close in on "
            "the level 1.386. A second, flat zigzag joins the middle points of the steps and keeps very near to the level.")
def solution_zigzag(c):
    c.aspect = "auto"
    f = ph.Frame(c, (0, 11.5), (0.9, 2.1), box=(0, 0, 9.2, 4.2))
    f.axes(r"\text{step}", r"\text{sum}", "", "", xticks=range(1, 12), yticks=(1, 1.5, 2), grid=False)
    c.path([f(0, END), f(11.5, END)], color="muted", width=0.8, dash="dashed")
    c.path([f(k + 1, s) for k, s in enumerate(SUMS)], color=PUSH, width=0.9)
    for k, s in enumerate(SUMS):
        c.point(f(k + 1, s), r=2.0, color=PUSH)
    c.path([f(k + 1.5, m) for k, m in enumerate(MEAN)], color=MARK, width=1.6)
    for k, m in enumerate(MEAN):
        c.point(f(k + 1.5, m), r=2.0, color=MARK)
    c.text(f(3.2, 1.75), "the sums", pos="right", color=PUSH, gap=2)
    c.segment(f(4.7, 1.08), f(4.52, 1.36), color="muted", width=0.7)
    c.text(f(4.7, 1.05), "the middles of the steps", pos="right", color=MARK, gap=0)
    c.label(f(11.5, END), "2\\ln 2", pos="right", gap=4)
