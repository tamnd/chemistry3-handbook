"""T2, Chapter 11, fig:scd-line-of-two-constants. The four invented readings of ex:scd-two-constants, time by volume against the volume."""

from _t2 import GREY, STILL, WATER, page, says, words
from _t2_01 import graph
from _t2_11 import READINGS, dot, filter_line
from chb.figlib import FULL, figure


@figure("t2-11-line-of-two-constants", size=(FULL, 3.0), kind="graph",
        alt="Four open rings on a straight line that climbs to the right. The line meets the upright axis at 43 seconds for a "
            "litre. A small triangle under it shows the slope.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.6, 1.4, 9.6, 6.4), (0, 2.2), (0, 500), [0, 0.5, 1, 1.5, 2], [0, 100, 200, 300, 400, 500], "volume in L", "time by volume, in s/L")
    slope, foot = filter_line()
    c.path([g(0, foot), g(2.2, foot + 2.2 * slope)], color=STILL, width=1.8)
    for v, t in READINGS:
        dot(c, g(v, t / v), "ink", ring=True)
    dot(c, g(0, foot), WATER, r=0.11)
    words(c, *g(0.07, 22), "43 s/L: the cloth", pos="right", colour=WATER)
    a, b = foot + 1.1 * slope, foot + 1.9 * slope
    c.path([g(1.1, a), g(1.9, a), g(1.9, b)], color=GREY, width=1.0, dash="dashed")
    words(c, 9.9, g(0, (a + b) / 2)[1], ["slope 198 s/L²:", "the cake"], pos="right", colour=STILL)
    says(c, 13.2, 0.3, "invented readings")
