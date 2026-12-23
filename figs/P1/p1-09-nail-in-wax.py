"""P1, Chapter 9, fig:bon-nail-in-wax. The long molecules of wax before and after a nail goes in: they move, and none breaks."""

import numpy as np
from _p1_09 import MARK, tint

from chb.figlib import FULL, figure

N, STEP, UP = 13, 0.17, 0.085                        # carbon atoms of one chain, and the zigzag of the drawing
LONG = (N - 1) * STEP


def chain(c, x, y, slope=0.0, color=MARK):
    """One molecule as a zigzag that starts at (x, y) and goes to the right, turned by slope (radians)."""
    k = np.arange(N)
    u, v = k * STEP, UP * (k % 2 * 2 - 1)
    pts = np.stack([x + u * np.cos(slope) - v * np.sin(slope), y + u * np.sin(slope) + v * np.cos(slope)], axis=1)
    c.path(pts, color=color, width=1.3)
    for p in (pts[0], pts[-1]):
        c.point(p, r=1.3, color=color)


@figure("p1-09-nail-in-wax", size=(FULL, 2.2), panels=2, kind="particles",
        alt="Left, a pile of zigzag lines, the molecules of wax, in five rows with small gaps between them. Right, a "
            "wedge, the tip of a fingernail, has gone in from above. The lines beside it have moved apart and tilt down along "
            "the wedge. Each line still has all its corners and is in one piece.")
def nail_in_wax(a, b):
    for c in (a, b):
        c.view(-3.1, 3.1, -1.45, 2.1)
        c.polygon([(-2.7, -1.4), (2.7, -1.4), (2.7, 1.05), (-2.7, 1.05)] if c is a else
                  [(-2.7, -1.4), (2.7, -1.4), (3.05, 1.15), (0.85, 1.25), (0, -0.55), (-0.85, 1.25), (-3.05, 1.15)],
                  fill=tint(MARK, 0.93), color="none", width=0)
    for i in range(5):
        y = 0.8 - 0.48 * i
        for x in (-LONG - 0.2, 0.2):
            chain(a, x, y)
        gap = max(0.0, 0.47 * (y + 0.55)) + 0.2
        tilt = 0.10 * max(0.0, y + 0.55) + (0.03 if i > 2 else 0)
        chain(b, gap, y - (0.12 if i < 3 else 0.05), tilt)
        chain(b, -gap - LONG * np.cos(tilt), y - (0.12 if i < 3 else 0.05) + LONG * np.sin(tilt), -tilt)
    b.polygon([(-1.05, 1.95), (1.05, 1.95), (0, -0.5)], fill="light", color="ink", width=1.0)
    b.arrow((0, 1.75), (0, 0.6), color="ink", width=1.6)
    a.caption = "wax before"
    b.caption = "a nail goes in"
