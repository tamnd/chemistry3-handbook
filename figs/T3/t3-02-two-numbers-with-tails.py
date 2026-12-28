"""T3, Chapter 2, fig:hzx-two-numbers-with-tails. A hill of exposures and a hill of first signs with tails that meet."""

import math

from _t3 import BACK, GONE, MASS, WRONG, page, says, tint, words
from _t3_02 import graph
from chb.figlib import FULL, figure


@figure("t3-02-two-numbers-with-tails", size=(FULL, 2.8), kind="graph",
        alt="Two hills on one axis for the amount. The left ochre hill is what people breathe in, the right grey one is the amount "
            "at which somebody feels a first sign. Between them stands a broken line, the limit. The right tail of the first hill "
            "and the left tail of the second meet in a small dark patch.")
def views(c):
    page(c, FULL, 2.8)
    f = graph(c, (0.9, 1.4, 12.6, 5.6), (0, 10), (0, 1.15), (), (), "amount in the air", "how often")
    def left(x):
        return math.exp(-(((x - 2.6) / 1.35) ** 2))
    def right(x):
        return 0.8 * math.exp(-(((x - 7.2) / 1.5) ** 2))
    def patch(g, a, b, ink, k):
        n = 80
        xs = [a + (b - a) * i / n for i in range(n + 1)]
        c.polygon([tuple(f(a, 0))] + [tuple(f(x, g(x))) for x in xs] + [tuple(f(b, 0))], fill=tint(ink, k), color=None, layer=BACK)
    patch(left, 0, 6.8, GONE, 0.7)
    patch(right, 3.6, 10, MASS, 0.7)
    patch(lambda x: min(left(x), right(x)), 3.6, 6.8, "#111827", 0.35)
    f.curve(left, 0, 6.8, color=GONE, width=1.5)
    f.curve(right, 3.6, 10, color=MASS, width=1.5)
    c.path([tuple(f(4.2, 0)), tuple(f(4.2, 1.1))], color=WRONG, width=1.2, dash="dashed")
    words(c, *f(4.3, 1.08), "the limit", pos="right", colour=WRONG)
    words(c, *f(2.6, 0.42), ["what people", "breathe in"], colour=GONE)
    words(c, *f(7.3, 0.34), ["where somebody", "feels a first sign"], colour=MASS)
    words(c, *f(4.75, 0.86), "here they meet", pos="right")
    c.arrow(f(5.05, 0.78), f(4.87, 0.09), color="ink", width=0.8)
    says(c, 13.2, 0.4, "invented")
