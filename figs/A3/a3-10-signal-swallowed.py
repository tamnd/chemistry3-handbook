"""A3, Chapter 10: signal swallowed."""

from _a3_10 import ANALYTE, DISTURB, RIGHT, Graph, hatch, lines, page, tint, words
from chb.figlib import FULL, figure


@figure("a3-10-signal-swallowed", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Bars for caffeine and its twin. In water they have 10,000 and 8,000. In a tea they have 4,000 and 3,200, much smaller. "
            "The ratio is 1.25 both times.")
def signal_swallowed(c):
    page(c, FULL, 2.7)
    g = Graph(c, (0, 10), (0, 11000), (1.7, 1.35, 8.0, 4.7), [(2.5, "in water"), (7.5, "in a tea")], [0, 2000, 4000, 6000, 8000, 10000], "", "signal")
    for x, a, b in ((2.5, 10000, 8000), (7.5, 4000, 3200)):
        for s, v, ink in ((-0.95, a, ANALYTE), (0.95, b, RIGHT)):
            p, q = g(x + s - 0.85, 0), g(x + s + 0.85, v)
            c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(ink, 0.55), color=ink, width=1.0)
            words(c, (p[0] + q[0]) / 2, q[1] + 0.22, f"{v:,}", ink)
            if ink == RIGHT:
                hatch(c, p[0], p[1], q[0], q[1], ink)
    c.arrow((5.45, 4.9), (6.4, 3.9), color=DISTURB, width=1.4)
    words(c, 6.1, 4.95, "40 percent is left", DISTURB, "right")
    lines(c, 10.2, 3.6, ["10,000 : 8,000 = 1.25", "4,000 : 3,200 = 1.25"], pos="right")
    lines(c, 10.2, 2.4, ["blue: caffeine"], ANALYTE, "right")
    lines(c, 10.2, 1.95, ["green: the twin"], RIGHT, "right")
    words(c, 13.1, 0.35, "model", "mutedtext", "left")
