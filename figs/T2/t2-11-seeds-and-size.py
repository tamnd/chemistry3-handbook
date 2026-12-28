"""T2, Chapter 11, fig:scd-seeds-and-size. The width at the end by the width of the seeds, for each share of seed (eq:scd-seed-size). On
screen the interactive scd-seeds-and-size."""

import math

from _t2 import BACK, GREY, SUGAR, page, says, tint, words
from _t2_01 import graph
from _t2_11 import dot, grown
from chb.figlib import FULL, figure


@figure("t2-11-seeds-and-size", size=(FULL, 3.0), kind="graph",
        alt="A straight line that falls from the left to the right on axes in powers of ten. With 0.1 percent of seed the crystals "
            "get 10 times as wide as the seeds, with 1 percent 4.6 times, with 10 percent 2.2 times.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.4, 9.4, 6.4), (-3.1, -0.9), (0, 1.1), [], [], "share of seed in the final mass", "width at the end by the width of the seeds")
    for k, t in ((-3, "0.1 \\%"), (-2, "1 \\%"), (-1, "10 \\%")):
        c.segment(g(k, 0), g(k, 1.1), color=tint(GREY, 0.6), width=0.5, layer=BACK)
        words(c, g(k, 0)[0], 1.1, t)
    for v in (1, 2, 5, 10):
        y = math.log10(v)
        c.segment(g(-3.1, y), g(-0.9, y), color=tint(GREY, 0.6), width=0.5, layer=BACK)
        words(c, 1.4, g(0, y)[1], str(v), pos="left")
    c.path([g(k, math.log10(grown(10**k))) for k in (-3.1, -0.9)], color=SUGAR, width=2.0)
    for k in (-3, -2, -1):
        v = grown(10**k)
        dot(c, g(k, math.log10(v)), SUGAR)
        words(c, *g(k + 0.04, math.log10(v) + 0.055), f"{v:.1f} times" if v < 9.9 else "10 times", pos="right", colour=SUGAR)
    words(c, 9.9, 5.6, ["1000 times", "less seed:"], pos="right")
    words(c, 9.9, 4.6, ["10 times", "the width"], pos="right", colour=SUGAR)
    says(c, 13.2, 0.3, "computed")
