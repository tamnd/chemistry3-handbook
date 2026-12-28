"""T6, Chapter 6, fig:rwy-no-warning. A vessel without a way out for its heat: most of the time it looks calm."""

import math

from _t6 import GREY, MADE, mark, page, plot, says, words
from _t6_06 import STEP, same

from chb.figlib import FULL, figure


@figure("t6-06-no-warning", size=(FULL, 3.0), kind="graph",
        alt="A graph of the rise in steps against the share of the time that has gone by. The curve is nearly flat at first. After "
            "half of the time the rise is 0.7 steps, after three quarters 1.4 steps, after nine tenths 2.3 steps, and then it goes "
            "straight up.")
def views(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.5, 1.6, 9.2, 6.2), (0, 1), (0, 5), (0, 0.25, 0.5, 0.75, 1), (0, 1, 2, 3, 4, 5), "share of the time that is over", "rise, in steps", tick=lambda v: f"{v:g}")
    f = lambda s: -math.log(1 - s)
    end = 1 - math.exp(-5)
    c.path([at(end * (1 - (1 - i / 200) ** 2), f(end * (1 - (1 - i / 200) ** 2))) for i in range(201)], color=MADE, width=2.4)
    for s, v in ((0.5, 0.7), (0.75, 1.4), (0.9, 2.3)):
        same(f(s), v, 1)
        mark(c, *at(s, f(s)))
        words(c, at(s, 0)[0] - 0.15, at(0, f(s))[1] + 0.32, f"{v}", pos="left")
    c.path([at(1, 0), at(1, 5)], color=GREY, width=0.9, dash="dashed")
    words(c, 9.7, 5.2, ["Half of the time", "is gone, and it is", "6 K warmer."], pos="right", gap=0)
    same(f(0.5) * STEP, 6.5, 1)
    words(c, 9.7, 3.3, ["The other half", "brings all the rest."], pos="right", gap=0)
    says(c, 13.2, 0.35, "computed, a model with a perfect wall")
