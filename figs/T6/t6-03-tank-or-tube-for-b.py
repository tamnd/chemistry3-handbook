"""T6, Chapter 3, fig:sel-tank-or-tube-for-b. The selectivity for B against the conversion of A in a stirred tank and in a tube, for the pair with orders one and two."""

from _t6 import A, GREY, TANK, TUBE, curve, mark, page, plot, says, words
from _t6_03 import seltank, seltube

from chb.figlib import FULL, figure


@figure("t6-03-tank-or-tube-for-b", size=(FULL, 3.0), kind="graph",
        alt="Two rising curves of selectivity against conversion, both from 0.20. The tank rises steeply to 0.71 at 90 percent and "
            "to 1 at the end. The tube rises slowly to 0.35 at 90 percent and to 0.40 at the end.")
def views(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.5, 1.4, 9.8, 6.5), (0, 1), (0, 1), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.2, 0.4, 0.6, 0.8, 1), "conversion of A", "selectivity: share of the used A that is B")
    curve(c, at, seltank, 0, 1, colour=TANK, width=2.4)
    curve(c, at, seltube, 0, 1, colour=TUBE, width=2.4)
    c.segment(at(0.9, 0), at(0.9, seltank(0.9)), color=GREY, width=0.8, dash="dotted")
    for f, ink in ((seltank, TANK), (seltube, TUBE)):
        mark(c, *at(0.9, f(0.9)), ink, r=0.1)
    words(c, 10.1, at(0, 0.72)[1], ["tank at 0.9:", "0.71"], pos="right", colour=TANK)
    words(c, 10.1, at(0, 0.36)[1], ["tube at 0.9:", "0.35"], pos="right", colour=TUBE)
    words(c, *at(0.1, 0.12), "both start at 0.20", pos="right", colour="mutedtext")
    says(c, 13.2, 0.3, "computed, invented constants")
