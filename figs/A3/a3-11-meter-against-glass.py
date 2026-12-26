"""A3, Chapter 11: meter against glass."""

from _a3_11 import ANALYTE, GREY, Graph, many, page, ring, words
from chb.figlib import FULL, figure


@figure("a3-11-meter-against-glass", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The share of the voltage that is read against the resistance of the meter, from ten million to ten million million "
            "ohms. The curve goes through 9 percent, 50 percent, 91 percent and 99 percent and then stays at the top.")
def meter_against_glass(c):
    page(c, FULL, 2.7)
    g = Graph(c, (1e7, 1e13), (0, 112), (1.6, 1.3, 11.2, 4.7), [(10.0**k, f"$10^{{{k}}}$") for k in range(7, 14)], [(0, "0"), (50, "50"), (100, "100")], "resistance of the meter, ohms", "share of the voltage, %", logx=True)
    c.segment(g(1e7, 100), g(1e13, 100), color=GREY, width=0.8, dash="dashed")
    c.path([g(10**k, 100 / (1 + 10 ** (8 - k))) for k, _ in many(lambda k: 0, 7, 13, 200)], color=ANALYTE, width=1.8)
    for k, t, dx, dy in ((7, "9 %: the drawer", 0.3, 0), (8, "50 %: as much as the glass", 0.3, -0.05), (9, "91 %", 0.25, -0.3), (12, "99.99 %: a pH meter", 0, -0.45)):
        x, y = g(10.0**k, 100 / (1 + 10 ** (8 - k)))
        ring(c, x, y, 0.13)
        words(c, x + dx, y + dy, t, pos="right" if dx else "center")
