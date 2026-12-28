"""T3, Chapter 2, fig:hzx-check-quotient. The same vapour in three rooms over one shift."""

import math

from _t3 import MASS, WRONG, page, says, words
from _t3_02 import graph
from chb.figlib import FULL, figure


@figure("t3-02-check-quotient", size=(FULL, 2.5), kind="graph",
        alt="Three small graphs over eight hours, each with a broken line for the limit. In room P the value stays at a third of "
            "the limit. In room Q it is low all day and jumps to twice the limit for half an hour after the fifth hour. In room R "
            "it climbs slowly to nine tenths of the limit.")
def views(c):
    page(c, FULL, 2.5)
    def p_(t):
        return 0.33 + 0.02 * math.sin(3 * t)
    def q_(t):
        return 0.15 + 1.85 * math.exp(-(((t - 5.4) / 0.28) ** 2))
    def r_(t):
        return 0.9 * (1 - math.exp(-t / 2.4))
    for i, (name, g) in enumerate((("room P", p_), ("room Q", q_), ("room R", r_))):
        x = 0.9 + 4.35 * i
        f = graph(c, (x, 1.35, x + 3.45, 5.2), (0, 8), (0, 2.3), (0, 2, 4, 6, 8), (), "hours", "")
        f.curve(((0, 8), (1, 1)), color=WRONG, dash="dashed", width=1.1)
        f.curve(g, 0, 8, color=MASS, width=1.6, n=400)
        words(c, x + 1.7, 5.75, name)
        if i == 0:
            words(c, *f(0.3, 1.18), "the limit", pos="right", colour=WRONG)
    says(c, 13.2, 0.25, "invented")
