"""A3, Chapter 14: misconception lowest limit."""

from _a3_14 import ANALYTE, GREY, INK, METAL, Graph, model, page, rect, tint, words
from chb.figlib import FULL, figure


@figure("a3-14-misconception-lowest-limit", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Above, the ways of two instruments. The first measures the metal as it is. The second has a limit a thousand times "
            "lower, and its sample goes through three steps of thinning. Below, an axis of percent of nickel from 22 to 28: the bar "
            "of the first instrument is narrow around 25, and the bar of the second is about five times wider.")
def misconception_lowest_limit(c):
    page(c, FULL, 2.7)
    for y, t, steps in ((6.1, "limit 0.01 %", 0), (4.95, "limit 0.000 01 %", 3)):
        words(c, 0.2, y, t, pos="right")
        x = 4.0
        rect(c, x, y - 0.25, x + 0.7, y + 0.25, tint(METAL, 0.5))
        for j in range(steps):
            c.arrow((x + 0.75, y), (x + 1.35, y), color="ink", width=1.0)
            x += 1.4
            rect(c, x, y - 0.32, x + 0.65, y + 0.3, (tint(ANALYTE, 0.55), tint(ANALYTE, 0.78), tint(ANALYTE, 0.93))[j])
        c.arrow((x + 0.75, y), (10.0, y), color="ink", width=1.0)
        c.rounded_rect(10.1, y - 0.36, 13.2, y + 0.36, 0.1, color=INK, width=1.2, fill=tint(GREY, 0.88))
        words(c, 11.65, y, "instrument A" if not steps else "instrument B")
    words(c, 6.4, 4.2, "1 part in 100, in 100, in 10", "mutedtext")
    g = Graph(c, (22, 28), (0, 1), (2.4, 1.25, 9.6, 2.2), [22, 23, 24, 25, 26, 27, 28], [], "nickel in the metal, %", "")
    c.segment(g(25, 0), g(25, 1), color=GREY, width=0.9, dash="dashed")
    for v, t, u in ((0.72, "A", 0.2), (0.25, "B", 1.0)):
        a, b = g(25 - u, v), g(25 + u, v)
        rect(c, a[0], a[1] - 0.14, b[0], b[1] + 0.14, tint(ANALYTE, 0.4), ANALYTE)
        words(c, 2.05, a[1], t)
    model(c, 13.3, 0.45)
