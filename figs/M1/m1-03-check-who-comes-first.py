"""M1, Chapter 3, fig:avg-check-first. An invented trace with two tops, for the check."""

from _m1_03 import FULL, GREY, Graph, figure, math, page, say, says

TOPS = [(34, 0.45, 0.75), (38, 1.0, 0.8)]               # count, height, width


@figure("m1-03-check-who-comes-first", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="A trace of a detector against the counts from 30 to 43. It has two hills: a lower one with its top at 34, and one twice as high with its top at 38.")
def trace(c):
    page(c, FULL, 2.35)
    g = Graph(c, (0.8, 1.05, 13.1, 5.4), (30, 43), (0, 1.12))
    pts = [(30 + k / 20, sum(h * math.exp(-((30 + k / 20 - v) / s) ** 2 / 2) for v, h, s in TOPS)) for k in range(261)]
    g.area(pts, GREY, 0.85)
    g.line(pts, "ink", 1.8)
    for v, h, _ in TOPS:
        g.rule(v, GREY, h, "dashed", 0.9)
    g.frame((), range(30, 44))
    g.names("counts of 5 mL that have left the column", "signal of the detector")
    says(c, 13.1, 5.65, "computed for an invented sample")
    assert say
