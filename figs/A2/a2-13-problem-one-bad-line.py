"""A2, Chapter 13, fig:wrg-two-bad. Measured against computed carbon shifts of an invented suspect, with two lines far from the diagonal."""

from _a2_13 import CARBON, FULL, GREY, Graph, figure, page


@figure("a2-13-problem-one-bad-line", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Computed shift up against measured shift across, both from 10 to 80 ppm, with a diagonal. Seven points lie on or near the "
            "diagonal. The point at 31.0 lies about 9 above it and the point at 40.0 about 9 below it.")
def problem_one_bad_line(c):
    page(c, FULL, 2.9)
    g = Graph(c, (4.0, 10.0, 1.2, 6.6), (10, 80), (10, 80), range(10, 81, 10), range(10, 81, 10), "measured shift in ppm", "computed shift in ppm")
    c.segment(g.p(10, 10), g.p(80, 80), color=GREY, width=1.0)
    m = (14.0, 19.5, 26.3, 31.0, 34.2, 38.1, 40.0, 56.7, 72.4)
    q = (13.1, 20.6, 25.5, 40.1, 35.1, 36.9, 31.2, 57.9, 71.1)
    for a, b in zip(m, q, strict=True):
        c.circle(g.p(a, b), 0.1, color=CARBON, width=1.3, fill=CARBON)
