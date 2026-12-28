"""T6, Chapter 1, paper lab. Two curves on squared paper, for counting."""

from _t6 import GREY, REAL, curve, page, plot, words
from _t6_01 import FULL, PAPER, figure, first, same, tank_need, tube_need

H = 3.35


@figure("t6-01-lab-squares", size=(FULL, H), kind="graph",
        alt="Two curves of c zero over r on squared paper, from 0 to 90 percent conversion and from 0 to 10 units. Curve 1 begins at 1 and rises to 10. Curve 2 begins at 10, falls to 3.6 near 45 percent and rises to 6 at 80 percent. One square is a tenth of the conversion wide and one unit high.")
def way(c):
    page(c, FULL, H)
    for k, (f, end, name) in enumerate(((first, 0.9, "curve 1"), (PAPER, 0.886, "curve 2"))):
        x0 = 1.3 + 6.7 * k
        at = plot(c, (x0, 1.4, x0 + 5.0, 7.2), (0, 0.9), (0, 10), (0, 0.2, 0.4, 0.6, 0.8), (0, 2, 4, 6, 8, 10), "conversion", r"$c_0/r$")
        for i in range(1, 10):
            c.segment(at(i / 10, 0), at(i / 10, 10), color=GREY, width=0.5)
        for j in range(1, 11):
            c.segment(at(0, j), at(0.9, j), color=GREY, width=0.5)
        curve(c, at, f, 0, end, colour=REAL, width=2.4)
        words(c, x0 + 5.0, 7.95, name, pos="left")
    for x, a, b in ((0.5, 1.0, 0.69), (0.8, 4.0, 1.61), (0.9, 9.0, 2.30)):
        same(tank_need(first, x), a, 2)
        same(tube_need(first, x), b, 2)
    same(tank_need(PAPER, 0.8), 4.88, 2)
    same(tube_need(PAPER, 0.8), 3.71, 2)
    same(tank_need(PAPER, 0.4) + tube_need(PAPER, 0.8, 0.4), 3.13, 2)
