"""T2, Chapter 10, fig:abx-kremser-chart. The rest after 1 to 10 stages for five wash factors."""

from _t2 import HEAT, MARK, MOLECULES, STILL, WATER, WRONG, page, words
from _t2_10 import graph, left, math, stages

from chb.figlib import FULL, figure


@figure("t2-10-kremser-chart", size=(FULL, 3.4), kind="graph",
        alt="A graph with a scale in steps of ten. The share that stays in the gas falls with the number of stages. For a wash "
            "factor of 2 it falls below a tenth of a percent, for 1 it falls slowly, and for 0.5 it stays at one half.")
def views(c):
    page(c, FULL, 3.4)
    g = graph(c, (1.7, 1.5, 9.8, 7.3), (0, 10), (-2, 2), list(range(11)), [-2, -1, 0, 1, 2], "number of stages", "share that stays, in percent", yticklabels=["0.01", "0.1", "1", "10", "100"])
    for phi, col in ((0.5, WRONG), (0.8, HEAT), (1.0, STILL), (1.5, MOLECULES), (2.0, WATER)):
        pts = [g(n, math.log10(100 * left(phi, n))) for n in range(11)]
        c.path(pts, color=col, width=1.4)
        for p in pts:
            c.circle(p, 0.07, fill=col, color=col, layer=MARK)
        dy = {0.5: 0.18, 0.8: 0.0, 1.0: -0.12}.get(phi, 0)
        words(c, 10.1, pts[-1][1] + dy, rf"$\Phi = {phi:g}$", pos="right", colour=col)
    assert round(100 * left(1, 10)) == 9 and round(100 * left(0.5, 10)) == 50
