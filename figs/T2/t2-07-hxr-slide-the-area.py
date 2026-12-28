"""T2, Chapter 7, fig:hxr-slide-the-area. Both directions for one exchanger. On screen the interactive hxr-slide-the-area."""

from _t2_07 import BACK, FULL, GREY, HEAT, co_flow, counter, figure, graph, lines, page, profile, rect, words


@figure("t2-07-hxr-slide-the-area", size=(FULL, 3.1), kind="graph",
        alt="Two graphs side by side for a wall with 4 transfer units and equal streams. In co-flow both temperatures end at 40 degrees. In counter-flow the cold "
            "water leaves with 52 degrees. Under each graph stands the heat that goes over: 50 percent and 80 percent of the most that is possible.")
def views(c):
    page(c, FULL, 3.1)
    for x, title, against in ((1.3, "co-flow", False), (8.0, "counter-flow", True)):
        g = graph(c, (x, 2.0, x + 5.2, 6.2), (0, 1), (0, 70), [], [0, 20, 40, 60], "along the wall", "°C", low=0.35)
        words(c, x + 2.6, 7.35, title)
        lines(c, g, profile(60, 20, 1.0, 1.0, 4.0, against), against)
        e = counter(4) if against else co_flow(4)
        rect(c, x, 0.8, x + 5.2, 1.15, colour=GREY, width=0.7)
        rect(c, x, 0.8, x + 5.2 * e, 1.15, colour=None, fill=HEAT, k=0.45, width=0, layer=BACK)
        words(c, x, 0.35, f"{100 * e:.0f} \\% of the most that is possible", pos="right")
