"""A3, Chapter 11: check which buffers."""

from _a3_11 import ANALYTE, DISTURB, Graph, cup, model, page, words
from chb.figlib import FULL, figure


@figure("a3-11-check-which-buffers", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Voltage against pH with two buffers, 177.5 millivolts at pH 4 and 0 at pH 7, joined by a line. Beyond pH 7 the line is "
            "dashed. A cup gives minus 120 millivolts and is marked with a dashed line across the graph.")
def check_which_buffers(c):
    page(c, FULL, 2.6)
    g = Graph(c, (3, 11), (-230, 230), (1.7, 1.3, 11.0, 4.4), [3, 4, 5, 6, 7, 8, 9, 10, 11], [-200, -100, 0, 100, 200], "pH", "voltage, mV")
    for a, b, dash in ((4, 7, "solid"), (7, 10.8, "dashed")):
        c.segment(g(a, 177.5 * (7 - a) / 3), g(b, 177.5 * (7 - b) / 3), color=ANALYTE, width=1.6, dash=dash)
    for p, y, t in ((4, 177.5, "177.5 mV"), (7, 0, "0.0 mV")):
        c.circle(g(p, y), 0.14, fill=ANALYTE, color=ANALYTE, width=0.8, layer=3)
        words(c, g(p, y)[0] + 0.3, g(p, y)[1] + 0.25, t, ANALYTE, "right")
    c.segment(g(3, -120), g(11, -120), color=DISTURB, width=1.2, dash="dashed")
    words(c, g(3, -120)[0] + 0.3, g(3, -120)[1] + 0.3, "the cup: $-120.0$ mV", DISTURB, "right")
    model(c, 13.2, 6.2)
