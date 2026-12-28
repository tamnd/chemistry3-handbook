"""B3, Chapter 10, fig:swi-check-sugar. Place B with 1740 pairs of hands against the sugar, measured by Razo-Mejia and others 2018 (data/B3/repressors-and-genes/extract/sugar.csv). The point without sugar stands at the left edge."""

from _b3 import page
from _b3_01 import plot, words
from _b3_10 import BRAKE, dot, rows
from chb.figlib import FULL, figure
import math


@figure("b3-10-check-too-much-sugar", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Measured points: how far a gene is open against the sugar. Without sugar it is 0.006, at 100 micromoles in a litre about 0.26, at 1000 about 0.70 and at 5000 0.74, where the points become level.")
def too_much(c):
    page(c, FULL, 2.8)
    at = plot(c, 1.3, 1.25, 11.6, 5.0, (-0.6, 4), (0, 1), [-0.4, 0, 1, 2, 3], [0, 0.25, 0.5, 0.75, 1], "sugar, in µmol/L", "with repressor / without", True, ["0", "1", "10", "100", "1000"])
    for r in rows("repressors-and-genes/extract/sugar"):
        x, y, d = float(r["sugar_umol_L"]), float(r["share"]), float(r["scatter"])
        if r["hands"] != "1740" or 0 < x < 1:
            continue
        p = at(math.log10(x) if x else -0.4, y)
        h = at(0, d)[1] - at(0, 0)[1]
        c.segment((p[0], p[1] - min(h, p[1] - at(0, 0)[1])), (p[0], p[1] + h), color=BRAKE, width=0.9)
        dot(c, p, BRAKE, 0.1)
    words(c, 13.3, 6.6, "measured, mean and scatter of the runs", "left", "mutedtext")
