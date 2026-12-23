"""S2, Chapter 6, fig:dew-leaky-can. A can with a hole."""

from _s2 import CM, TABLE, Art, floor, ground, page, spline
from _s2_06 import can_cut
from _s2_can import DRINK, DRINK_LINE, can

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-leaky-can", size=(FULL, 2.0), kind="drawing",
        alt=("A can with a small hole near its foot. Brown drink runs out of the hole and makes a brown puddle on the table. Beside it "
             "stands the same can, cut open. Only a little brown drink is left in it, up to the hole."))
def leaky_can(c):
    page(c, FULL, 2.0)
    b = (0.05, 0.05, CM * FULL - 0.05, CM * 2.0 - 0.05)

    ground(c, *b)
    floor(c, b, 1.6, under=TABLE)
    for x in (4.0, 9.4):
        a = Art(c, (x, 0.85), 1.25)
        a.shape(spline([(-1.9, 0.0), (-1.2, 0.25), (0.2, 0.28), (1.1, 0.16), (1.1, -0.1), (0.2, -0.3), (-1.1, -0.32)]), DRINK, DRINK_LINE, 1.1)
        if x < 5:
            can(a, hole=True)
        else:
            can_cut(a, level=0.8, hole=True)
