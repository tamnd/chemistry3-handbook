"""T2, Chapter 8, fig:eqs-boiling-lens. The lens of benzene and toluene at 1.013 bar, from Raoult's law."""

from _t2 import GREY, STILL, WATER
from _t2_08 import BACK, TICKS, boils, dot, graph, page, tint, words

from chb.figlib import FULL, figure

LENS = [(k / 50, *boils(k / 50)) for k in range(51)]


@figure("t2-08-boiling-lens", size=(FULL, 3.3), kind="phase-map",
        alt="Temperature against the share of benzene. Two curves meet at 110.6 degrees for pure toluene and at 80.1 degrees for pure "
            "benzene and form a lens. A horizontal line at 92.1 degrees joins the liquid with 0.50 and the vapour with 0.71.")
def views(c):
    page(c, FULL, 3.3)
    g = graph(c, (1.6, 1.4, 9.4, 7.2), (0, 1), (75, 115), TICKS, [80, 90, 100, 110], "share of benzene", "temperature in °C")
    low = [g(x, t) for x, t, _ in LENS]
    high = [g(y, t) for _, t, y in LENS]
    c.path([*low, *reversed(high)], closed=True, color=None, fill=tint(GREY, 0.85), layer=BACK)
    c.path(low, color=STILL, width=1.9)
    c.path(high, color=WATER, width=1.9)
    t, y = boils(0.5)
    c.segment(g(0.5, t), g(y, t), color="ink", width=1.3)
    dot(c, g(0.5, t), colour=STILL)
    dot(c, g(y, t), colour=WATER)
    c.segment(g(0.5, 75), g(0.5, t), color=GREY, width=0.7, dash="dashed")
    c.segment(g(y, 75), g(y, t), color=GREY, width=0.7, dash="dashed")
    words(c, *g(0.76, 107), "all vapour")
    words(c, *g(0.22, 84), "all liquid")
    words(c, 9.7, 5.6, ["upper line:", "the vapour"], pos="right", colour=WATER)
    words(c, 9.7, 4.3, ["lower line:", "the liquid"], pos="right", colour=STILL)
    words(c, 9.7, 2.7, ["at 92.1 °C:", "0.50 and 0.71"], pos="right")
