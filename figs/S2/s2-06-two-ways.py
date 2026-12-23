"""S2, Chapter 6, fig:dew-two-ways. The way of the puddle and the way back."""

from _s2 import CM, TABLE, Art, away, floor, ground, page, pool, rim, yard
from _s2_can import can, onto, ring

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-two-ways", size=(FULL, 2.6), kind="drawing",
        alt=("Two pictures. Left: a puddle in a yard, and three dashed arrows go up from it into the air. The word is evaporates. Right: a "
             "cold can with drops on a table, and dashed arrows go from the air to the can. The word is condenses."))
def two_ways(c):
    page(c, FULL, 2.6)
    b = (0.05, 0.05, 6.6, CM * 2.6 - 0.05)
    yard(c, b, 2.6)
    pool(Art(c, (3.3, 1.4), 2.3), rim())
    for x, y in ((1.9, 1.7), (3.3, 2.0), (4.7, 1.7)):
        away(Art(c), (x, y), h=2.9)
    Art(c).word((3.3, 5.85), "evaporates")
    b = (6.85, 0.05, CM * FULL - 0.05, CM * 2.6 - 0.05)
    ground(c, *b)
    floor(c, b, 2.0, under=TABLE)
    a = Art(c, (10.1, 0.9), 1.22)
    ring(a)
    can(a, wet=0.8)
    for p, q in (((7.4, 4.9), (8.95, 3.4)), ((7.3, 3.1), (8.9, 2.3)), ((12.85, 4.9), (11.25, 3.4)), ((12.9, 3.1), (11.3, 2.3))):
        onto(Art(c), p, q)
    Art(c).word((10.1, 5.85), "condenses")
