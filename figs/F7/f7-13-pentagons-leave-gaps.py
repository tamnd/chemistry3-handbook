"""F7, Chapter 13, fig:wlp-pentagons. Three pentagons round a point, and a floor of pentagons that repeats."""

import math

from _f7_13 import TILE_A, WRONG, floor, page, ring

from chb.figlib import FULL, figure


@figure("f7-13-pentagons-leave-gaps", size=(FULL, 2.35), kind="drawing",
        alt="On the left three regular pentagons share one corner, and a narrow gap of 36 degrees is left, too narrow for a fourth. On the right rows of pentagons that point up and down in turn, with thin grey rhombs between them.")
def f(c):
    page(c, FULL, 2.35)
    r = 1.15 / (2 * math.sin(math.radians(36)))
    o = (3.0, 3.1)
    for k in range(3):
        w = 90 + 18 + 54 + 108 * k
        m = (o[0] + r * math.cos(math.radians(w)), o[1] + r * math.sin(math.radians(w)))
        c.path(ring(5, r, w + 180, m), closed=True, color="ink", fill=TILE_A, width=1.0)
    c.circle(o, 0.06, color=None, fill="ink")
    c.arc(o, 1.0, 72, 108, color=WRONG, width=1.6)
    c.label((3.0, 4.42), r"36^\circ", pos="center", color=WRONG)
    c.text((3.0, 0.3), "three do not fill it, a fourth has no room", size="small")
    floor(c, "pentagons", (6.75, 0.75, 13.3, 5.8), 0.85, origin=(7.2, 0.9), ground="#9CA3AF")
    c.text((10.0, 0.3), "a floor with steps, and with gaps", size="small")
