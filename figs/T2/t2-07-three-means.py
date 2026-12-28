"""T2, Chapter 7, fig:hxr-three-means. Three means of 40 K and a second step."""

import math

from _t2_07 import COLD, FULL, GREY, STILL, figure, graph, log_mean, page, says, words


@figure("t2-07-three-means", size=(FULL, 3.0), kind="graph",
        alt="Three curves against the second step from 0 to 40 kelvin, while the first stays at 40. The middle is a straight line from 20 to 40. The logarithmic mean starts at 0, climbs "
            "steeply and joins it near 20. The geometric mean lies lowest. All meet at 40.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.5, 9.0, 6.4), (0, 40), (0, 42), [0, 10, 20, 30, 40], [0, 10, 20, 30, 40], "the second step in K", "mean in K")
    n = 160
    xs = [40 * (i / n) ** 2 for i in range(1, n)]
    c.path([g(0, 20), g(40, 40)], color=GREY, width=1.8, dash="dashed")
    c.path([g(0, 0)] + [g(x, log_mean(40, x)) for x in xs] + [g(40, 40)], color=COLD, width=2.4)
    c.path([g(0, 0)] + [g(x, math.sqrt(40 * x)) for x in xs] + [g(40, 40)], color=STILL, width=1.8, dash="dotted")
    y = g(20, 0)[1]
    c.segment((g(20, 0)[0], y), g(20, 30), color=GREY, width=0.7, dash="dashed")
    words(c, 9.3, 5.4, ["dashed: the middle"], pos="right", colour="mutedtext")
    words(c, 9.3, 4.7, "line: logarithmic mean", pos="right", colour=COLD)
    words(c, 9.3, 4.0, "dotted: geometric mean", pos="right", colour=STILL)
    words(c, 9.3, 2.9, ["At 20 K the middle", "is 4 \\% too high."], pos="right", colour="mutedtext")
    says(c, 13.2, 0.25, "computed")
