"""O2, Chapter 12, fig:amn-wall. The free amine passes a wall of fat, the ion does not, and an ion fills the place of the one that left."""

import numpy as np
from _o2_12 import FAT, FILL, PAIR, PROTON, WATER, WRONG, _smooth, base, cross, lines, page, panel, tint, words

from chb.figlib import FULL, figure

H = 2.75


def wall(c, x, y0, y1, n=11):
    """A double layer of fat: round heads at both sides and two tails for each."""
    c.polygon([(x - 0.95, y0), (x + 0.95, y0), (x + 0.95, y1), (x - 0.95, y1)], color=None, fill=tint(FAT, 0.88), layer=FILL)
    step = (y1 - y0) / n
    for k in range(n):
        y = y0 + step * (k + 0.5)
        for s in (-1, 1):
            for d in (-0.09, 0.09):
                c.path([(x + s * (0.95 - 0.2 * j), y + d + (0.05 if j % 2 else -0.02)) for j in range(5)], color=tint(FAT, 0.35), width=0.8)
            c.circle((x + s * 1.05, y), 0.15, n=24, color=FAT, width=0.7, fill=tint(FAT, 0.6))


@figure("o2-12-wall-of-fat", size=(FULL, H), aspect="auto", kind="particles",
        alt="Water on the left and on the right, with a wall of fat between them. On the left many amines carry a proton and one is free. The free one passes the wall with an arrow. An ion turns back at the "
            "wall with a cross. A curved arrow shows that an ion on the left gives its proton away and becomes free.")
def pass_(c):
    page(c, FULL, H)
    y0, y1 = 0.95, 5.95
    panel(c, 0.1, y0, 5.6, y1, WATER, 0.93)
    panel(c, 7.86, y0, 13.36, y1, WATER, 0.93)
    wall(c, 6.73, y0, y1)
    words(c, 2.85, 6.4, "water", WATER)
    words(c, 10.6, 6.4, "water", WATER)
    words(c, 6.73, 6.4, "fat", FAT)
    base(c, 4.5, 4.7, r=0.3)
    c.path([(4.95, 4.7), (8.6, 4.7)], color=PAIR, width=1.8, arrow="->")
    base(c, 9.1, 4.7, r=0.3)
    c.path([(9.55, 4.7), (10.75, 4.7)], color=PROTON, width=1.0, arrow="<->")
    base(c, 11.3, 4.65, True, 0.3)
    base(c, 4.5, 2.15, True, 0.3)
    c.path([(4.95, 2.15), (5.3, 2.15)], color=WRONG, width=1.6)
    cross(c, 5.42, 2.15, 0.17)
    for x, y in ((0.8, 1.6), (1.9, 2.4), (3.1, 1.6), (0.85, 3.3), (2.1, 3.75)):
        base(c, x, y, True, 0.3)
    c.path(_smooth(np.array([(2.1, 4.3), (2.4, 4.72), (3.0, 4.88), (3.95, 4.8)])), color=PROTON, width=1.3, arrow="->")
    words(c, 2.0, 5.4, "a proton leaves", PROTON)
    words(c, 2.85, 0.42, "the ions are the store", PROTON)
    words(c, 10.6, 0.42, "a part takes a proton again", PROTON)
    lines(c, 10.7, 2.6, ("the free form", "is the door"), PAIR)
