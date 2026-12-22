"""P1, Chapter 11, fig:sha-lab-tip-distance. The home lab: from the distance between two tips to the angle between two balloons."""

import math

import numpy as np

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

L = 18.0                                                    # cm, from the knot to the tip


def angle(ratio):
    return math.degrees(2 * math.asin(ratio / 2))


def ratio(degrees):
    return 2 * math.sin(math.radians(degrees) / 2)


# The numbers of the page.
MARKS = {90: 1.41, 120: 1.73, 180: 2.00, math.degrees(math.acos(-1 / 3)): 1.63}
for _angle, _ratio in MARKS.items():
    assert round(ratio(_angle), 2) == _ratio and abs(angle(ratio(_angle)) - _angle) < 1e-6
assert [round(L * ratio(a), 1) for a in (180, 120, 109.4712, 90)] == [36.0, 31.2, 29.4, 25.5]
assert [round(angle(t / L)) for t in (29, 30, 35)] == [107, 113, 153]
# The other way: the law of cosines for the triangle.
assert abs(math.degrees(math.acos(1 - 29**2 / (2 * L**2))) - angle(29 / L)) < 1e-9
# Four balloons: six equal distances in a tetrahedron, four short and two long ones in a cross.
_cross = [(1, 0), (0, 1), (-1, 0), (0, -1)]
_t = sorted(round(L * math.dist(p, q), 1) for i, p in enumerate(_cross) for q in _cross[:i])
assert _t == [25.5] * 4 + [36.0] * 2


@figure("p1-11-lab-tip-distance", size=(WIDE, 3.0), kind="graph",
        alt="A curve that rises from left to right. Across is the distance of two tips over the length of a balloon, from 1.2 to 2. "
            "Upward is the angle, from 70 to 180 degrees. Marks stand at 1.41 for 90 degrees, 1.63 for 109.5 degrees, 1.73 for "
            "120 degrees and 2 for 180 degrees. Near 180 degrees the curve is steep.")
def lab_tip_distance(c):
    f = ph.Frame(c, (1.2, 2.06), (70, 190), box=(0, 0, 9.4, 5.8))
    f.axes("t/L", r"\theta", "", r"{}^\circ", [1.2, 1.4, 1.6, 1.8, 2.0], [80, 100, 120, 140, 160, 180], grid=False)
    for a in (90, 109.4712, 120):
        x = ratio(a)
        c.segment(f(x, angle(x - 1 / L)), f(x, angle(x + 1 / L)), color="muted", width=5.0)
    c.curve([f(ratio(a), a) for a in np.linspace(74, 180, 200)], color="ink", width=1.5)
    for a, words in ((90, "six, 90°"), (109.4712, "four, 109.5°"), (120, "three, 120°"), (180, "two, 180°")):
        c.point(f(ratio(a), a), r=3.0, color="accent")
        c.text(f(ratio(a), a), words, pos="left" if a == 180 else "above left", gap=7)
