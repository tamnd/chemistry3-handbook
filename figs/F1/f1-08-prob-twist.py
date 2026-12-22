"""F1, Chapter 8, fig:vec-prob-twist. Three chains A-B-C-D, seen along the middle bond, with a dial of 15 degrees."""

import math

import numpy as np
from _f1_08 import FIRST, SECOND, twist

from chb.figlib import FULL, figure

ANGLES = (60, -45, 135)
assert round(twist([(1, 0, 0), (0, 0, 0), (0, 0, 1), (-1, 1, 1)])) == 135 and round(twist([(1, 0, 0), (0, 0, 0), (0, 0, 1), (1, -1, 1)])) == -45


def on(angle, r):
    """A point at an angle with the clock from the top."""
    return r * math.sin(math.radians(angle)), r * math.cos(math.radians(angle))


@figure("f1-08-prob-twist", size=(FULL, 2.0), panels=3, kind="drawing",
        alt="Three views along a bond, each with a dial that has a mark every 15 degrees. A stands in front at the top. "
            "In the first picture D is four marks to the right of A, in the second three marks to the left, and in the third nine marks to the right.")
def prob_twist(*panels):
    for c, angle in zip(panels, ANGLES, strict=True):
        c.fixed = 1.0
        for a in range(0, 360, 15):
            c.segment(on(a, 1.2), on(a, 1.3 if a % 45 else 1.38), color="muted", width=0.8)
        c.circle((0, 0), 0.34, color="ink", width=1.0)
        c.segment(on(angle, 0.34), on(angle, 1.1), color=SECOND, width=2.2)
        c.segment((0, 0), on(0, 1.1), color=FIRST, width=2.2)
        c.point((0, 0), r=2.2)
        c.text(on(0, 1.38), "A", pos="above", gap=3, color=FIRST)
        c.text(on(angle, 1.62), "D", pos="center", color=SECOND)
        c.view(-1.85, 1.85, -1.6, 1.85)
