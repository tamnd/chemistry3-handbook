"""S2, Chapter 6, fig:dew-drops-grow. Drops grow on a cold can until one runs down."""

from _s2 import Art, page, strip
from _s2_can import can, ring

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-drops-grow", size=(FULL, 2.1), kind="drawing",
        alt=("Three pictures of one cold can on a table. One: many small clear drops. Two: the drops are larger. Three: the drops are "
             "large, one runs down, and the can stands in a wet ring."))
def drops_grow(c):
    page(c, FULL, 2.1)
    for (x0, y0, x1, _), wet in zip(strip(c, 3, FULL, 2.1, top=1.7), (0.15, 0.6, 1.0), strict=True):
        a = Art(c, ((x0 + x1) / 2, y0 + 0.75), 1.32)
        if wet == 1.0:
            ring(a, 1.15)
        can(a, wet=wet)
