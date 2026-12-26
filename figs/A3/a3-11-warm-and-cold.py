"""A3, Chapter 11: warm and cold."""

from _a3_11 import ANALYTE, INK, WRONG, Graph, nernst, page, ring, words
from chb.figlib import FULL, figure


@figure("a3-11-warm-and-cold", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Voltage against pH at 5, 25 and 37 degrees. All three lines meet at pH 7 and 0 millivolts. At pH 1 they give 331, 355 "
            "and 369 millivolts.")
def warm_and_cold(c):
    page(c, FULL, 2.7)
    g = Graph(c, (0, 14), (-440, 440), (1.7, 1.3, 9.2, 4.7), [0, 2, 4, 7, 10, 12, 14], [-400, -200, 0, 200, 400], "pH", "voltage, mV")
    for t, ink, dash in ((37, WRONG, "dotted"), (25, INK, "solid"), (5, ANALYTE, "dashed")):
        s = nernst(t)
        c.segment(g(0, 7 * s), g(14, -7 * s), color=ink, width=1.6, dash=dash)
        y = {37: 5.5, 25: 4.6, 5: 3.7}[t]
        c.segment((8.0, y), (8.8, y), color=ink, width=1.6, dash=dash)
        words(c, 8.95, y, f"{t} °C: {s:.2f} mV for one unit", ink, "right")
    ring(c, *g(7, 0), 0.15)
    words(c, g(7, 0)[0] - 0.25, g(7, 0)[1] - 0.35, "all meet here", pos="left")
