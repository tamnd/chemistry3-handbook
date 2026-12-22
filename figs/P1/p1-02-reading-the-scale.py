"""P1, Chapter 2, fig:mol-reading-the-scale. How to read 4.8 mL on a barrel that stands on its head."""

import numpy as np
from _p1_02 import MARK, tint

from chb.figlib import WIDE, figure

READ, ERROR = 4.8, 0.1
FIRST, LAST = 3.7, 5.6                        # mL, the part of the scale in the picture
STEP = 0.2                                    # mL, from mark to mark on a barrel of 10 mL


def y(v):
    return -4.2 * v


@figure("p1-02-reading-the-scale", size=(WIDE, 2.7), kind="apparatus",
        alt="A close view of the barrel. Its numbers grow downwards: 4 above, 5 below, with four short marks between "
            "them. Gas is above and water below. The surface of the water is curved, and its lowest point is at the "
            "last mark before 5, which is 4.8 mL. A band shows 0.1 mL on each side.")
def reading_the_scale(c):
    w = 3.6
    xs = np.linspace(-w, w, 60)
    surface = [(x, y(READ) + 0.62 * (abs(x) / w) ** 2.6) for x in xs]
    c.path([*surface, (w, y(LAST)), (-w, y(LAST))], color=None, closed=True, fill=tint("accent", 0.82))
    c.polygon([(-w, y(READ - ERROR)), (w, y(READ - ERROR)), (w, y(READ + ERROR)), (-w, y(READ + ERROR))], color=None,
              fill=tint(MARK, 0.72))
    c.path(surface, color="accent", width=1.6)
    for s in (-1, 1):
        c.segment((s * w, y(FIRST)), (s * w, y(LAST)), width=2.2)
    for k in range(round(FIRST / STEP + 0.49), round(LAST / STEP) + 1):
        v, long = k * STEP, k % 5 == 0
        c.segment((w, y(v)), (w - (2.0 if long else 1.1), y(v)), width=1.0)
        if long:
            c.label((w - 2.0, y(v)), str(round(v)), pos="left")
    c.segment((-6.4, y(READ)), (1.2, y(READ)), color=MARK, width=1.1, dash="dashed")
    c.text((-6.4, y(READ)), "your eye", pos="left", color=MARK)
    c.text((-1.6, y(4.15)), "gas")
    c.text((-1.6, y(5.3)), "water")
    c.brace((w + 0.35, y(READ - ERROR)), (w + 0.35, y(READ + ERROR)), "4.8 \\pm 0.1\\ \\mathrm{mL}")
