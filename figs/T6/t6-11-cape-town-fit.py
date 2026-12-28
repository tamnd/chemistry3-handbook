"""T6, Chapter 11, section 2. The slow run with a model line: a delay, and one tank."""

# names
import math

from _t6 import REAL, RIGHT, TANK, TUBE, curve, dot, page, plot, says, words
from _t6_09 import same
from _t6_11 import two, washed

from chb.figlib import FULL, figure
# end

H = 2.95


def fit(t):
    return 1.0 if t < 1.52 else math.exp(-(t - 1.52) / 7.13)


@figure("t6-11-cape-town-fit", size=(FULL, H), kind="graph",
        alt="The same slow run as dots, with a model line on it. The line stays at 1 for 1.5 hours and then falls like the curve of a stirred tank of 7.1 hours. It is never more than 0.06 away from the dots. Two dashed lines show a tube, which falls at once at 8.6 hours, and one tank alone, which falls from the start.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.8, 11.9, 6.5), (0, 40), (0, 1), (0, 10, 20, 30, 40), (0, 0.5, 1), "hours after the switch to plain water", "share of the salt still to come", grid=True)
    t, y, _ = washed("P22-slow")
    off = max(abs(fit(u) - v) for u, v in zip(t, y))
    assert off < 0.065, off
    assert abs(1.52 + 7.13 - two(t, y)[0]) < 0.02
    same((7.13 / 8.65) ** 2, 0.68, 2)
    last = None
    for u, v in zip(t, y):
        p = at(u, v)
        if u <= 40 and (last is None or math.dist(p, last) > 0.2):
            dot(c, *p, colour=TANK, r=0.05)
            last = p
    c.path([at(0, 1), at(8.64, 1), at(8.64, 0)], color=TUBE, width=1.6, dash="dashed")
    curve(c, at, lambda u: math.exp(-u / 8.64), 0, 40, colour=REAL, width=1.4, dash="dashed")
    c.path([at(0, 1), at(1.52, 1), *(at(1.52 + 0.4 * i, fit(1.52 + 0.4 * i)) for i in range(1, 97))], color=RIGHT, width=2.0)
    words(c, *at(9.1, 0.9), "a tube", pos="right", colour=TUBE)
    words(c, *at(12.6, 0.62), ["model line: a wait of 1.5 h,", "then a tank of 7.1 h"], pos="right", colour=RIGHT)
    c.segment(at(12.4, 0.60), at(5.9, fit(5.9)), color=RIGHT, width=0.8)
    words(c, *at(14.5, 0.36), "one tank alone", pos="right", colour=REAL)
    c.segment(at(14.3, 0.35), at(9.9, math.exp(-9.9 / 8.64)), color=REAL, width=0.8)
    says(c, 13.35, 0.35, "measured points, model lines")
