"""F3, Chapter 7, fig:rep-four-meanings. Four curves and the part of each that its plus-minus covers."""

import math

from _f3_07 import GOOD, MEAN, RANGE, SPREAD, bell, ruler, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def hill(c, height, half, colour, words, sign):
    f = ph.Frame(c, (-3, 3), (0, 0.9))
    xs = [-3 + 6 * k / 120 for k in range(121)]
    mid = [-half + 2 * half * k / 60 for k in range(61)]
    c.polygon([f(-half, 0), *[f(x, height(x)) for x in mid], f(half, 0)], fill=tint(colour, 0.62), width=0)
    c.path([f(x, height(x)) for x in xs], color=colour, width=1.2)
    ruler(c, f, [])
    c.segment(tuple(f(-half, -0.0)), tuple(f(half, -0.0)), color=colour, width=2.4)
    c.text(f(0, 1.02), words, pos="center", gap=0)
    c.label(f(0, 0), r"\pm\, " + sign, pos="below", color=colour, gap=2.6, size="footnotesize", tick=True)


@figure("f3-07-four-meanings", size=(FULL, 1.75), aspect="auto", panels=4, cols=4, kind="graph",
        alt="Four small pictures over a line. A wide bell with the part within one standard deviation coloured. A bell half as wide with "
            "the part within one standard uncertainty coloured. The same narrow bell with twice that width coloured. A flat box between "
            "two limits, coloured from end to end.")
def four_meanings(cs):
    u = 0.5
    hill(cs[0], lambda x: bell(x), 1.0, SPREAD, "single readings", "s")
    hill(cs[1], lambda x: bell(x, 0, u), u, MEAN, "the mean", "u")
    hill(cs[2], lambda x: bell(x, 0, u), 2 * u, RANGE, "the mean, wider", "2u")
    a = 1.5
    c = cs[3]
    f = ph.Frame(c, (-3, 3), (0, 0.9))
    c.polygon([f(-a, 0), f(-a, 0.5 / a), f(a, 0.5 / a), f(a, 0)], fill=tint(GOOD, 0.62), width=1.2, color=GOOD)
    ruler(c, f, [])
    c.segment(tuple(f(-a, 0)), tuple(f(a, 0)), color=GOOD, width=2.4)
    c.text(f(0, 1.02), "limits of a maker", pos="center", gap=0)
    c.label(f(0, 0), r"\pm\, a", pos="below", color=GOOD, gap=2.6, size="footnotesize", tick=True)
    assert math.isclose(2 * a * 0.5 / a, 1)
