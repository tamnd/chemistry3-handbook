"""T6, Chapter 3, fig:sel-problem-read-the-hill. A, B and C over 40 minutes with 0.10 and 0.04 per minute, on squared paper, for reading."""

import math

from _t6 import A, B, BACK, curve, page, plot, says, words
from _t6_03 import COAL, same

from chb.figlib import FULL, figure

one, two = 0.10, 0.04
def shares(t):
    a = math.exp(-one * t)
    b = one * (math.exp(-two * t) - a) / (one - two)
    return a, b, 1 - a - b




@figure("t6-03-problem-read-the-hill", size=(FULL, 3.2), kind="graph",
        alt="Three curves over the time from 0 to 40 minutes on a grid. A falls from 1 to 0.02. B rises to a top a little above 0.5 "
            "near 15 minutes and falls to 0.31. C rises to 0.68.")
def views(c):
    page(c, FULL, 3.2)
    at = plot(c, (1.4, 1.35, 11.4, 7.0), (0, 40), (0, 1), (0, 5, 10, 15, 20, 25, 30, 35, 40), (0, 0.2, 0.4, 0.6, 0.8, 1), "time, min", "share", grid=True)
    for i in range(1, 10, 2):
        c.segment(at(0, i / 10), at(40, i / 10), color="light", width=0.6, layer=BACK)
    for j, (ink, dash, name) in enumerate(((A, "solid", "A"), (B, "solid", "B"), (COAL, "dashed", "C"))):
        curve(c, at, lambda t: shares(t)[j], 0, 40, colour=ink, width=2.2, dash=dash)
        words(c, 11.6, at(0, shares(40)[j])[1], name, pos="right", colour=ink)
    same(math.log(0.4) / (two - one), 15.3, 1)
    same(shares(15.27)[1], 0.54, 2)
    same(shares(15.27)[0], 0.22, 2)
    says(c, 13.2, 0.3, "computed, invented constants")
