"""T6, Chapter 6, fig:rwy-boundary. Heat made against cooling: a straight line parts the vessels that can stand still from the lost ones."""

from _t6 import GREY, MADE, REMOVED, page, plot, ring, says, words
from _t6_06 import BLUE, EDGE, RED, STEP, same, takes

from chb.figlib import FULL, figure


@figure("t6-06-boundary", size=(FULL, 3.0), kind="graph",
        alt="A graph of the heat made at the temperature of the wall, in watts for each litre, against what the wall takes, in "
            "watts for each litre and degree. A straight line from the corner parts two fields. Above it nothing can stand still, "
            "below it a steady state exists. Three open rings at a height of 1 watt stand for the cubes of 10, 20 and 30 "
            "centimetres. The first two are below the line, the third is above it.")
def views(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.6, 1.6, 9.2, 6.2), (0, 0.8), (0, 2.5), (0, 0.2, 0.4, 0.6, 0.8), (0, 0.5, 1, 1.5, 2, 2.5), "what the wall takes for each degree and litre, W", "heat made at the temperature of the wall, W for each litre", tick=lambda v: f"{v:g}", ytick=lambda v: f"{v:g}")
    k = STEP * EDGE
    same(k, 3.44, 2)
    c.path([at(0, 0), at(2.5 / k, 2.5), at(0, 2.5)], closed=True, color=None, width=0, fill=RED, layer=1)
    c.path([at(0, 0), at(2.5 / k, 2.5), at(0.8, 2.5), at(0.8, 0)], closed=True, color=None, width=0, fill=BLUE, layer=1)
    c.path([at(0, 0), at(2.5 / k, 2.5)], color="ink", width=2.0)
    for e in (10, 20, 30):
        p = at(takes(e), 1)
        ring(c, *p, r=0.11)
        words(c, p[0] + (-0.35 if e == 30 else 0.25 if e == 20 else 0), p[1] + (0.38 if e == 30 else -0.36), f"{e} cm")
        assert (1 / (takes(e) * STEP) < EDGE) == (e < 30)
    c.path([(at(0.57, 0)[0], at(0, 1)[1]), (at(0.33, 0)[0], at(0, 1)[1])], arrow="->", color=GREY, width=0.9)
    words(c, at(0.24, 0)[0], at(0, 1.85)[1], "lost", colour=MADE)
    words(c, at(0.68, 0)[0], at(0, 1.7)[1], ["can stand", "still"], colour=REMOVED)
    words(c, 9.7, 4.2, ["The same mixture,", "a larger cube:", "to the left."], pos="right", gap=0)
    says(c, 13.2, 0.35, "computed, the invented mixture")
