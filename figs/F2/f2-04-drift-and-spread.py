"""F2, Chapter 4, fig:wei-drift-and-spread. Twenty simulated readings of one thing that scatter, and twenty that wander."""

import random

from _f2_04 import PUSH, WATER

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

r = random.Random(5)
SPREAD = [r.gauss(0, 0.3) for _ in range(20)]
r = random.Random(8)
DRIFT = [0.09 * i - 0.85 + r.gauss(0, 0.13) for i in range(20)]


@figure("f2-04-drift-and-spread", size=(FULL, 2.2), panels=2, cols=2, aspect="auto", kind="graph",
        alt="Two graphs of twenty readings of one thing, one after the other. In A the dots jump up and down about a level line. In B they "
            "climb: the last ones are all higher than the first ones.")
def drift_and_spread(a, b):
    for c, data, colour, cap in ((a, SPREAD, WATER, "spread"), (b, DRIFT, PUSH, "drift")):
        f = ph.Frame(c, (0, 21), (-1.2, 1.2))
        f.axes("", "", xticks=[1, 5, 10, 15, 20], yticks=[-1, 0, 1], over=(0.7, 0.15))
        mid = [0, 0] if c is a else [-0.85 + 0.09 * -0.5, -0.85 + 0.09 * 19.5]
        c.path([f(0.5, mid[0]), f(20.5, mid[1])], color="muted", width=0.8, dash="dashed")
        for i, v in enumerate(data):
            f.point(i + 1, v, color=colour, r=2.4)
        c.text(f(0.3, 1.38), "change in mg", pos="right", gap=0)
        c.text(f(10.5, -1.62), "number of the reading", pos="center", gap=0)
        c.caption = cap
