"""F7, Chapter 13, fig:wlp-short-step. A shortest step and its four turned copies, and the sum of two of them."""

import math

import numpy as np
from _f7_13 import STEP, TURN, WRONG, page

from chb.figlib import FULL, figure


@figure("f7-13-shortest-step-turned", size=(FULL, 2.3), kind="drawing",
        alt="On the left five arrows of the length 1 from one point, 72 degrees apart, like a starfish. On the right two of them with 144 degrees between them, one laid behind the other. Their sum is an arrow of the length 0.618, shorter than the circle with the radius 1.")
def f(c):
    page(c, FULL, 2.3)
    R = 2.2
    def way(k):
        w = math.radians(90 + 72 * k)
        return R * np.array([math.cos(w), math.sin(w)])
    o = np.array([3.2, 2.9])
    c.circle(tuple(o), R, color="light", width=1.0, dash="dashed")
    for k in range(5):
        c.arrow(tuple(o), tuple(o + way(k)), color=STEP if k == 0 else TURN, width=2.2)
    c.arc(tuple(o), 0.75, 90, 162, color="ink", width=1.0)
    c.label((2.62, 3.75), r"72^\circ", pos="center", size="small")
    c.text((3.2, 0.3), "one shortest step makes five", size="small")
    o = np.array([9.9, 2.9])
    c.circle(tuple(o), R, color="light", width=1.0, dash="dashed")
    a, b = way(1), way(4)
    a, b = way(0), way(2)
    c.arrow(tuple(o), tuple(o + a), color=STEP, width=2.2)
    c.arrow(tuple(o), tuple(o + b), color=TURN, width=2.2)
    c.arrow(tuple(o + a), tuple(o + a + b), color=TURN, width=1.4, dash="dashed")
    s = a + b
    assert abs(np.linalg.norm(s) / R - 2 * math.cos(math.radians(72))) < 1e-9
    c.arrow(tuple(o), tuple(o + s), color=WRONG, width=2.8)
    c.arc(tuple(o), 0.42, 90, 234, color="ink", width=1.0)
    c.label((8.95, 2.55), r"144^\circ", pos="center", size="small")
    c.text((8.45, 4.2), "0.618", size="small", color=WRONG)
    c.text((9.9, 0.3), "two of them add to a shorter one", size="small")
