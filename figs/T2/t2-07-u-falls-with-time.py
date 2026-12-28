"""T2, Chapter 7, fig:hxr-u-falls-with-time. The overall coefficient with a layer that grows evenly, and three cleanings."""

from _t2_07 import COLD, FULL, GREY, RIGHT, figure, graph, page, says, scaled, whole, words


@figure("t2-07-u-falls-with-time", size=(FULL, 2.8), kind="graph",
        alt="U against the days from 0 to 90. It starts at 2160 and falls in a curve to about 1310 on day 30. Then it jumps back to 2160. This happens three times.")
def views(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.7, 1.5, 9.9, 5.9), (0, 90), (0, 2400), [0, 30, 60, 90], [0, 500, 1000, 1500, 2000], "days", "U in W/(m² K)")
    u0 = whole(5000, 5000)
    for k in range(3):
        c.path([g(30 * k + 30 * i / 40, scaled(u0, 1e-5 * 30 * i / 40)) for i in range(41)], color=COLD, width=2.4)
        c.path([g(30 * k + 30, scaled(u0, 3e-4)), g(30 * k + 30, u0)], color=RIGHT, width=1.4, dash="dashed")
    c.path([g(0, u0), g(90, u0)], color=GREY, width=0.8, dash="dotted")
    words(c, 10.15, g(0, u0)[1], f"clean: {u0:.0f}", pos="right", colour="mutedtext")
    words(c, 10.15, g(0, scaled(u0, 3e-4))[1], f"after 30 days: {scaled(u0, 3e-4):.0f}", pos="right", colour=COLD)
    words(c, 10.15, 3.0, ["dashed: a cleaning"], pos="right", colour=RIGHT)
    says(c, 13.2, 0.25, "computed with an invented rate")
