"""A3, Chapter 10: tip of the triangle."""

from _a3_10 import (
    ANALYTE,
    HEAVY,
    INK,
    LEFT_EDGE,
    LIGHT,
    RIGHT_EDGE,
    Graph,
    ion,
    lines,
    other,
    page,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-10-tip-of-the-triangle", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A region with three corners in a graph of a against q. Its left edge rises from zero to a tip at q 0.706 and a 0.237, "
            "and its right edge falls to q 0.908 on the axis. A straight line from zero runs just below the tip. On it lie the "
            "points of the ions with 250, 195 and 138. Only the point of 195 is inside.")
def tip_of_the_triangle(c):
    page(c, FULL, 3.0)
    g = Graph(c, (0, 1.1), (0, 0.37), (1.4, 1.3, 9.4, 5.4), [0, 0.2, 0.4, 0.6, 0.8, 1], [0, 0.1, 0.2, 0.3], "$q$, from the swinging voltage", "$a$, from the steady voltage")
    c.polygon([g(*p) for p in (*LEFT_EDGE, *RIGHT_EDGE[1:])], fill=tint(ANALYTE, 0.85), color=ANALYTE, width=1.4)
    k = 0.3353
    c.segment(g(0, 0), g(1.08, 1.08 * k), color=INK, width=1.0, dash="dashed")
    for m, t, ink, pos, dx, dy in ((250, "250: too heavy", HEAVY, "left", -0.2, 0.2), (195.0877, "195 passes", ANALYTE, "left", -0.2, 0.32), (138.0662, "138: too light", LIGHT, "left", -0.15, 0.25)):
        q = 0.7058 * 195.0877 / m
        x, y = g(q, k * q)
        if ink == ANALYTE:
            ion(c, x, y, 0.13)
        else:
            other(c, x, y, 0.12, ink)
        words(c, x + dx, y + dy, t, ink, pos)
    words(c, *g(0.62, 0.075), "stays")
    lines(c, *g(0.17, 0.2), ["hits above", "or below"], "mutedtext")
    lines(c, *g(0.98, 0.17), ["hits on", "the side"], "mutedtext")
    lines(c, 11.0, 3.2, ["the line:", "both voltages", "in one ratio"], pos="right")
