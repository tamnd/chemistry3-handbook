"""T6, Chapter 1, section 4. The rectangle of the tank and the area of the tube on one curve (the still picture of a moving one)."""

from _t6 import REAL, TANK, TUBE, block, curve, mark, page, plot, says, under, words
from _t6_01 import FULL, figure, first, same, tank_need, tube_need

H = 3.1
X = 0.8


@figure("t6-01-two-areas", size=(FULL, H), kind="graph",
        alt="The curve of c zero over r against the conversion. A blue rectangle reaches from 0 to 80 percent and up to the point of the curve at 80 percent, its area is 4.0. The orange area under the curve from 0 to 80 percent is 1.61.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 9.6, 6.7), (0, 1), (0, 10), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 2, 4, 6, 8, 10), "conversion", r"$c_0/r$, in units of $1/k$")
    block(c, at, 0, X, first(X), TANK, share=0.84, width=1.8)
    under(c, at, first, 0, X, TUBE, share=0.55)
    curve(c, at, first, 0, 0.9, colour=REAL, width=2.2)
    mark(c, *at(X, first(X)), "ink")
    same(tank_need(first, X), 4.0, 6)
    same(tube_need(first, X), 1.61, 2)
    words(c, *at(0.3, 3.6), "tank: the whole block, 4.0", colour=TANK)
    words(c, *at(0.42, 0.65), "tube: 1.61", colour=TUBE)
    words(c, 10.0, 5.0, ["The tank works", "at one point,", "the last one."], pos="right", colour=TANK)
    words(c, 10.0, 2.6, ["The tube passes", "all points", "in turn."], pos="right", colour=TUBE)
    says(c, 13.3, 7.4, "computed, first order")
