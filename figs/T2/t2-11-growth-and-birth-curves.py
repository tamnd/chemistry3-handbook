"""T2, Chapter 11, fig:scd-growth-and-birth-curves. A model of the speed of growth and of the births against the distance over the limit of
solubility."""

import math

from _t2 import BACK, GREY, MOLECULES, WRONG, page, words
from _t2_01 import graph, rect
from chb.figlib import FULL, figure


@figure("t2-11-growth-and-birth-curves", size=(FULL, 2.9), kind="graph",
        alt="A straight green line climbs from zero. A red curve lies on zero for a long time and then shoots up. A dashed line "
            "stands where the red curve begins to climb.")
def views(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.3, 1.3, 11.3, 6.0), (0, 1), (0, 1.05), [], [], "how far the solution is over its limit", "speed, each with its own scale", low=0.45)
    born = lambda x: math.exp(0.36 * (1 - 1 / max(x, 0.02) ** 2))
    c.path([g(0, 0), g(1, 0.62)], color=MOLECULES, width=2.0)
    c.path([g(i / 200, born(i / 200)) for i in range(4, 201)], color=WRONG, width=2.0)
    assert born(0.3) < 0.03
    c.segment(g(0.32, 0), g(0.32, 1.02), color=GREY, width=1.0, dash="dashed")
    rect(c, *g(0, 0), *g(0.32, 1.02), colour=None, fill=MOLECULES, k=0.92, width=0, layer=BACK)
    words(c, *g(0.16, 0.86), ["old crystals grow,", "hardly any new one"], colour="ink")
    words(c, *g(0.52, 0.86), ["births win:", "a crowd"], colour="ink")
    words(c, *g(1.02, 0.62), "growth", pos="right", colour=MOLECULES)
    words(c, *g(1.02, 1.0), "births", pos="right", colour=WRONG)
