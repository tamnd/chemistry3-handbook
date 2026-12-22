"""F1, Chapter 4, fig:slo-exp-slope. For e to the x the height of the curve is its slope, at three points."""

import math

from _f1_04 import AIR, OTHER, SLOPE

from chb.figlib import HALF, figure
from chb.figlib import physics as ph

AT = ((0.0, OTHER), (1.0, SLOPE))
for _x, _ in AT:
    assert abs((math.exp(_x + 1e-6) - math.exp(_x)) / 1e-6 - math.exp(_x)) < 1e-5


@figure("f1-04-exp-slope", size=(HALF + 1.0, 2.7), aspect="auto", kind="graph",
        alt="The curve of e to the x. At x equal to 0 its height is 1 and the line that touches it has the slope 1. At x equal "
            "to 1 its height is 2.72 and the slope is 2.72. Each touching line meets the level axis one step to the left "
            "of its point.")
def exp_slope(c):
    ph.plot_frame(c, -2, 2, 0, 5.4, x="x", y=r"\mathrm{e}^{x}", xticks=(-2, -1, 0, 1, 2), yticks=(0, 1, 2, 3, 4, 5))
    c.curve([(-2 + 0.03 * i, math.exp(-2 + 0.03 * i)) for i in range(123)], color=AIR, width=1.5)
    for x, colour in AT:
        h = math.exp(x)
        c.segment((x - 1, 0), (x + 0.75, 1.75 * h), color=colour, width=1.0)
        c.path([(x - 1, 0), (x, 0), (x, h)], color=colour, width=0.7, dash="dashed")
        c.points([(x, h)], color=colour, r=2.6)
    c.label((1, 1.25), "2.72", pos="right", color=SLOPE, gap=3)
    c.label((0, 0.3), "1", pos="left", color=OTHER, gap=3)
    c.text((-1.95, 4.6), "slope = height", pos="right", gap=0)
