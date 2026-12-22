"""F1, Chapter 6, fig:var-trap. Both cuts of x² + y² - 3xy bend up, and the way between them goes down."""

import math

from _f1_06 import HOLD_T, HOLD_V, SURF

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def f(x, y):
    return x * x + y * y - 3 * x * y


assert all(abs(f(t, t) + t * t) < 1e-12 and f(t, 0) == f(0, t) == t * t for t in (-1.0, -0.5, 0.25, 1.0))


@figure("f1-06-trap", size=(FULL, 2.2), kind="graph",
        alt="Left, a map with the axes x and y and lines of equal height that open away from the centre. The two axes and the diagonal are drawn "
            "thick. Right, the height along these ways against x. Along each axis it is a parabola that opens upwards. Along the diagonal it "
            "is a parabola that opens downwards.")
def trap(c):
    g = ph.Frame(c, (-1, 1), (-1, 1), box=(0, 0, 4.2, 4.2))
    c.path([(0, 0), (4.2, 0), (4.2, 4.2), (0, 4.2)], closed=True, color=SURF, width=0.6)
    for level in (0.1, 0.3, 0.6, 1.0):                 # f = (5 v² - u²)/2 with u along the diagonal and v across it
        for sign, up in ((1, True), (-1, True), (1, False), (-1, False)):
            run, long, short = [], math.sqrt(2 * level), math.sqrt(2 * level / 5)
            for i in range(401):
                s = -3 + i * 6 / 400
                u, v = (long * math.sinh(s), sign * short * math.cosh(s)) if up else (sign * long * math.cosh(s), short * math.sinh(s))
                x, y = (u + v) / math.sqrt(2), (u - v) / math.sqrt(2)
                assert abs(f(x, y) - (level if up else -level)) < 1e-6
                if abs(x) <= 1 and abs(y) <= 1:
                    run.append(g(x, y))
            if len(run) > 1:
                c.path(run, color=SURF, width=0.8)
    for a, b, color in (((-1, 0), (1, 0), HOLD_T), ((0, -1), (0, 1), HOLD_T), ((-1, -1), (1, 1), HOLD_V)):
        c.segment(g(*a), g(*b), color=color, width=1.8)
    c.point(g(0, 0), r=2.8)
    c.text((4.35, 2.1), "$x$", pos="right", gap=0)
    c.text((2.1, 4.5), "$y$", pos="center", gap=0)
    h = ph.Frame(c, (-1, 1), (-1, 1), box=(7.0, 0, 14.4, 4.2))
    h.axes("", "", "", "", xticks=(-1, -0.5, 0, 0.5, 1), yticks=(-1, 0, 1))
    xs = [-1 + i / 50 for i in range(101)]
    c.path(h.pts(xs, [x * x for x in xs]), color=HOLD_T, width=1.8)
    c.path(h.pts(xs, [f(x, x) for x in xs]), color=HOLD_V, width=1.8)
    c.point(h(0, 0), r=2.8)
    c.text(h(0, 0.55), "along each axis", pos="center", color=HOLD_T, halo=True)
    c.text(h(0, -0.55), "along $x = y$", pos="center", color=HOLD_V, halo=True)
    c.text((7.1, 4.75), "height $f$", pos="right", gap=0)
    c.text((14.4, -1.05), "$x$", pos="left", gap=0)
