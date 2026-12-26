"""T2, Chapter 9, fig:dst-milestone-solution. The full sheet of the first case."""

from _t2 import says
from _t2_09 import FULL, GREY, OUR, TENTHS, curve, dot, frame, graph, page, stairs, words

from chb.figlib import figure


@figure("t2-09-milestone-solution", size=(FULL, 3.6), kind="graph",
        alt="The square with its fine grid, the curve, the two operating lines, the feed line and twelve steps. The corners on the curve carry "
            "the numbers 1 to 12.")
def views(c):
    page(c, FULL, 3.6)
    g = graph(c, (1.5, 1.35, 8.5, 8.35), (0, 1), (0, 1), TENTHS, TENTHS, "$x$, share of A in the liquid", "$y$, share of A in the vapour", over=0)
    c.segment(g(0, 0), g(1, 1), color=GREY, width=0.9)
    curve(c, g)
    frame(c, g, OUR)
    stairs(c, g, OUR)
    for i, p in enumerate(OUR.floors, 1):
        dot(c, g(*p), r=0.06)
        if i <= 10:
            words(c, g(*p)[0] - 0.12, g(*p)[1] + 0.2, str(i), pos="left")
        else:
            words(c, *g(0.028, p[1] + 0.045), str(i))
    words(c, 9.1, 7.0, f"$R = {OUR.r:g}$", pos="right")
    words(c, 9.1, 6.4, "twelve corners", pos="right")
    words(c, 9.1, 5.8, f"the last one counts {OUR.n - 11:.1f}", pos="right")
    words(c, 9.1, 5.2, f"feed on stage {OUR.feed}", pos="right")
    words(c, 9.1, 4.3, "so 11.7 stages", pos="right")
    assert round(OUR.n, 1) == 11.7
    says(c, 13.2, 8.1, "computed")
