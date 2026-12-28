"""B3, Chapter 10, fig:swi-data-fold-change. Measured shares at two places (Razo-Mejia and others 2018, data/B3/repressors-and-genes/extract/copies.csv) and the line 1/(1 + k n), with k from one point of each set."""

import math

from _b3 import page
from _b3_01 import plot, words
from _b3_10 import BRAKE, WORKER, dot, power, rows, span
from chb.figlib import FULL, figure

FIXED = {"B": 22, "C": 1740}


@figure("b3-10-data-fold-change", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Two sets of six points and two lines on scales in steps of ten. The line of place C goes through all six points. The line of place B goes near the first four and lies below the last two.")
def data_fold(c):
    page(c, FULL, 3.4)
    xs, ys = (1, 3.5), (-3, 0.1)
    raw = plot(c, 1.6, 1.25, 11.0, 6.5, xs, ys, [1, 2, 3], [-3, -2, -1, 0], "pairs of hands in a cell", "with repressor / without", True, ["10", "100", "1000"], [power(k) for k in (-3, -2, -1, 0)])
    at = lambda u, v: raw(math.log10(u), max(-3, math.log10(v)))
    table = rows("repressors-and-genes/extract/copies")
    for name, ink in (("B", BRAKE), ("C", WORKER)):
        points = {int(r["hands"]): (float(r["share"]), float(r["scatter"])) for r in table if r["place"] == name}
        n = FIXED[name]
        k = (1 / points[n][0] - 1) / n
        c.path([at(u, 1 / (1 + k * u)) for u in span(10, 3000)], color=ink, width=1.7)
        for u, (v, d) in points.items():
            c.segment(at(u, v - d), at(u, min(v + d, 1.2)), color=ink, width=1.0)
            dot(c, at(u, v), ink, 0.09)
            if u == n:
                c.circle(at(u, v), 0.21, color=ink, width=1.2)
    p, q = at(30, 0.035), at(330, 0.75)
    words(c, *p, "place B", colour=BRAKE)
    words(c, *q, "place C", "right", WORKER)
