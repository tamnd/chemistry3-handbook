"""T2, Chapter 11, fig:scd-the-curve-bends. The drying of ex:scd-dryer twice: water content against the time, and speed against the water
content."""

from _t2 import GREY, STILL, WATER, page, says, words
from _t2_01 import graph
from _t2_11 import TRAY, dot
from chb.figlib import FULL, figure


@figure("t2-11-the-curve-bends", size=(FULL, 3.6), kind="graph",
        alt="Above, a line falls straight for six hours, bends and gets flat over the value that stays. Below, the speed against "
            "the water content: from the right a flat roof, then from the bend a straight fall to zero.")
def views(c):
    page(c, FULL, 3.6)
    g = graph(c, (1.6, 5.55, 9.6, 8.4), (0, 14), (0, 0.65), [0, 2, 4, 6, 8, 10, 12, 14], [0, 0.2, 0.4, 0.6], "time in h", "water content X", low=0.62, high=0.38)
    c.path([g(t / 20, TRAY.water(t / 20)) for t in range(281)], color=WATER, width=2.0)
    c.segment(g(0, 0.02), g(14, 0.02), color=STILL, width=1.0, dash="dashed")
    dot(c, g(6, 0.15), "ink")
    words(c, *g(6.3, 0.23), "the bend, at 6 h", pos="right")
    words(c, 9.8, g(0, 0.02)[1] + 0.12, ["what stays,", "$X^* = 0.02$"], pos="right", colour=STILL)
    h = graph(c, (1.6, 1.2, 9.6, 3.55), (0, 0.65), (0, 1.75), [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], [0, 0.5, 1, 1.5], "water content X", "speed in kg from 1 m² in an hour", low=0.62, high=0.38)
    c.path([h(0.6, 1.5), h(0.15, 1.5), h(0.02, 0)], color=WATER, width=2.0)
    dot(c, h(0.15, 1.5), "ink")
    c.segment(h(0.15, 0), h(0.15, 1.5), color=GREY, width=0.8, dash="dashed")
    c.arrow(h(0.55, 1.15), h(0.38, 1.15), color="ink", width=1.0)
    words(c, *h(0.465, 0.85), "time runs this way")
    words(c, 9.8, h(0, 1.5)[1], ["the air sets", "the speed"], pos="right", colour=WATER)
    words(c, *h(0.165, 0.42), "the solid sets it", pos="right", colour=STILL)
    says(c, 13.2, 0.3, "computed")
