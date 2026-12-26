"""F7, Chapter 3, fig:fbd-glove. A glove and a sock, their mirror pictures, and the pictures turned over."""

import math

import numpy as np
from _f7 import MIRROR, TURN, around
from _f7_01 import flat
from _f7_03 import DARK, PAPER, page, tag

from chb.figlib import FULL, figure

BACK, PALM = "#C9D6EA", "#F3E3C3"


def finger(x, y, lean, long, half=0.105):
    """The outline of a finger from its left foot over the tip to its right foot."""
    a = math.radians(lean)
    up, side = (math.sin(a), math.cos(a)), (math.cos(a), -math.sin(a))
    top = [(-half * math.cos(t), long + half * math.sin(t)) for t in np.linspace(0, math.pi, 9)]
    return [(x + s * side[0] + u * up[0], y + s * side[1] + u * up[1]) for s, u in [(-half, 0), *top, (half, 0)]]


GLOVE = [(-0.33, -1.0), (-0.33, -0.55), (-0.42, -0.2), *finger(-0.33, 0.1, -9, 0.5), *finger(-0.11, 0.18, -3, 0.62), *finger(0.11, 0.18, 3, 0.58), *finger(0.33, 0.1, 9, 0.42),
         (0.44, -0.12), *finger(0.52, -0.3, 48, 0.42), (0.33, -0.62), (0.33, -1.0)]
SOCK = [(-0.42, 0.95), (-0.42, -0.1), (-0.5, -0.45), (-0.42, -0.72), (-0.2, -0.82), (0.45, -0.82), (0.72, -0.72), (0.8, -0.52), (0.7, -0.32), (0.4, -0.2), (0.14, 0.02), (0.1, 0.3), (0.1, 0.95)]


@figure("f7-03-glove-and-sock", size=(FULL, 3.2), kind="drawing",
        alt="Two rows of three pictures. Upper row: a glove seen on its back, with a button on the cuff; its mirror picture, thumb on the other side, also with the button; the picture turned over has the right outline, but the palm is in front and the button is gone, red cross. Lower row: a sock, its mirror picture, and the picture turned over, which covers the first sock, green hook.")
def things(c):
    page(c, FULL, 3.2)
    for row, shape in enumerate((GLOVE, SOCK)):
        y = 6.05 - 3.55 * row
        for k, x in enumerate((2.0, 6.0, 11.0)):
            at = (x, y)
            c.path(flat(shape, at, 1.35, 0, k == 1), closed=True, color=DARK, fill=(PALM if k == 2 else BACK) if row == 0 else PAPER, width=1.3)
            if row == 0:
                c.path(flat([(-0.33, -0.72), (0.33, -0.72)], at, 1.35, 0, k == 1), color=DARK, width=0.9)
                if k < 2:
                    c.circle(flat([(0.0, -0.86)], at, 1.35)[0], 0.08, fill="#F6D776", color=DARK, width=0.8)
                    for s in (-0.2, 0.0, 0.2):
                        c.path(flat([(s, -0.25), (s, 0.05)], at, 1.35), color=DARK, width=0.7)
                else:
                    c.path(flat([(-0.25, -0.05), (0.0, -0.15), (0.28, -0.02)], at, 1.35), color=DARK, width=0.7)
                    c.path(flat([(0.05, -0.55), (0.0, -0.35), (0.3, -0.12)], at, 1.35), color=DARK, width=0.7)
            else:
                for h in (0.62, 0.78):
                    c.path(flat([(-0.42, h), (0.1, h)], at, 1.35, 0, k == 1), color=DARK, width=0.8)
        c.segment((4.0, y - 1.45), (4.0, y + 1.4), color=MIRROR, width=1.6, dash="dashed")
        around(c, (8.45, y - 0.25), 0.5, 200, -220, TURN, 1.7)
        c.text((8.45, y + 0.75), "turn over", size="small", color=TURN)
        tag(c, (12.75, y + 0.9), row == 1, 0.24)
    c.text((2.0, 0.3), "the thing", size="small")
    c.text((6.0, 0.3), "its picture", size="small")
    c.text((11.0, 0.3), "does it cover the thing?", size="small")
