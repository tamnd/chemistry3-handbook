"""M1, Chapter 3, fig:avg-strips. A climb between two lines of the certificate becomes the area of a strip."""

from _m1_03 import FULL, GREY, MASS, ROWS, Graph, bold, figure, page, rect, say, says, tint

PART = [r for r in ROWS if 4.29 <= r[0] <= 4.62]
A, B = (4.400, 43.4), (4.454, 48.5)
assert A in PART and B in PART and round(B[1] - A[1], 1) == 5.1
WIDE = 0.05                                             # the step of log M to which the heights belong


@figure("m1-03-from-steps-to-strips", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Left: seven points of the climbing curve between log M 4.29 and 4.61. Between 4.400 and 4.454 the climb from 43.4 to 48.5 percent is marked, 5.1 percent. Right: strips over the same range, and the one between 4.400 and 4.454 is dark and has the area "
            "5.1 percent.")
def steps(c):
    page(c, FULL, 2.8)
    ticks = [(4.3, "4.3"), (4.4, "4.4"), (4.5, "4.5"), (4.6, "4.6")]
    g = Graph(c, (1.05, 1.05, 6.1, 6.05), (4.27, 4.63), (30, 66))
    g.frame([30, 40, 50, 60], ticks)
    g.names("log M", "percent of the mass below")
    g.line(PART, GREY, 1.0)
    rect(c, g.x(A[0]), g.r[1], g.x(B[0]), g.y(A[1]), None, tint(MASS, 0.9), 0)
    c.path([(g.x(A[0]), g.r[1]), (g.x(A[0]), g.y(A[1])), (g.x(B[0]), g.y(A[1]))], color=MASS, width=1.1, dash="dashed")
    c.segment((g.x(B[0]), g.r[1]), (g.x(B[0]), g.y(A[1])), color=MASS, width=1.1, dash="dashed")
    c.arrow((g.x(B[0]), g.y(A[1])), (g.x(B[0]), g.y(B[1])), color=MASS, width=2.0)
    for p in PART:
        c.circle((g.x(p[0]), g.y(p[1])), 0.09, n=18, color="ink", fill="ink", width=0.5)
    say(c, g.x(B[0]) + 0.15, g.y(44.2), bold("climb: 5.1 percent"), pos="right", color=MASS)
    says(c, 6.1, 6.6, "measured")
    c.arrow((6.35, 3.4), (7.05, 3.4), color=GREY, width=2.0)
    h = Graph(c, (7.75, 1.05, 13.2, 6.05), (4.27, 4.63), (0, 5.6))
    h.frame([0, 1, 2, 3, 4, 5], ticks)
    h.names("log M", "percent for each step of 0.05")
    for (a, p), (b, q) in zip(PART, PART[1:], strict=False):
        on = (a, p) == A
        rect(c, h.x(a), h.r[1], h.x(b), h.y((q - p) * WIDE / (b - a)), MASS, tint(MASS, 0.35 if on else 0.85), 1.0)
    say(c, h.x(4.427), h.y(2.6), ["area:", "5.1"], color="white")
    says(c, 13.2, 6.6, "computed")
