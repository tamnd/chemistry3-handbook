"""M1, Chapter 2, fig:gnt-lab-axes. The empty axes of the data lab, with the first and the last point."""

from _m1_02 import CHAIN, FULL, LONG, Graph, dot, figure, page


@figure("m1-02-datalab-empty-plot", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Empty axes with a fine grid: the limiting viscosity number from 0 to 600 millilitres per gram against the number of units from 0 to 800. Two points are drawn, at 79 units and 52.8 and at 780 units and 521.")
def empty(c):
    page(c, FULL, 3.3)
    g = Graph(c, (1.3, 1.05, 13.1, 7.5), (0, 800), (0, 600))
    for v in range(20, 800, 20):
        c.segment((g.x(v), g.r[1]), (g.x(v), g.r[3]), color="#EEF0F3" if v % 100 else "#CBD0D7", width=0.5)
    for v in range(20, 601, 20):
        c.segment((g.r[0], g.y(v)), (g.r[2], g.y(v)), color="#EEF0F3" if v % 100 else "#CBD0D7", width=0.5)
    g.frame(range(0, 601, 100), range(0, 801, 100), grid=False)
    g.names("number of units $x$", "limiting viscosity number in mL/g")
    for r in (LONG[0], LONG[-1]):
        dot(c, g.x(r[1]), g.y(r[2]), 0.11)
