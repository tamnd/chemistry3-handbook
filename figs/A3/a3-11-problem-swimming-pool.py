"""A3, Chapter 11: problem swimming pool."""

from _a3_11 import ANALYTE, DISTURB, GREY, Graph, model, nernst, page, words
from chb.figlib import FULL, figure


@figure("a3-11-problem-swimming-pool", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Voltage against pH. Two dots, 138 millivolts at pH 4 and minus 12 at pH 7, are joined by a line. A dashed steeper line "
            "with the perfect slope goes through the dot at pH 7. A line across the graph at minus 32 millivolts is the pool.")
def problem_swimming_pool(c):
    page(c, FULL, 2.7)
    g = Graph(c, (3.5, 9), (-120, 200), (1.7, 1.3, 11.0, 4.7), [4, 5, 6, 7, 8, 9], [-100, -50, 0, 50, 100, 150], "pH", "voltage, mV")
    c.segment(g(3.6, -12 + 3.4 * nernst()), g(8.8, -12 - 1.8 * nernst()), color=GREY, width=1.2, dash="dashed")
    c.segment(g(3.6, 158), g(8.8, -102), color=ANALYTE, width=1.6)
    for p, v in ((4, 138), (7, -12)):
        c.circle(g(p, v), 0.14, fill=ANALYTE, color=ANALYTE, width=0.8, layer=3)
    words(c, g(4, 0)[0] - 0.1, g(4, 108)[1], "138 mV", ANALYTE, "center")
    words(c, g(7, 0)[0] + 0.2, g(7, 14)[1], "$-12$ mV", ANALYTE, "right")
    c.segment(g(3.5, -32), g(9, -32), color=DISTURB, width=1.2, dash="dashed")
    words(c, g(3.6, 0)[0], g(4, -52)[1], "the pool: $-32$ mV", DISTURB, "right")
    words(c, g(4.6, 0)[0], g(4, 160)[1], "perfect slope", GREY, "right")
    model(c, 13.1, 6.3)
