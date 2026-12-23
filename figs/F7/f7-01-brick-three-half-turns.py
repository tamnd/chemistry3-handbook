"""F7, Chapter 1, fig:kal-brick. A brick and its three axes of order 2."""

from _f7 import axis, page
from _f7_01 import box

from chb.figlib import FULL, figure

HALF = (1.25, 0.42, 0.7)


@figure("f7-01-brick-three-half-turns", size=(FULL, 1.9), kind="drawing",
        alt="Three times the same brick. A blue axis goes through the middles of the top and the bottom, then of the left and the right end, then of the front and the back. At the end of each axis stands a small lens, the sign for order two.")
def brick(c):
    page(c, FULL, 1.9)
    for k, way in enumerate(((0, 1, 0), (1, 0, 0), (0, 0, 1))):
        v = (32, 24, 0.95, (2.35 + 4.4 * k, 2.4))
        reach = HALF[way.index(1)]
        rod = axis(c, way, 2, *v, half=reach + 0.85, both=True, clear=0)
        box(c, HALF, v, hidden=False, more=[(z - 0.5 if z < 0 else z, d) for z, d in rod if abs(z) > 0.0])
