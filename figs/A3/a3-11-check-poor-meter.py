"""A3, Chapter 11: check poor meter."""

from _a3_11 import GREY, INK, Graph, model, nernst, page, screen, words
from chb.figlib import FULL, figure


@figure("a3-11-check-poor-meter", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Four lines of voltage against pH. A and B are steep and meet at pH 7 and 0 millivolts, and B is a little flatter. C is "
            "nearly flat. D is parallel to A and lies 40 millivolts higher.")
def check_poor_meter(c):
    page(c, FULL, 2.7)
    g = Graph(c, (4, 10), (-200, 260), (1.7, 1.3, 9.8, 4.7), [4, 5, 6, 7, 8, 9, 10], [-200, -100, 0, 100, 200], "pH of the buffer", "voltage on the screen, mV")
    c.segment(g(4, 0), g(10, 0), color=GREY, width=0.7, dash="dashed")
    for q, b, t, dash, dy in ((1, 0, "A", "solid", -0.22), (1 / 1.1, 0, "B", "dashed", 0.16), (1 / 11, 0, "C", "solid", 0), (1, 40, "D", "dotted", 0.1)):
        s = q * nernst()
        c.segment(g(4, b + 3 * s), g(10, b - 3 * s), color=INK, width=1.7, dash=dash)
        words(c, 11.7, g(10, b - 3 * s)[1] + dy, t, pos="right")
    model(c, 13.2, 6.3)
