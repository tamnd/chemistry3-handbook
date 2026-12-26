"""O3, Chapter 5, fig:hid-straightened. Five rates of an enzyme as they are, and as reciprocals."""

from _o3 import IN, OUT, STRUT
from _o3_05 import graph, page

from chb.figlib import FULL, figure

S = (10.6, 21.2, 33.9, 51.0, 62.6)                       # micromol/L, from the data of the chapter
RATE = (8.19, 13.83, 17.55, 20.08, 22.99)                # micromol/(L min)
ERROR = (0.61, 0.30, 0.21, 0.09, 0.56)
CURVE, LINE = (34.1, 32.5), (35.4, 34.9)                 # ceiling and half point of the two fits


@figure("o3-05-straightened-with-care", size=(FULL, 2.35), kind="graph",
        alt="Two graphs of the same five rates. Left: the rates rise and bend towards a ceiling. Right: the reciprocals lie near a line, and the point of the smallest amount stands far to the right with the longest bar.")
def views(c):
    page(c, FULL, 2.35)
    f = graph(c, (1.1, 1.35, 6.0, 4.85), (0, 70), (0, 25), "dye, µmol/L", "rate, µmol/(L min)", (0, 20, 40, 60), (0, 5, 10, 15, 20, 25))
    f.curve(lambda s: CURVE[0] * s / (CURVE[1] + s), 0, 70, color=IN, width=1.4)
    f.errorbars(S, RATE, yerr=ERROR)
    g = graph(c, (8.1, 1.35, 12.8, 4.85), (0, 0.10), (0, 0.15), "1/dye, L/µmol", "1/rate, L min/µmol", (0, 0.025, 0.05, 0.075, 0.10), (0, 0.05, 0.10, 0.15),
              ["0", "0.025", "0.050", "0.075", "0.100"], ["0", "0.05", "0.10", "0.15"])
    g.curve(([0, 0.10], [1 / LINE[0], 1 / LINE[0] + 0.10 * LINE[1] / LINE[0]]), color=OUT, width=1.4)
    g.errorbars([1 / s for s in S], [1 / r for r in RATE], yerr=[e / r ** 2 for e, r in zip(ERROR, RATE, strict=True)])
    p = g(1 / S[0], 1 / RATE[0])
    c.text((p[0] - 0.22, p[1] + 0.12), STRUT + "the smallest amount", pos="left", gap=0, size="footnotesize")
    q = f(S[0], RATE[0])
    c.text((q[0] + 0.25, q[1] - 0.12), STRUT + "the smallest amount", pos="right", gap=0, size="footnotesize")
