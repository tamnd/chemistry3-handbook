"""T6, Chapter 7, section 6. The time of the first tenth, read from F(t) of one tank and of eighteen in a row."""

from _t6 import REAL, TANK, WRONG, curve, page, plot, says, words
from _t6_07 import FULL, figure, leaves, same, tanks_f

H = 2.9
N = 18
same(leaves(1, 0.1), 0.105, 3)
same(leaves(N, 0.1), 0.71, 2)


@figure("t6-07-first-tenth", size=(FULL, H), kind="graph",
        alt="F of t for one stirred tank and for eighteen tanks in a row, with a red line at the height 0.1. The tank crosses the line at 0.1 of the space time. The row of eighteen crosses it at 0.7. At one space time both have let go of more than half.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.4, 12.4, 5.9), (0, 2), (0, 1.05), (0, 0.5, 1, 1.5, 2), (0, 0.1, 0.5, 1), r"time in units of $\tau$", "$F(t)$")
    c.segment(at(0, 0.1), at(2, 0.1), color=WRONG, width=1.4, dash="dashed")
    curve(c, at, lambda x: tanks_f(1, x), 0, 2, colour=TANK, width=2.4)
    curve(c, at, lambda x: tanks_f(N, x), 0, 2, colour=REAL, width=2.4, n=200)
    for n in (1, N):
        t = leaves(n, 0.1)
        c.circle(at(t, 0.1), 0.11, fill=WRONG, color=WRONG, width=0.6)
    words(c, *at(0.1, 0.2), "0.1", pos="left", colour=WRONG)
    words(c, *at(0.735, 0.05), "0.7", pos="right", colour=WRONG)
    words(c, *at(1.97, 0.16), "one tenth has left", pos="left", colour=WRONG)
    words(c, *at(0.62, 0.78), "one stirred tank", pos="left", colour=TANK)
    words(c, *at(1.03, 0.5), "eighteen in a row", pos="right", colour=REAL)
    says(c, 13.3, 0.3, "computed")
