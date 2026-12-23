"""F7, Chapter 1, fig:kal-cube-axes. A cube with one axis of each kind: through faces, through corners, through edges."""

import math

from _f7 import TURN, axis, page
from _f7_01 import box

from chb.figlib import FULL, figure

KINDS = (((0, 1, 0), 4, 1.0, "3 axes through faces"), ((1, 1, 1), 3, math.sqrt(3), "4 axes through corners"), ((1, 0, 1), 2, math.sqrt(2), "6 axes through edges"))


@figure("f7-01-axes-of-the-cube", size=(FULL, 2.2), kind="drawing",
        alt="Three cubes that one can see through. In the first an axis with a square goes through the middles of the top and the bottom. In the second an axis with a triangle goes through two opposite corners. In the third an axis with a lens goes through the middles of two opposite edges.")
def axes(c):
    page(c, FULL, 2.2)
    for k, (way, n, reach, words) in enumerate(KINDS):
        v = (24, 22, 0.98, (2.3 + 4.4 * k, 3.05))
        rod = axis(c, way, n, *v, half=reach + 0.6, both=True, clear=0)
        box(c, (1, 1, 1), v, faces=False, more=rod)
        c.text((v[3][0], 0.35), words, color=TURN)
    assert 3 * 3 + 4 * 2 + 6 + 1 == 24
