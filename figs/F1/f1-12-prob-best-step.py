"""F1, Chapter 12, fig:apx-prob-best-step. The error of a slope from two points, with room for the slope from both sides."""

import math

from _f1_12 import THIRD

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

def one(s):
    return abs((math.exp(1 + s) - math.exp(1)) / s / math.e - 1)


def both(s):
    return abs((math.exp(1 + s) - math.exp(1 - s)) / (2 * s) / math.e - 1)


assert (round(both(0.1), 5), round(both(0.01), 7)) == (0.00167, 0.0000167)
BEST = (3 * 1e-16) ** (1 / 3)          # the lowest point of s^2/6 + 10^-16/s
CROSS = (6 * 1e-16) ** (1 / 3)         # where the two parts are equal
assert (round(BEST * 1e6, 1), round(CROSS * 1e6, 1)) == (6.7, 8.4)
assert round((BEST ** 2 / 6 + 1e-16 / BEST) * 1e11, 1) == 2.2
assert all(both(s) < 2e-10 for s in (3e-6, 1e-5, 2e-5))       # the true arithmetic agrees


@figure("f1-12-prob-best-step", size=(FULL, 3.2), kind="graph",
        alt="The error of a slope against the step, both with powers of ten. Dots for two points on one side: the error falls from 0.05 at a step of 0.1 "
            "to about 10 to the minus 8 at a step of 10 to the minus 8, and grows again for smaller steps. The lower half of the graph is empty.")
def prob_best_step(c):
    f = ph.Frame(c, (-13.3, -0.6), (-12.4, 0.4), box=(0, 0, 18.4, 10.0))
    ticks = tuple(range(-13, 0, 2))
    ys = tuple(range(-12, 1, 2))
    f.axes("", "", "", "", xticks=ticks, xticklabels=tuple(f"$10^{{{t}}}$" for t in ticks), yticks=ys,
           yticklabels=tuple("1" if t == 0 else f"$10^{{{t}}}$" for t in ys), over=0.25, grid=True)
    c.text((18.9, 0), "step", pos="right", gap=0)
    c.text((0.3, 10.6), "error, as a share of the slope", pos="right", gap=0)
    dots = [(-1 - 0.25 * i, one(10 ** (-1 - 0.25 * i))) for i in range(48)]
    c.points([f(x, math.log10(y)) for x, y in dots if y > 0 and x > -13.1], color=THIRD, r=2.2)
    c.text(f(-3.6, -2.2), "two points on one side", pos="left", gap=0, color=THIRD)
