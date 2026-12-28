"""T2, Chapter 9, fig:dst-one-corner-one-tray. Four floors of the tower, and the same four on the diagram."""

from _t2_09 import FULL, GREY, MOLECULES, OUR, UPPER, VAPOUR, dot, graph, page, tray, vapour, words

from chb.figlib import figure

TIPS = [0.6, 0.7, 0.8, 0.9, 1]


@figure("t2-09-one-corner-one-tray", size=(FULL, 3.5), kind="graph",
        alt="On the left four floors with the numbers 1 to 4, liquid down and vapour up between them. On the right the upper part of the "
            "square with the curve, the upper line and four steps. The corners on the curve carry the numbers 1 to 4, and rings mark "
            "the corners on the line.")
def views(c):
    page(c, FULL, 3.5)
    a, b = 1.1, 3.9
    for s in (a, b):
        c.segment((s, 0.9), (s, 8.0), color="ink", width=1.6)
    for i in range(4):
        y = 6.9 - 1.65 * i
        tray(c, a + 0.04, b - 0.04, y, 0.75, right=i % 2 == 1, chan=0.4, lip=0.24)
        words(c, 0.75, y + 0.12, str(i + 1))
        for s in (1.95, 3.05):
            c.arrow((s, y + 0.38), (s, y + 1.02), color=VAPOUR, width=1.2)
        if i < 3:
            dot(c, (4.25, y - 0.72), "ink", r=0.09, ring=True)
        dot(c, (4.25, y + 0.12), "ink")
    words(c, 4.45, 6.9 + 0.12, "floor", pos="right", colour="mutedtext")
    words(c, 4.45, 6.9 - 0.72, "gap", pos="right", colour="mutedtext")
    words(c, 2.5, 0.5, "vapour up, liquid down", colour="mutedtext")
    g = graph(c, (7.0, 1.5, 12.9, 7.4), (0.57, 1), (0.57, 1), TIPS, TIPS, "$x$, share of A in the liquid", "$y$, share of A in the vapour")
    c.path([g(0.57, 0.57), g(1, 1)], color=GREY, width=0.9)
    c.path([g(0.57 + k * 0.0043, vapour(0.57 + k * 0.0043)) for k in range(101)], color=MOLECULES, width=1.8)
    c.path([g(0.57, OUR.top(0.57)), g(OUR.xd, OUR.xd)], color=UPPER, width=1.8)
    c.path([g(*p) for p in OUR.path(4)], color="ink", width=1.3)
    for i, (x, y) in enumerate(OUR.floors[:4], 1):
        dot(c, g(x, y))
        words(c, g(x, y)[0] - 0.1, g(x, y)[1] + 0.27, str(i), pos="left")
        if i < 4:
            dot(c, g(x, OUR.top(x)), ring=True, r=0.09)
    words(c, *g(0.8, 0.7), "upper line", colour=UPPER)
    c.segment(g(0.795, 0.715), g(0.76, OUR.top(0.76) - 0.006), color=GREY, width=0.6)
    words(c, *g(0.575, 0.925), "curve", colour=MOLECULES, pos="right")
