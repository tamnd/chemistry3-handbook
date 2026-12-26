"""T2, Chapter 8, fig:eqs-wash-curves. What stays in the shirt for one to five stages, in parts and in counter-flow."""

from _t2 import GREY, STILL, WATER
from _t2_08 import against, dot, graph, in_parts, math, page, words

from chb.figlib import FULL, figure

import math
FIVE = 100 * against(5)


@figure("t2-08-wash-curves", size=(FULL, 3.25), kind="graph",
        alt="A graph with a scale of powers of ten upward and the number of stages from 1 to 5. Both rows of points start at 25 "
            "percent. In parts they fall slowly to 9.5 percent and near a dashed line at 5 percent. In counter-flow they fall to 0.27 "
            "percent.")
def views(c):
    page(c, FULL, 3.25)
    g = graph(c, (1.6, 1.4, 8.6, 6.9), (0.6, 5.2), (-1, 2), [1, 2, 3, 4, 5], [-1, 0, 1, 2], "number of stages", "soap that stays, in percent",
            yticklabels=["0.1", "1", "10", "100"])
    at = lambda v: math.log10(100 * v)
    c.segment(g(0.6, at(math.exp(-3))), g(5.2, at(math.exp(-3))), color=GREY, width=1.0, dash="dashed")
    for f, k in ((in_parts, STILL), (against, WATER)):
        pts = [g(n, at(f(n))) for n in range(1, 6)]
        c.path(pts, color=k, width=1.3)
        for p in pts:
            dot(c, p, colour=k)
    words(c, 8.9, g(5, at(in_parts(5)))[1] + 0.35, f"in parts: {100 * in_parts(5):.1f} \\%", pos="right", colour=STILL)
    words(c, 8.9, g(5, at(math.exp(-3)))[1] - 0.15, "limit: 5 \\%", pos="right", colour="mutedtext")
    words(c, 8.9, g(5, at(against(5)))[1], f"counter-flow: {FIVE:.2f} \\%", pos="right", colour=WATER)
