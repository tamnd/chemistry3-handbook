"""F7, Chapter 1, fig:kal-order. Axes of the order 2, 3, 4 and 6 through windmills with as many blades, from the side and from the top."""

import math

from _f7 import TURN, around, mark, page
from _f7_01 import windmill

from chb.figlib import FULL, figure


@figure("f7-01-turn-of-order-n", size=(FULL, 2.7), kind="drawing",
        alt="Four windmills with 2, 3, 4 and 6 blades, each on an axis, from the side and from the top. The sign at the end of the axis is a lens, a triangle, a square and a hexagon. The smallest turns are 180, 120, 90 and 60 degrees.")
def order(c):
    page(c, FULL, 2.7)
    for k, n in enumerate((2, 3, 4, 6)):
        x = 1.75 + 3.32 * k
        c.segment((x, 3.95), (x, 5.05), color=TURN, width=1.4)
        windmill(c, (x, 5.05), 1.25, n, squash=0.34)
        c.segment((x, 5.05), (x, 6.1), color=TURN, width=1.4)
        mark(c, (x, 6.3), n, 0.17)
        windmill(c, (x, 2.35), 1.05, n)
        mark(c, (x, 2.35), n, 0.17)
        around(c, (x, 2.35), 1.22, 94, 360 / n - 8)
        c.label((x, 0.4), f"C_{{{n}}}\\quad {360 // n}^\\circ", pos="center", color=TURN)
    assert math.isclose(360 / 6, 60)
