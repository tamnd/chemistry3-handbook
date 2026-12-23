"""S2, Chapter 6, fig:dew-balance-with-can. The can on a balance, first dry and later with drops."""

from _s2 import Art, page, strip
from _s2_06 import balance, stones
from _s2_can import can

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-balance-with-can", size=(FULL, 2.1), kind="drawing",
        alt=("Two pictures of a balance with two pans. One: the dry can stands on the left and three stones lie on the right, and both "
             "sides are level. Two: the can is full of clear drops, and its side is lower than the side with the stones."))
def balance_with_can(c):
    page(c, FULL, 2.1)
    for (x0, y0, x1, _), wet in zip(strip(c, 2, FULL, 2.1, top=1.3), (0.0, 0.7), strict=True):
        balance(Art(c, ((x0 + x1) / 2 + 0.2, y0 + 0.65), 1.12), -7 if wet else 0, left=lambda q, k=wet: can(q, wet=k), right=stones, s=0.6)
