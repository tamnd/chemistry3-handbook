"""T2, Chapter 7, fig:hxr-why-a-log. A step that falls from 70 to 10 K, with the middle and the fair mean."""

import math

from _t2_07 import BACK, COLD, FULL, GREY, HEAT, MARK, figure, graph, log_mean, page, says, tint, words


@figure("t2-07-why-a-log", size=(FULL, 3.0), kind="graph",
        alt="The step falls from 70 kelvin at the start to 10 at the end in a curve that is steep at first. A straight line between the ends lies above it. "
            "The middle of the ends is at 40 kelvin, the fair mean at 30.8.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.5, 9.2, 6.4), (0, 1), (0, 75), [0, 0.25, 0.5, 0.75, 1], [0, 20, 40, 60], "share of the wall", "step in K")
    f = lambda x: 70 * math.exp(-x * math.log(7))                   # noqa: E731
    c.path([g(0, 0), *[g(i / 80, f(i / 80)) for i in range(81)], g(1, 0)], closed=True, color=None, fill=tint(HEAT, 0.88), layer=BACK)
    c.path([g(i / 80, f(i / 80)) for i in range(81)], color=HEAT, width=2.4)
    c.path([g(0, 70), g(1, 10)], color=GREY, width=1.2, dash="dashed")
    fair = log_mean(70, 10)
    c.path([g(0, fair), g(1, fair)], color=COLD, width=1.8)
    for i in range(1, 4):
        c.circle(g(i / 4, f(i / 4)), 0.09, fill=HEAT, color=HEAT, width=0.5, layer=MARK)
        words(c, g(i / 4, 0)[0] - 0.1, g(0, f(i / 4))[1] - 0.3, f"{f(i / 4):.0f} K", pos="left", colour=HEAT)
    c.circle(g(0.5, 40), 0.09, fill=GREY, color=GREY, width=0.5, layer=MARK)
    words(c, 9.5, g(0, 40)[1] + 0.35, "middle of the ends: 40 K", pos="right", colour="mutedtext")
    words(c, 9.5, g(0, fair)[1], f"fair mean: {fair:.1f} K", pos="right", colour=COLD)
    words(c, 9.5, g(0, 10)[1], "the end: 10 K", pos="right", colour=HEAT)
    says(c, 13.2, 0.25, "computed")
