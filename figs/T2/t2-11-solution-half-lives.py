"""T2, Chapter 11, fig:scd-solution-half-lives. The water above what stays, from the invented readings of exr:scd-read-the-bend, on an axis
with powers of ten."""

import math

from _t2 import BACK, GREY, STILL, WATER, page, says, tint, words
from _t2_01 import graph
from _t2_11 import TOWELS, dot
from chb.figlib import figure


@figure("t2-11-solution-half-lives", size=((4.77), 2.9), kind="graph",
        alt="Ten open rings on an axis with powers of ten. The first four bend downwards. From 3 hours on they lie on a straight "
            "line that falls by a half in 1.4 hours.")
def views(c):
    page(c, (4.77), 2.9)
    g = graph(c, (1.8, 1.4, 11.2, 6.2), (0, 15.5), (-2.15, 1.05), [0, 2, 4, 6, 8, 10, 12, 14], [], "time in h", "water above what stays, in kg")
    for p, t in ((-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10")):
        c.segment(g(0, p), g(15.5, p), color=tint(GREY, 0.6), width=0.5, layer=BACK)
        words(c, 1.7, g(0, p)[1], t, pos="left")
    pts = [(t, math.log10(m - 0.5)) for t, m in TOWELS]
    slope = (pts[8][1] - pts[3][1]) / 7
    assert abs(-math.log10(2) / slope - 1.4) < 0.05
    c.path([g(t, pts[3][1] + slope * (t - 3)) for t in (0, 14.8)], color=STILL, width=1.5)
    for t, v in pts:
        dot(c, g(t, v), WATER, r=0.1, ring=True)
    words(c, *g(7.4, 0.1), ["straight after 3 h:", "a half in 1.4 h"], pos="right", colour=STILL)
    says(c, 11.9, 0.3, "invented readings")
