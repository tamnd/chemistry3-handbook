"""T2, Chapter 11, fig:scd-check-limits. Two solids, each dried in weak and in strong wind. The curves are computed with invented numbers."""

from _t2 import GREY, WATER, page, words
from _t2_01 import graph
from _t2_11 import Drying, slab_mean
from chb.figlib import figure


@figure("t2-11-check-limits", size=((4.77), 2.6), kind="graph",
        alt="Two graphs of water against time. For solid A the curve for strong wind falls much faster than the one for weak wind. "
            "For solid B the two curves lie nearly on each other.")
def views(c):
    page(c, (4.77), 2.6)
    for x0, name, ks in ((0.9, "solid A", (Drying(1, 0.2, 0, 8), Drying(1, 0.2, 0, 3.2))), (6.9, "solid B", None)):
        g = graph(c, (x0, 1.1, x0 + 4.7, 5.0), (0, 14), (0, 1.05), [], [], "time", "water left", low=0.45)
        words(c, x0 + 2.7, 5.9, name)
        if ks:
            f, h = ks[0].water, ks[1].water
        else:
            f, h = (lambda t: slab_mean(max(t, 1e-3) / 9, 14, 30)), (lambda t: slab_mean(max(t, 1e-3) / 9, 30, 30))
        c.path([g(0, 1)] + [g(t / 4, f(t / 4)) for t in range(1, 57)], color=GREY, width=1.7, dash="dashed")
        c.path([g(0, 1)] + [g(t / 4, h(t / 4)) for t in range(1, 57)], color=WATER, width=1.9)
        if ks:
            words(c, *g(5.6, 0.62), "weak wind", pos="right", colour="mutedtext")
            words(c, *g(0.35, 0.09), "strong", pos="right", colour=WATER)
