"""F1, Chapter 8, fig:vec-sum-lengths. Two arrows of the lengths 3 and 2 at four angles, and the length of their sum."""

import math

import numpy as np
from _f1_08 import FIRST, SECOND, SUM

from chb.figlib import FULL, figure

CASES = ((0, "5.00"), (60, "4.36"), (120, "2.65"), (180, "1.00"))


@figure("f1-08-sum-lengths", size=(FULL, 1.55), panels=4, kind="drawing",
        alt="Four pictures of an arrow of 3 centimetres and an arrow of 2 centimetres, tip to tail, with their sum in green. At 0 degrees "
            "the sum is 5.00 long, at 60 degrees 4.36, at 120 degrees 2.65 and at 180 degrees 1.00.")
def sum_lengths(*panels):
    k = 0.5
    for c, (angle, length) in zip(panels, CASES, strict=True):
        c.fixed = 1.0
        t = math.radians(angle)
        a, b = np.array([3.0, 0]), np.array([2 * math.cos(t), 2 * math.sin(t)])
        assert f"{np.linalg.norm(a + b):.2f}" == length
        flat = angle in (0, 180)
        up = np.array([0, 0.34]) if angle == 180 else np.zeros(2)
        x = -k * (a + b)[0] / 2 if angle < 180 else -k * 1.5
        z = np.array([x, 0.15])
        c.arrow(tuple(z), tuple(z + k * a), color=FIRST, width=1.8)
        c.arrow(tuple(z + k * a + up), tuple(z + k * (a + b) + up), color=SECOND, width=1.8)
        low = np.array([0, -0.34]) if flat else np.zeros(2)
        c.arrow(tuple(z + low), tuple(z + k * (a + b) + low), color=SUM, width=2.4)
        middle = z + low + k * (a + b) / 2
        c.text(tuple(middle), length, pos="below" if flat else "above left", gap=5 if flat else 3, color=SUM)
        c.view(-1.45, 1.45, -0.65, 1.35)
        c.caption = f"{angle}°"
