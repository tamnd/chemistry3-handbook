"""P6, Chapter 12, fig:ups-mean-variance. The variance against the mean for six measured counts."""

from _p6_12 import FULL, LOWER, MANY, SMALL, UPPER, curve, graph, mean, measured, page, sqrt, variance, words

from chb.figlib import figure


@figure("p6-12-mean-and-variance", size=(FULL, 3.0), kind="graph",
        alt="The variance against the mean, both from 0 to 5, with the line on which they are equal. Perrin's layers lie at 0.92 and "
        "2.12, one just above and one below the line. Four points of the flashes near 3.9 lie close to the line, slightly below.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.3, 1.35, 9.4, 6.7), (0, 5), (0, 5), range(6), range(6), "mean of the count", "variance of the count")
    curve(c, g, lambda x: x, 0, 5, MANY, width=2.0)
    words(c, *g(2.75, 3.3), "pure chance", pos="left", color=MANY)
    flashes = [(n, k / n, v) for n, k, v in ((792, 3179, 3.794), (596, 2334, 3.778), (632, 2373, 3.676), (588, 2211, 3.441))]
    points = [(50, mean(v), variance(v)) for v in (LOWER, UPPER)] + flashes
    for n, m, v in points:
        s = m * sqrt(2 / n)
        p, q = g(m, max(m - s, 0)), g(m, m + s)
        c.segment(p, q, color=MANY, width=1.4)
        for e in (p, q):
            c.segment((e[0] - 0.08, e[1]), (e[0] + 0.08, e[1]), color=MANY, width=1.4)
        measured(c, [g(m, v)])
    assert [f"{m:.2f}" for _, m, _ in flashes] == ["4.01", "3.92", "3.75", "3.76"]
    words(c, *g(2.12, 1.62), "  lower layer", pos="right", size=SMALL)
    words(c, *g(0.2, 1.65), "upper layer", pos="right", size=SMALL)
    words(c, *g(3.95, 2.6), "four parts of the flashes", size=SMALL)
    words(c, 9.75, 5.6, "Perrin:", pos="right")
    words(c, 9.75, 5.1, "50 looks each", pos="right", size=SMALL)
    words(c, 9.75, 4.2, "Rutherford, Geiger:", pos="right")
    words(c, 9.75, 3.7, "588 to 792 looks", pos="right", size=SMALL)
    words(c, 9.75, 2.7, "bar: how far pure", pos="right", size=SMALL, color=MANY)
    words(c, 9.75, 2.3, "chance may stray", pos="right", size=SMALL, color=MANY)
