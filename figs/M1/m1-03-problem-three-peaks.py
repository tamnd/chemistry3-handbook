"""M1, Chapter 3, fig:avg-problem-three-peaks. An invented recorder trace with three narrow peaks."""

from _m1_03 import FULL, GREY, Graph, figure, math, page, say, says

PEAKS = [(33.0, 0.8), (36.5, 1.0), (39.5, 0.65)]


@figure("m1-03-problem-three-peaks", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A recorder trace against the counts from 30 to 42, with a tick at every half count. Three narrow peaks have their tops at 33.0, 36.5 and 39.5.")
def peaks(c):
    page(c, FULL, 2.4)
    g = Graph(c, (0.5, 1.05, 13.0, 5.5), (30, 42), (0, 1.12))
    pts = [(30 + k / 40, sum(h * math.exp(-((30 + k / 40 - v) / 0.33) ** 2 / 2) for v, h in PEAKS)) for k in range(481)]
    for k in range(25):
        v = 30 + k / 2
        c.segment((g.x(v), g.r[1]), (g.x(v), g.r[3]), color="#E5E7EB", width=0.6)
        c.segment((g.x(v), g.r[1] - 0.05), (g.x(v), g.r[1]), color=GREY, width=0.7)
    g.line(pts, "ink", 1.7)
    g.frame((), range(30, 43))
    g.names("counts", "signal of the detector")
    says(c, 13.0, 5.8, "computed for an invented sample")
    assert say
