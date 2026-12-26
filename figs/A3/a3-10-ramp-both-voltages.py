"""A3, Chapter 10: ramp both voltages."""

from _a3_10 import ANALYTE, LIGHT, METAL, Graph, page, words
from chb.figlib import FULL, figure


@figure("a3-10-ramp-both-voltages", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two lines rise from zero against the height of the swinging voltage, the swinging one steep and the steady one flat. "
            "Below, on the same axis, three bars stand at 286, 359 and 507 volts, for the ions 110, 138 and 195. The bar of 138 is "
            "the tallest.")
def ramp_both_voltages(c):
    page(c, FULL, 3.0)
    top = Graph(c, (0, 600), (0, 600), (1.5, 4.55, 10.0, 2.3), [], [0, 300, 600], "", "voltage, V")
    c.segment(top(0, 0), top(600, 600), color=ANALYTE, width=1.7)
    c.segment(top(0, 0), top(600, 600 * 0.1678), color=LIGHT, width=1.7, dash="dashed")
    words(c, 11.65, top(0, 580)[1], "swinging $V$", ANALYTE, "right")
    words(c, 11.65, top(0, 101)[1], "steady $U$", LIGHT, "right")
    g = Graph(c, (0, 600), (0, 1.25), (1.5, 1.35, 10.0, 2.4), range(0, 601, 100), [], "height of the swinging voltage, V", "ions that arrive")
    for m, h in ((110.0712, 110), (138.0662, 999), (195.0877, 443)):
        v = 507.2 * m / 195.0877
        c.segment(g(v, 0), g(v, h / 999), color=ANALYTE, width=3.0)
        words(c, g(v, 0)[0], g(v, h / 999)[1] + 0.27, f"{m:.0f}", ANALYTE)
        c.segment(g(v, h / 999 + 0.24), top(v, 0), color=METAL, width=0.7, dash="dotted")
