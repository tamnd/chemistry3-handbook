"""M1, Chapter 8, fig:cei-problem-line. Five invented points: the logarithm of the free monomer against 1000/T."""

from _m1_08 import FULL, ONE, W, dot, figure, graph, math, page

POINTS = [(1000 / (t + 273.15), math.log(m)) for t, m in ((40, 0.063), (60, 0.19), (80, 0.51), (100, 1.22), (120, 2.67))]


@figure("m1-08-problem-line-of-a-new-monomer", size=(FULL, 2.6), kind="graph",
        alt="Five points on squared paper, without a line. From the left: 2.54 and 0.98, 2.68 and 0.20, 2.83 and minus 0.67, 3.00 and minus 1.66, 3.19 and minus 2.76.")
def f(c):
    page(c, FULL, 2.6)
    g = graph(c, (2.4, 3.3), (-3.5, 1.5), (1.4, 1.15, W - 0.5, 5.9), [round(2.4 + 0.1 * k, 1) for k in range(10)], [-3, -2, -1, 0, 1],
              "$1000/T$ (T in kelvin)", r"$\ln\,[\mathrm{M}]_\mathrm{eq}$ (mol/L)")
    for p in POINTS:
        dot(c, g(*p), "full", ONE, 0.1)
