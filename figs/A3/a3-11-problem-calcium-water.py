"""A3, Chapter 11: problem calcium water."""

from _a3_11 import ANALYTE, DISTURB, GREY, Graph, model, page, tint, words
from chb.figlib import FULL, figure


@figure("a3-11-problem-calcium-water", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Voltage against the activity of calcium in steps of ten. Three dots lie on a line: minus 38 millivolts at ten to the "
            "minus 4, minus 9 at ten to the minus 3 and 20 at ten to the minus 2. Two dashed lines across the graph mark hard water "
            "at minus 2.5 and soft water at minus 25.2 millivolts.")
def problem_calcium_water(c):
    page(c, FULL, 2.8)
    g = Graph(c, (10**-4.2, 10**-1.8), (-50, 35), (1.6, 1.3, 9.3, 4.9), [(10.0**k, f"$10^{{{k}}}$") for k in (-4, -3, -2)], [-40, -20, 0, 20], "activity of calcium ions", "voltage, mV", logx=True)
    for k in range(1, 10):
        for d in (-4, -3):
            c.segment(g(k * 10.0**d, -50), g(k * 10.0**d, 35), color=tint(GREY, 0.75), width=0.5, layer=0)
    c.segment(g(10**-4.2, 78 - 29 * 4.2), g(10**-1.8, 78 - 29 * 1.8), color=ANALYTE, width=1.5)
    for k, v in ((-4, -38), (-3, -9), (-2, 20)):
        c.circle(g(10.0**k, v), 0.14, fill=ANALYTE, color=ANALYTE, width=0.8, layer=3)
    for v, t in ((-2.5, "hard water"), (-25.2, "soft water")):
        c.segment(g(10**-4.2, v), g(10**-1.8, v), color=DISTURB, width=1.2, dash="dashed")
        words(c, 11.05, g(1e-3, v)[1], t, DISTURB, "right")
    model(c, 13.2, 1.7)
