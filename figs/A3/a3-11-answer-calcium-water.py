"""A3, Chapter 11: answer calcium water."""

from _a3_11 import ANALYTE, DISTURB, Graph, lines, model, page, tint
from chb.figlib import FULL, figure


@figure("a3-11-answer-calcium-water", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The same line. From hard water at minus 2.5 millivolts and from soft water at minus 25.2 a way leads to the line and "
            "down to the axis, at 1.68 times ten to the minus 3 and 2.76 times ten to the minus 4. Each way is a narrow band.")
def answer_calcium_water(c):
    page(c, FULL, 2.8)
    g = Graph(c, (10**-4.2, 10**-1.8), (-50, 35), (1.6, 1.3, 9.3, 4.9), [(10.0**k, f"$10^{{{k}}}$") for k in (-4, -3, -2)], [-40, -20, 0, 20], "activity of calcium ions", "voltage, mV", logx=True)
    c.segment(g(10**-4.2, 78 - 29 * 4.2), g(10**-1.8, 78 - 29 * 1.8), color=ANALYTE, width=1.5)
    x0, y0 = g(10**-4.2, -50)
    for v, t in ((-2.5, ["hard water:", "$(1.68 \\pm 0.14) \\times 10^{-3}$"]), (-25.2, ["soft water:", "$(2.76 \\pm 0.23) \\times 10^{-4}$"])):
        low, high = (g(10 ** ((u - 78) / 29), u) for u in (v - 1, v + 1))
        c.polygon([(x0, low[1]), low, (low[0], y0), (high[0], y0), high, (x0, high[1])], fill=tint(DISTURB, 0.55), color=DISTURB, width=0.6, layer=0)
        lines(c, 9.7 if v > -10 else 7.6, g(1e-3, v)[1] + (0.1 if v > -10 else -0.2), t, DISTURB, "right")
    model(c, 13.2, 6.3)
