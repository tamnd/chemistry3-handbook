"""F1, Chapter 9, fig:eig-same-curve-twice. The formula of Chapter 7 as a line, and the table for 5 minutes used 12 times as points."""

import math

import numpy as np

from _f1_09 import FIVE, K1, K2B, SECOND, TOP

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def chapter_7(t):
    """B from the integrating factor, eq:req-chain, for 100 A."""
    return 100 * K1 / (K2B - K1) * (math.exp(-K1 * t) - math.exp(-K2B * t))


STEPS = [np.array([100.0, 0, 0])]
for _ in range(12):
    STEPS.append(np.round(FIVE, 3) @ STEPS[-1])        # the rounded table that is printed in the text


@figure("f1-09-same-curve-twice", size=(WIDE, 2.5), kind="graph",
        alt="B against the time from 0 to 60 minutes. The line of the formula climbs to 63 after 9 minutes and falls to 7. Thirteen points, "
            "five minutes apart, lie on the line.")
def same_curve_twice(c):
    f = ph.Frame(c, (0, 62), (0, 72), box=(0, 0, 8.4, 4.3))
    f.axes("", "", xticks=(0, 10, 20, 30, 40, 50, 60), yticks=(0, 20, 40, 60), over=0.2)
    c.path([f(t, chapter_7(t)) for t in np.linspace(0, 61, 245)], color=SECOND, width=1.6)
    c.points([f(5 * i, v[1]) for i, v in enumerate(STEPS)], color="ink", r=3.0)
    c.path([f(TOP, 0), f(TOP, chapter_7(TOP))], color="muted", width=0.7, dash="dashed")
    c.text(f(TOP + 0.7, 6), "9.2 min", pos="right", gap=0, color="muted")
    c.text(f(26, 52), "line: the formula of Chapter 7", pos="right", gap=0, color=SECOND)
    c.text(f(26, 45), "points: the table, step by step", pos="right", gap=0)
    c.text((4.2, -0.9), "time (min)", pos="center", gap=0)
    c.text((0.2, 4.65), "amount of B", pos="right", gap=0)
    c.view(-0.9, 9.0, -1.15, 4.9)


assert all(abs(v[1] - chapter_7(5 * i)) < 0.25 for i, v in enumerate(STEPS))
