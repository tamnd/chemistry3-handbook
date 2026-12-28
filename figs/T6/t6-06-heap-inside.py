"""T6, Chapter 6, fig:rwy-heap-inside. The temperature through a flat heap that makes heat, from one side to the other, for three heaps."""

import math

from _t6 import MADE, REMOVED, curve, page, plot, root, says, words
from _t6_06 import same

from chb.figlib import FULL, figure


@figure("t6-06-heap-inside", size=(FULL, 3.0), kind="graph",
        alt="A graph of the rise above the surface, in steps, across a flat heap from one side to the other. Three curves like "
            "hills, all zero at both sides and highest in the middle. The middle is 0.17 steps warmer for the lowest one, 0.43 for "
            "the second one, and 1.19 for the last heap that can stand still.")
def views(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.6, 1.6, 9.2, 6.2), (-1, 1), (0, 1.4), (-1, 0, 1), (0, 0.5, 1), "place in the heap", "rise above the surface, in steps", tick=lambda v: {-1: "one side", 0: "middle", 1: "other side"}[v], ytick=lambda v: f"{v:g}")
    slab = lambda m: 2 * math.exp(-m) * math.acosh(math.exp(m / 2)) ** 2
    for d, r, ink in ((0.3, 0.17, REMOVED), (0.6, 0.43, "#B45309"), (0.878, 1.19, MADE)):
        m = root(lambda x: slab(x) - d, 1e-6, 1.18) if d < 0.87 else 1.187
        same(m, r, 2)
        g = math.acosh(math.exp(m / 2))
        curve(c, at, lambda x: m - 2 * math.log(math.cosh(g * x)), -1, 1, colour=ink, width=2.2)
        words(c, at(0, 0)[0], at(0, m)[1] + 0.27, f"{r}", colour=ink)
    same(slab(1.187), 0.878, 3)
    words(c, 9.7, 5.5, ["the last heap that", "can stand still"], pos="right", gap=0, colour=MADE)
    words(c, 9.7, 3.2, ["Its size against this", "last one: 0.83 for", "the middle curve,", "0.58 for the low one."], pos="right", gap=0)
    same((0.6 / 0.878) ** 0.5, 0.83, 2)
    same((0.3 / 0.878) ** 0.5, 0.58, 2)
    says(c, 13.2, 0.35, "computed, a model without a stirrer")
