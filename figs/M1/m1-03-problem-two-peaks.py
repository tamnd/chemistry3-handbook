"""M1, Chapter 3, fig:avg-problem-two-peaks. An invented trace with two tops, 30 and 70 percent of the area."""

from _m1_03 import FULL, GREY, Graph, figure, math, page, say, says

HILLS = [(33, 0.30, 0.75), (38, 0.70, 0.95)]            # count, share of the area, width


@figure("m1-03-problem-two-peaks", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="A recorder trace against the counts from 29 to 43. It has two hills: a lower one with its top at 33, marked 30 percent, and a higher one with its top at 38, marked 70 percent. Between them the trace comes down to the axis.")
def two(c):
    page(c, FULL, 2.45)
    g = Graph(c, (0.5, 1.05, 13.0, 5.6), (29, 43), (0, 0.33))
    pts = [(29 + k / 20, sum(a / s / math.sqrt(2 * math.pi) * math.exp(-((29 + k / 20 - v) / s) ** 2 / 2) for v, a, s in HILLS)) for k in range(281)]
    g.area(pts, GREY, 0.85)
    g.line(pts, "ink", 1.7)
    for v, a, s in HILLS:
        g.rule(v, GREY, a / s / math.sqrt(2 * math.pi), "dashed", 0.9)
        say(c, g.x(v) + (0.12 if v > 35 else 0), g.y(0.03) if v > 35 else g.y(0.19), f"{100 * a:.0f} percent", pos="right" if v > 35 else "center")
    g.frame((), range(29, 44))
    g.names("counts", "signal of the detector")
    says(c, 13.0, 5.9, "computed for an invented sample")
