"""P7, Chapter 1, fig:mob-length-and-area. One liquid in three boxes: twice the way, twice the area."""

from _p7 import METAL, STRUT, page, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

KAPPA = 1.0


def resistance(length, area):
    return length / (KAPPA * area)


assert resistance(2, 1) == 2 * resistance(1, 1) and resistance(1, 2) == resistance(1, 1) / 2


@figure("p7-01-length-and-area", size=(FULL, 2.1), kind="drawing",
        alt="Three blocks of the same liquid between two plates. The first has the length l and the area A, and the "
            "resistance R. The second is twice as long and has the resistance 2 R. The third has twice the area and the "
            "resistance R over 2.")
def boxes(c):
    page(c, FULL, 2.1)
    dx, dy = 0.42, 0.32
    for x0, w, h, length, area, r in ((0.6, 2.0, 1.1, "l", "A", "R"), (4.2, 4.0, 1.1, "2l", "A", "2R"), (10.1, 2.0, 2.2, "l", "2A", "R/2")):
        y0, x1 = 1.75, x0 + w
        c.path([(x0, y0), (x1, y0), (x1, y0 + h), (x0, y0 + h)], closed=True, color=None, fill=tint("#1F6FB8", 0.82), layer=BACK)
        c.path([(x0, y0 + h), (x1, y0 + h), (x1 + dx, y0 + h + dy), (x0 + dx, y0 + h + dy)], closed=True, color=None, fill=tint("#1F6FB8", 0.9), layer=BACK)
        for x in (x0, x1):
            c.path([(x, y0), (x + dx, y0 + dy), (x + dx, y0 + h + dy), (x, y0 + h)], closed=True, width=0.9, fill=tint(METAL, 0.4))
        c.label((x1 + dx, y0 + h / 2 + dy), area, pos="right", gap=3)
        ph.dimension(c, (x0, y0), (x1, y0), length, offset=-0.35)
        c.text(((x0 + x1) / 2, 0.45), STRUT + "resistance $" + r + "$")
