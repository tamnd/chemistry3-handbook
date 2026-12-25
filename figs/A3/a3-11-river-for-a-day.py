"""A3, Chapter 11: river for a day."""

import math

from _a3_11 import ANALYTE, DISTURB, GREY, Graph, many, model, page, ring, tint, words
from chb.figlib import FULL, figure


@figure("a3-11-river-for-a-day", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Oxygen in milligrams in a litre from 6 in the morning to 6 in the next morning. The curve rises from 6 to about 12 in "
            "the afternoon and falls in the night. A dashed line of a dirty sensor has the same form and lies a tenth lower. Five "
            "dots of titrated samples lie on the upper curve. A line at 9.1 marks the balance with air.")
def river_for_a_day(c):
    page(c, FULL, 2.8)
    def river(t):
        return 9.0 + 3.0 * math.sin(2 * math.pi * (t - 9) / 24)

    g = Graph(c, (6, 30), (4, 13), (1.4, 1.3, 11.5, 4.9), [(6, "6 h"), (12, "noon"), (18, "18 h"), (24, "midnight"), (30, "6 h")], [4, 6, 8, 10, 12], "time of the day", "oxygen, mg/L")
    x, y = g(21, 4)
    c.polygon([(x, y), (g(29, 4)[0], y), (g(29, 4)[0], y + 4.9), (x, y + 4.9)], fill=tint(GREY, 0.88), color=None, layer=0)
    words(c, g(25, 0)[0], g(6, 12.5)[1], "night", "mutedtext")
    c.segment(g(6, 9.1), g(30, 9.1), color=GREY, width=0.8, dash="dotted")
    words(c, g(6.3, 0)[0], g(6, 9.45)[1], "balance with air", GREY, "right")
    c.path([g(t, v) for t, v in many(river, 6, 30, 200)], color=ANALYTE, width=1.8)
    c.path([g(t, 0.9 * v) for t, v in many(river, 6, 30, 200)], color=DISTURB, width=1.5, dash="dashed")
    for t in (8, 13, 17, 22, 28):
        ring(c, *g(t, river(t)), 0.13)
    words(c, g(19.2, 0)[0], g(6, 11.6)[1], "titrated", ANALYTE, "right")
    words(c, g(12.2, 0)[0], g(6, 8.2)[1], "the dirty sensor", DISTURB, "right")
    model(c, 12.8, 1.65)
