"""F3, Chapter 4, fig:tru-known-volume-check. A simulated part two of the home lab: the deviation grows with the mass."""

import math
import random

from _f3_04 import MEAN, READ, SPREAD

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

FILL, FACTOR, HAND = 9.97, 1.015, 0.10        # the display of a good scale for 10 mL, the wrong factor, scatter of one fill in g
_g = random.Random(4)
SHOWN, _m = {}, 0.0
for _n in range(1, 6):
    _m += FILL + _g.gauss(0, HAND)
    SHOWN[_n] = round(FACTOR * _m, 1)
POINTS = [(FILL * n, SHOWN[n] - FILL * n, HAND * math.sqrt(n)) for n in (1, 2, 5)]
assert [SHOWN[n] for n in (1, 2, 5)] == [10.1, 20.3, 50.7]


@figure("f3-04-known-volume-check", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="Three points with bars on a graph of display minus expected display against the expected display. At 9.97 grams the "
            "deviation is 0.13, at 19.94 grams 0.36, and at 49.85 grams 0.85. A line through zero with a slope of 1.5 "
            "percent passes near all three.")
def known_volume_check(c):
    f = ph.Frame(c, (0, 55), (-0.1, 1.25))
    f.axes("", "", over=(0, 0), xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 0.5, 1.0], yticklabels=["0", "0.5", "1.0"])
    c.text(f(27.5, -0.42), "expected display, g", pos="center")
    c.text(f(0, 1.36), "display minus expected display, g", pos="right", gap=0)
    c.segment(f(0, 0), f(55, 0), width=0.7)
    c.path([f(0, 0), f(54, (FACTOR - 1) * 54)], color=MEAN, width=1.1, dash="dashed")
    c.text(f(30, 0.3), "1.5 percent too much", pos="right", gap=0, color=MEAN)
    for x, y, half in POINTS:
        c.segment(f(x, y - half), f(x, y + half), color=SPREAD, width=1.1)
        c.point(f(x, y), color=READ, r=2.9)
