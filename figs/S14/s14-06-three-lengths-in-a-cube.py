"""S14, Chapter 6, fig:shp-three-lengths-in-a-cube. The cube with edge 1, C in its middle, and the triangle of C and two H."""

import math

import numpy as np
from _s14 import SHARED, page
from _s14_06 import CORNERS, cube

from chb.figlib import FULL, elements, figure, tint

HH, CH = math.sqrt(2), math.sqrt(3) / 2
assert f"{HH:.3f} {CH:.3f} {2 * CH:.3f}" == "1.414 0.866 1.732"
assert round(2 * math.degrees(math.asin(HH / 2 / CH)), 1) == 109.5


@figure("s14-06-three-lengths-in-a-cube", size=(FULL, 2.0), kind="molecule-3d",
        alt="Left, a cube with edge 1, with C in the middle and H at two corners that lie across the top face. Right, the triangle of C and "
            "the two H. Its sides are 0.866, 0.866 and 1.414, the angle at C is theta, and a dashed line cuts the triangle into two halves "
            "with right angles.")
def lengths(c):
    page(c, FULL, 2.0)
    put = cube(c, 1.35, {"turn": 24.0, "tilt": 20.0, "at": (2.9, 2.55), "scale": 1.0}, dots=False)
    middle, two = put((0, 0, 0)), [put(p) for p in CORNERS[:2]]
    c.path([middle, *two], closed=True, fill=tint(SHARED, 0.82), color=None, opacity=0.8)
    c.segment(*two, color=SHARED, width=1.6)
    for q in two:
        c.segment(middle, q, width=1.8)
        elements.atom(c, q, "H", 0.25)
    elements.atom(c, middle, "C", 0.27)
    c.label((put((1, -1, 1)) + put((-1, -1, 1))) / 2, "1", pos="below")
    c.label((put((1, -1, 1)) + put((1, -1, -1))) / 2, "1", pos="right")
    c.label((put((1, 1, 1)) + put((1, -1, 1))) / 2, "1", pos="right")
    c.arrow((5.5, 2.6), (6.3, 2.6), width=1.4)
    k, x, y = 3.55, 9.9, 1.15                                   # the triangle with C below
    high = math.sqrt(CH ** 2 - (HH / 2) ** 2)
    a, b, m, o = (x - k * HH / 2, y + k * high), (x + k * HH / 2, y + k * high), (x, y + k * high), (x, y)
    c.polygon([o, a, b], fill=tint(SHARED, 0.86), color=None)
    c.segment(a, b, color=SHARED, width=1.6)
    c.segment(o, a, width=1.8)
    c.segment(o, b, width=1.8)
    c.helper(o, m)
    c.right_angle(m, a, o)
    c.angle(o, b, a, r=17)
    c.label((x + 0.3, y + 0.88), r"\theta", pos="center")
    c.label((x, m[1] + 0.12), "1.414", pos="above", gap=3)
    c.label(np.mean([o, a], axis=0), "0.866", pos="below left")
    c.label(np.mean([o, b], axis=0), "0.866", pos="below right")
    c.label(np.mean([m, b], axis=0), "0.707", pos="below", size="footnotesize", color="mutedtext")
    elements.atom(c, a, "H", 0.25)
    elements.atom(c, b, "H", 0.25)
    elements.atom(c, o, "C", 0.27)
