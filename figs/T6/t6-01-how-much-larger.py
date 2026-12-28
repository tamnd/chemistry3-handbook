"""T6, Chapter 1, section 4. How many times larger the tank is, against what may be left over. Both axes go in powers of ten."""

import math

from _t6 import GREY, TANK, curve, mark, page, plot, says, words
from _t6_01 import FULL, figure, same

H = 3.0


def ratio1(left):
    return (1 - left) / left / math.log(1 / left)


def ratio2(left):
    return 1 / left


@figure("t6-01-how-much-larger", size=(FULL, H), kind="graph",
        alt="Volume of the tank divided by the volume of the tube, against the share of A that may be left, both on scales of powers of ten. For first order the ratio is 3.9 when a tenth is left, 21 for a hundredth and 145 for a thousandth. For second order it is 10, 100 and 1000.")
def way(c):
    page(c, FULL, H)
    names = {0: "all", 1: "1 in 10", 2: "1 in 100", 3: "1 in 1000"}
    at = plot(c, (1.9, 1.4, 10.6, 6.5), (0, 3), (0, 3), (0, 1, 2, 3), (0, 1, 2, 3), "A that is left at the outlet", "tank divided by tube", grid=True, tick=lambda u: names[u], ytick=lambda v: str(10 ** v))
    curve(c, at, lambda u: math.log10(ratio2(10 ** -u)), 0, 3, colour=GREY, width=2.2)
    curve(c, at, lambda u: math.log10(ratio1(10 ** -u)), 0.001, 3, colour=TANK, width=2.4)
    for u, t in ((1, "3.9"), (2, "21"), (3, "145")):
        v = ratio1(10.0 ** -u)
        same(v, float(t), 1 if u == 1 else 0)
        p = at(u, math.log10(v))
        mark(c, *p, TANK)
        words(c, p[0] + (0.1 if u < 3 else -0.1), p[1] - 0.3, t, pos="right" if u < 3 else "left", colour=TANK)
    words(c, 10.75, at(3, 2.88)[1], "second order", pos="right", colour=GREY)
    words(c, 10.75, at(3, 2.16)[1], "first order", pos="right", colour=TANK)
    says(c, 13.3, 7.2, "computed")
