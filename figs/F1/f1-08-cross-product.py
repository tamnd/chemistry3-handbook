"""F1, Chapter 8, fig:vec-cross-product. Two arrows on the floor, the area between them, and the upright arrow, at three angles."""

import math

import numpy as np
from _f1_08 import FIRST, SECOND, SUM, Stage

from chb.figlib import FULL, figure, tint


@figure("f1-08-cross-product", size=(FULL, 2.0), panels=3, kind="drawing",
        alt="Three drawings of a floor with the arrow a of the length 3 and the arrow b of the length 2. The angle between them is 30, "
            "90 and 150 degrees. A grey parallelogram lies between them. An upright arrow has the length 3, 6 and 3.")
def cross_product(*panels):
    for c, deg in zip(panels, (30, 90, 150), strict=True):
        t = math.radians(deg)
        a, b = np.array([3.0, 0, 0]), np.array([2 * math.cos(t), 0, -2 * math.sin(t)])     # y is up, z comes to the eye
        n = np.cross(a, b)
        assert round(float(n[1]), 6) == round(6 * math.sin(t), 6)
        s = Stage(c, turn=-24, tilt=34, scale=0.56)
        o = np.zeros(3)
        s.face([o, a, a + b, b], fill=tint("#6B7280", 0.8), color="muted", width=0.6, lift=-9)
        s.arrow(o, a, color=FIRST)
        s.arrow(o, b, color=SECOND)
        s.arrow(o, 0.5 * n, color=SUM, width=2.2)          # half the length, so that the picture stays low
        s.show()
        c.label(s.at(a), r"\mathbf{a}", pos="below", gap=4, color=FIRST)
        c.label(s.at(b), r"\mathbf{b}", pos="above right" if deg < 100 else "left", gap=3, color=SECOND)
        c.label(s.at(0.5 * n), r"\mathbf{a}\times\mathbf{b}", pos="above", gap=3, color=SUM)
        c.view(-1.4, 2.7, -1.05, 2.0)
        c.caption = f"{deg}°: 3 × 2 × sin {deg}° = {6 * math.sin(t):.0f}"
