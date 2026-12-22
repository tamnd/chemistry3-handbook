"""F1, Chapter 5, fig:are-two-of-each. The last value times the time, and an area without a formula."""

import math

from _f1_05 import AREA, CURVE, GAP, charge, current, trapezoids

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


def bell(x):
    return math.exp(-x * x)


@figure("f1-05-two-of-each", size=(FULL, 2.6), kind="graph",
        alt="Two pictures. In (a) the current falls from 0.50 to 0.18 ampere in 600 seconds. The area under it is 190 coulombs. The "
            "brown rectangle as high as the last value has only 110 coulombs. In (b) four strips with slanted tops lie under the "
            "curve of e to the minus x squared between 0 and 1. Their area is 0.743.")
def two_of_each(c):
    assert round(charge(600)) == 190 and round(round(current(600), 2) * 600, -1) == 110
    assert round(trapezoids(bell, 4, 0, 1), 3) == 0.743
    f = ph.Frame(c, (0, 660), (0, 0.6), box=(0, 0, 6.4, 5.2))
    ts = [10 * i for i in range(61)]
    c.polygon([f(0, 0), *(f(t, current(t)) for t in ts), f(600, 0)], fill=tint(AREA, 0.65), color="none", width=0)
    c.polygon([f(0, 0), f(600, 0), f(600, current(600)), f(0, current(600))], fill=tint(GAP, 0.6), color=GAP, width=1.0)
    f.axes("", "", "", "", xticks=(0, 200, 400, 600), yticks=(0, 0.2, 0.4), over=0.3)
    c.curve([f(t, current(t)) for t in ts], color=CURVE, width=1.7)
    c.text(f(300, 0.09), "110 C", pos="center", color=GAP)
    c.text(f(330, 0.47), "area 190 C", pos="center", color=AREA)
    c.text((-0.6, 6.2), "(a) current (A)", pos="right", gap=0)
    c.text((6.4, -1.25), "time (s)", pos="left", gap=0)
    g = ph.Frame(c, (0, 1.1), (0, 1.2), box=(8.6, 0, 15.0, 5.2))
    xs = [0.25 * i for i in range(5)]
    for p, q in zip(xs, xs[1:], strict=False):
        c.polygon([g(p, 0), g(p, bell(p)), g(q, bell(q)), g(q, 0)], fill=tint(AREA, 0.65), color=AREA, width=0.9)
    g.axes("", "", "", "", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(0, 0.5, 1), over=0.3)
    c.curve([g(0.02 * i, bell(0.02 * i)) for i in range(54)], color=CURVE, width=1.7)
    for x in xs:
        c.point(g(x, bell(x)), color=CURVE, r=2.2)
    c.text(g(0.376, 0.33), "0.743", pos="center", color=AREA)
    c.text((8.0, 6.2), "(b) height", pos="right", gap=0)
    c.label((15.0, -1.25), "x", pos="left", gap=0)
