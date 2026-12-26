"""T2, Chapter 9, fig:dst-steps-against-reflux. The number of stages against the reflux ratio, with its wall and its floor."""

from _t2 import hatch, says
from _t2_09 import FULL, GREY, MOLECULES, UPPER, Column, dot, graph, least, minimum_stages, page, words

from chb.figlib import figure

R = least()[0]
POINTS = [(r, Column(r).n) for r in (1.15, 1.32, 1.5, 1.65, 2, 3, 5, 10)]
assert [round(n, 1) for _, n in POINTS] == [20.2, 14.7, 12.7, 11.7, 10.4, 8.8, 7.8, 7.1]


@figure("t2-09-steps-against-reflux", size=(FULL, 3.4), kind="graph",
        alt="A curve that falls steeply from the wall at a reflux of 1.10 and then flattens. It comes near to a level line at 6.4 stages and "
            "never reaches it. Eight points lie on it, and the knee is near 1.65.")
def views(c):
    page(c, FULL, 3.4)
    g = graph(c, (1.5, 1.4, 12.4, 7.4), (0, 10.4), (0, 26), [0, 2, 4, 6, 8, 10], [0, 5, 10, 15, 20, 25], "reflux ratio $R$", "stages")
    hatch(c, g(0, 0)[0], g(0, 0)[1], g(R, 0)[0], g(0, 26)[1])
    n = minimum_stages()
    c.path([g(R, n), g(10.4, n)], color=UPPER, width=1.4, dash="dashed")
    rs = [1.118 + 0.004 * k for k in range(30)] + [1.24 + 0.01 * k for k in range(120)] + [2.44 + 0.03 * k for k in range(266)]
    c.path([g(r, Column(r).n) for r in rs if Column(r).n < 26 and r <= 10.4], color=MOLECULES, width=1.8)
    for p in POINTS:
        dot(c, g(*p))
    c.segment(g(1.7, 12.2), g(2.6, 16.4), color=GREY, width=0.7)
    words(c, *g(2.7, 17), "the knee, near 1.65", pos="right")
    words(c, *g(1.35, 24), f"wall at $R = {R:.2f}$", pos="right", colour="#8F5B00")
    words(c, *g(6.0, 4.9), f"floor at {n:.1f} stages", pos="right", colour=UPPER)
    says(c, 12.6, 7.8, "computed")
