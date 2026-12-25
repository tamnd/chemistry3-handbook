"""P6, Chapter 7, fig:keq-bends. The logarithm of K of HD against 1000/T, with the best straight line of the warm points."""

from _p6_07 import ENERGY, FACTOR, FULL, GREY, POINTS, R, SMALL, curve, dots, exp, graph, k_hd, log, page, words

from chb.figlib import figure

WARM = [(1000 / t, log(k)) for t, k in POINTS if t > 150]
MX, MY = (sum(p[i] for p in WARM) / len(WARM) for i in (0, 1))
SLOPE = sum((x - MX) * (y - MY) for x, y in WARM) / sum((x - MX) ** 2 for x, _ in WARM)
START = MY - SLOPE * MX
assert len(WARM) == 15 and round(-1000 * R * SLOPE) == 610 and f"{exp(START):.2f}" == "4.21" and f"{exp(START + SLOPE * 1000 / 83):.2f}" == "1.74"


@figure("p6-07-lab-line-that-bends", size=(FULL, 2.9), kind="graph",
        alt="The logarithm of K against 1000 kelvin over T from 0 to 13. Fifteen points lie on a straight line that falls from 1.44. At 12 "
            "the line is at 0.55, but the two points at 83 kelvin lie at 0.78 and 0.86. The computed curve bends and goes near to them.")
def f(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.6, 1.35, 12.9, 6.0), (0, 13), (0.4, 1.6), [0, 2, 4, 6, 8, 10, 12], [0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6],
              r"$1000\,\mathrm{K}/T$", r"$\ln K$", high=0.75)
    for t in (500, 200, 100, 80):
        words(c, *g(1000 / t, 1.655), f"{t} K", size=SMALL, color=GREY)
    curve(c, g, lambda x: START + SLOPE * x, 0, 13, ENERGY, "best line of the 15 warm points", (10.6, 0.5), dash="dashed", pos="left")
    curve(c, g, lambda x: log(k_hd(1000 / x)), 0.5, 13, FACTOR, "computed from the levels", (7.6, 1.08), width=1.8)
    dots(c, g, [(1000 / t, log(k)) for t, k in POINTS])
    words(c, *g(0.4, 0.7), f"line: 610 J/mol, and {exp(START):.2f} at the hot end", pos="right", size=SMALL, color=ENERGY)
