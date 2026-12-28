"""T2, Chapter 9, fig:dst-milestone-sheet. The empty sheet with a fine grid and the diagonal. The reader draws the curve."""

from _t2_09 import FULL, GREY, TENTHS, graph, page

from chb.figlib import figure


@figure("t2-09-milestone-sheet", size=(FULL, 3.6), kind="graph",
        alt="An empty square with fine lines at each 0.02 and stronger ones at each 0.1. Both scales go from 0 to 1. Only the diagonal is drawn.")
def views(c):
    page(c, FULL, 3.6)
    g = graph(c, (3.2, 1.35, 10.2, 8.35), (0, 1), (0, 1), TENTHS, TENTHS, "$x$, share of A in the liquid", "$y$, share of A in the vapour", over=0)
    for i in range(51):
        ink, wide = ("#9CA3AF", 0.7) if i % 5 == 0 else ("#E5E7EB", 0.45)
        c.segment(g(i / 50, 0), g(i / 50, 1), color=ink, width=wide)
        c.segment(g(0, i / 50), g(1, i / 50), color=ink, width=wide)
    c.segment(g(0, 0), g(1, 1), color=GREY, width=1.1)
