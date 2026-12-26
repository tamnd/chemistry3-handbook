"""A3, Chapter 11: current against sugar."""

from _a3_11 import ANALYTE, GREY, RIGHT, Graph, many, page, ring, tint, words
from chb.figlib import FULL, figure


@figure("a3-11-current-against-sugar", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The current as a share of its largest value against the sugar in multiples of K. The curve starts nearly straight, "
            "reaches 50 percent at 1 K and 83 percent at 5 K. A dashed straight line leaves the curve early. The part below 0.1 K "
            "is marked as nearly a line.")
def current_against_sugar(c):
    page(c, FULL, 2.7)
    g = Graph(c, (0, 5), (0, 105), (1.6, 1.3, 11.0, 4.7), [0, 1, 2, 3, 4, 5], [0, 50, 100], "sugar, in multiples of $K$", "current, % of the largest")
    x0, y0 = g(0, 0)
    c.polygon([(x0, y0), (g(0.1, 0)[0], y0), (g(0.1, 0)[0], y0 + 4.7), (x0, y0 + 4.7)], fill=tint(RIGHT, 0.8), color=None, layer=0)
    c.segment(g(0, 100), g(5, 100), color=GREY, width=0.8, dash="dashed")
    c.segment(g(0, 0), g(1.05, 105), color=GREY, width=1.1, dash="dashed")
    c.path([g(s, v) for s, v in many(lambda s: 100 * s / (1 + s), 0, 5, 200)], color=ANALYTE, width=1.9)
    ring(c, *g(1, 50), 0.14)
    words(c, g(1, 50)[0] + 0.3, g(1, 50)[1] - 0.2, "half of the places are taken", pos="right")
    words(c, g(1.15, 0)[0], g(0, 91)[1], "if it stayed a line", GREY, "right")
    words(c, g(0.16, 0)[0], g(0, 7)[1], "up to 0.1 $K$: a line, to 10 %", RIGHT, "right")
