"""F7, Chapter 7, fig:apt-dice. Two dice with the faces 1, 2 and 3 round one corner in opposite senses."""

import math

import numpy as np
from _f7_07 import DARK, page, spot3

from chb.figlib import WIDE, figure

PIPS = {1: [(0, 0)], 2: [(-0.5, 0.5), (0.5, -0.5)], 3: [(-0.55, 0.55), (0, 0), (0.55, -0.55)]}
SHADES = {2: "#FFFFFF", 0: "#EEF2F7", 1: "#D5DEE9"}


def die(c, v, numbers):
    """A cube with the numbers on its faces towards x, y and z."""
    for axis, n in enumerate(numbers):
        e, a, b = np.eye(3)[axis], np.eye(3)[(axis + 1) % 3], np.eye(3)[(axis + 2) % 3]
        c.path([spot3(e + s * a + t * b, v)[0] for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))], closed=True, color=DARK, fill=SHADES[axis], width=1.2)
        for s, t in PIPS[n]:
            ring = [spot3(e + (s + 0.17 * math.cos(u)) * a + (t + 0.17 * math.sin(u)) * b, v)[0] for u in np.linspace(0, 2 * math.pi, 30)]
            c.path(ring, closed=True, color=DARK, fill=DARK, width=0.5)


@figure("f7-07-problem-dice-in-the-shop", size=(WIDE, 2.0), kind="drawing",
        alt="Two dice seen on the corner where the faces 1, 2 and 3 meet. The 1 is on top of both. In the first die the 2 is at the left and the 3 at the right. In the second die the 3 is at the left and the 2 at the right.")
def dice(c):
    page(c, WIDE, 2.0)
    die(c, (-45, 34, 1.15, (2.9, 2.85)), (2, 3, 1))
    die(c, (-45, 34, 1.15, (7.9, 2.85)), (3, 2, 1))
    c.text((2.9, 0.35), "shop A")
    c.text((7.9, 0.35), "shop B")
