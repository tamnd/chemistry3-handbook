"""M1, Chapter 9, fig:cop-line-that-bends-errors. The seven points on the straight line of 1950: H = x²/y to the right, G = x(y − 1)/y up, with x and y the ratios in the mixture and in the chain. The bar shows the share 0.99 with an error of 0.01."""

from _m1_09 import ONE, TWO, dot, graph, measured, page, words
from chb.figlib import FULL, figure


def spot(f, share):
    x, y = f / (1 - f), share / (1 - share)
    return x * x / y, x * (y - 1) / y


@figure("m1-09-line-that-bends-errors", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Seven points and a straight line. Six points sit near the lower left corner. The seventh lies far up, and its error of one hundredth in the chain is a bar across the whole width of the graph.")
def line_that_bends_errors(c):
    page(c, FULL, 3.2)
    f = graph(c, (0, 8), (-2, 24), (1.5, 1.25, 8.6, 6.75), [0, 2, 4, 6, 8], [0, 5, 10, 15, 20], "H", "G")
    points = [spot(*p) for p in measured()]
    n, sx, sy = 7, sum(p[0] for p in points), sum(p[1] for p in points)
    slope = (n * sum(a * b for a, b in points) - sx * sy) / (n * sum(a * a for a, _ in points) - sx * sx)
    cut = (sy - slope * sx) / n
    c.segment(f(0, cut), f(4.6, cut + slope * 4.6), color=ONE, width=1.6)
    for p in points:
        dot(c, f(*p), "open", TWO)
    c.segment(f(0, 19), f(*spot(0.95, 0.98)), color=TWO, width=1.6)
    for h in (0, spot(0.95, 0.98)[0]):
        x, y = f(h, 19 if h == 0 else spot(0.95, 0.98)[1])
        c.segment((x, y - 0.12), (x, y + 0.12), color=TWO, width=1.6)
    words(c, 9.0, f(0, 18.8)[1] + 0.2, "one point: chain 0.99,", pos="right", colour=TWO)
    words(c, 9.0, f(0, 18.8)[1] - 0.25, "with an error of 0.01", pos="right", colour=TWO)
    words(c, 9.0, 2.6, "six points in one corner", pos="right", colour=TWO)
    words(c, 9.0, 4.0, "the slope should be the first ratio", pos="right", colour=ONE)
