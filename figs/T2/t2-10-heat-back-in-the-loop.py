"""T2, Chapter 10, fig:abx-heat-back-in-the-loop. The two temperatures along the exchanger in the loop of a wash."""

from _t2 import HEAT, WATER, page, words
from _t2_10 import graph, left

from chb.figlib import FULL, figure


@figure("t2-10-heat-back-in-the-loop", size=(FULL, 3.0), kind="graph",
        alt="A graph of the temperature along a heat exchanger. The empty solvent runs from 120 to 50 degrees Celsius, the full one "
            "the other way from 40 to 110 degrees. The two lines are parallel, 10 degrees apart.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (2.2, 1.2, 10.4, 6.2), (0, 1), (20, 130), [], [40, 80, 120], "along the exchanger", "temperature in °C", low=0.5)
    c.arrow(g(0, 120), g(1, 50), color=HEAT, width=2.0)
    c.arrow(g(1, 40), g(0, 110), color=WATER, width=2.0)
    for x in (0.2, 0.4, 0.6, 0.8):
        a = g(x, 120 - 70 * x - 1.5)
        b = g(x, 110 - 70 * x + 1.5)
        c.arrow(a, b, color=HEAT, width=0.7)
    c.text(g(0, 110), "110", pos="left", gap=3, color=WATER)
    c.text(g(1, 53), "50", pos="right", gap=4, color=HEAT)
    c.text(g(1, 37), "40", pos="right", gap=4, color=WATER)
    words(c, *g(0.42, 112), ["empty solvent,", "from the second tower"], pos="right", colour=HEAT)
    words(c, *g(0.07, 50), ["full solvent,", "from the first tower"], pos="right", colour=WATER)
