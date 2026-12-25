"""M1, Chapter 10: problem bent line."""

import math

from _m1_10 import dot, page, tests

from chb.figlib import FULL, figure


H = 2.4


@figure("m1-10-problem-bent-line", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left: the logarithm of the monomer ratio against the time in hours. Points on a line up to 0.8 at 2 hours, then on a line with half the slope up to 1.6 at 6 hours. Right: the mean length "
            "against the conversion, points on a straight line through zero.")
def bent(c):
    page(c, FULL, H)
    f, g = tests(c, (1.0, 1.25, 6.0, 5.0), (8.0, 1.25, 13.0, 5.0), time=tuple(range(7)), most=2, x="time in hours")
    for k in range(1, 13):
        t = k / 2
        v = 0.4 * min(t, 2) + 0.2 * max(t - 2, 0)
        dot(c, f(t, v))
        dot(c, g(1 - math.exp(-v), 100 * (1 - math.exp(-v))))
