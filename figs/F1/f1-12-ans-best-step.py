"""F1, Chapter 12, fig:apx-ans-best-step. The error of a slope from one side and from both sides, with 16 digits."""

import math

from _f1_12 import EXACT, SHORT, THIRD

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def one(s):
    return abs((math.exp(1 + s) - math.exp(1)) / s / math.e - 1)


def both(s):
    return abs((math.exp(1 + s) - math.exp(1 - s)) / (2 * s) / math.e - 1)


@figure("f1-12-ans-best-step", size=(FULL, 3.2), kind="graph",
        alt="The error of a slope against the step, both with powers of ten. The dots for one side have their valley near a step of 10 to the minus 8. "
            "The dots for both sides fall twice as steeply from the right and have a deeper valley, near a step of 10 to the minus 5 and an error of "
            "10 to the minus 11. Two straight lines follow them.")
def ans_best_step(c):
    f = ph.Frame(c, (-13.3, -0.6), (-12.4, 0.4), box=(0, 0, 18.4, 10.0))
    ticks = tuple(range(-13, 0, 2))
    ys = tuple(range(-12, 1, 2))
    f.axes("", "", "", "", xticks=ticks, xticklabels=tuple(f"$10^{{{t}}}$" for t in ticks), yticks=ys,
           yticklabels=tuple("1" if t == 0 else f"$10^{{{t}}}$" for t in ys), over=0.25, grid=True)
    c.text((18.9, 0), "step", pos="right", gap=0)
    c.text((0.3, 10.6), "error, as a share of the slope", pos="right", gap=0)
    xs = [-1 - 0.25 * i for i in range(48)]
    for g, col in ((one, THIRD), (both, EXACT)):
        c.points([f(x, math.log10(g(10 ** x))) for x in xs if x > -13.1 and g(10 ** x) > 5e-13], color=col, r=2.2)
    six = math.log10(6)
    c.segment(f(-1, -2 - six), f(-5.75, -11.5 - six), color=SHORT, width=1.2)
    c.segment(f(-13, -3), f(-4.2, -11.8), color=SHORT, width=1.2)
    c.text(f(-3.6, -2.2), "one side", pos="left", gap=0, color=THIRD)
    c.text(f(-3.3, -7.6), "both sides", pos="right", gap=4, color=EXACT)
