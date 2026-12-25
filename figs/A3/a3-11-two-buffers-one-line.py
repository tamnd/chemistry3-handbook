"""A3, Chapter 11: two buffers one line."""

import math

from _a3_11 import ANALYTE, DISTURB, Graph, many, page, ring, tint, words
from chb.figlib import FULL, figure


@figure("a3-11-two-buffers-one-line", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Voltage against pH. Two blue points, 177.5 millivolts at pH 4 and 0 at pH 7, are joined by a line that goes on to pH "
            "10. A band around the line is narrow between the points and wide outside. A dashed way leads from minus 88 millivolts "
            "to the line and down to pH 8.49.")
def two_buffers_one_line(c):
    page(c, FULL, 2.8)
    g = Graph(c, (2, 10), (-240, 330), (1.7, 1.3, 11.1, 4.9), [2, 4, 6, 8, 10], [-200, -100, 0, 100, 200, 300], "pH", "voltage, mV")

    def line(p):
        return 177.5 * (7 - p) / 3

    def wide(p):
        return 10 * math.hypot(1 - (7 - p) / 3, (7 - p) / 3)

    up, down = many(lambda p: line(p) + wide(p), 2, 10, 60), many(lambda p: line(p) - wide(p), 2, 10, 60)
    c.polygon([g(*p) for p in up + down[::-1]], fill=tint(ANALYTE, 0.8), color=None, layer=0)
    c.segment(g(2, line(2)), g(10, line(10)), color=ANALYTE, width=1.6)
    for p, t in ((4, "177.5"), (7, "0.0")):
        x, y = g(p, line(p))
        c.circle((x, y), 0.14, fill=ANALYTE, color=ANALYTE, width=0.8, layer=3)
        words(c, x + 0.3, y + 0.3, t, ANALYTE, "right")
    p = 7 + 88 / (177.5 / 3)
    c.path([g(2, -88), g(p, -88), g(p, -240)], color=DISTURB, width=1.3, dash="dashed")
    ring(c, *g(p, -88), 0.14, DISTURB)
    words(c, g(p, 0)[0] + 0.3, g(p, -88)[1] + 0.3, "the cup: 8.49", DISTURB, "right")
    words(c, 13.2, 6.1, "model, with a band drawn 10 times too wide", "mutedtext", "left")
