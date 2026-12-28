"""T6, Chapter 1, section 5. A tank down to the bottom of the valley and a tube up the other side."""

from _t6 import REAL, TANK, TUBE, block, curve, page, plot, root, says, under, words
from _t6_01 import BEST, FULL, OWN, figure, same, tank_need, tube_need
from _vessels import tank, tube

H = 3.1


@figure("t6-01-tank-then-tube", size=(FULL, H), kind="graph",
        alt="The same curve with a valley. A blue rectangle goes from 0 to the bottom of the valley at 50 percent, with the area 1.96. From there an orange area goes to 90 percent, with 2.21. The high part of the curve at the left is not in any area. At the right stand the two vessels, first a tank and then a tube.")
def way(c):
    page(c, FULL, H)
    top = 14
    at = plot(c, (1.6, 1.4, 8.4, 6.7), (0, 1), (0, top), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 4, 8, 12), "conversion", r"$c_0/r$, in units of $1/(kC)$")
    block(c, at, 0, BEST, OWN(BEST), TANK, share=0.6, width=1.8)
    under(c, at, OWN, BEST, 0.9, TUBE, share=0.55)
    curve(c, at, OWN, root(lambda x: OWN(x) - top, 0.001, 0.4), 0.922, colour=REAL, width=2.2, n=300)
    a, b = tank_need(OWN, BEST), tube_need(OWN, 0.9, BEST)
    same(a, 1.96, 2)
    same(b, 2.21, 2)
    same(a + b, 4.17, 2)
    words(c, *at(BEST / 2, 1.9), "1.96", colour=TANK)
    words(c, *at(0.68, 1.9), "2.21", colour=TUBE)
    words(c, *at(0.32, 9.6), ["skipped"], colour="mutedtext")
    t = tank(c, 10.15, 3.6, w=1.3, h=1.5, reach=0.55, left=0.5)
    tube(c, 11.75, t["out"][1], length=1.05, h=0.42, reach=0.2, left=lambda s: 0.5 - 0.4 * s)
    words(c, 11.2, 2.9, "together 4.17 to 90 percent")
    words(c, 11.2, 2.3, "one tank: 9.99", colour=TANK)
    words(c, 11.2, 1.8, "one tube: 6.80", colour=TUBE)
    says(c, 13.3, 7.4, "computed, invented reaction")
