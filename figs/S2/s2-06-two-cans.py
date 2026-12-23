"""S2, Chapter 6, fig:dew-two-cans. A can from the refrigerator and a can from the cupboard."""

from _s2 import CM, TABLE, Art, box, floor, ground, page, thing
from _s2_06 import COOL
from _s2_can import can, ring
from _s2_fridge import fridge

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-two-cans", size=(FULL, 2.7), kind="drawing",
        alt=("Two pictures side by side. Left: behind a table stands a refrigerator with its lower door open, and on the table stands a can "
             "in a wet ring, full of clear drops. Right: behind the table hangs a wooden cupboard with a jar and a cup, and the same can on "
             "the table is dry."))
def two_cans(c):
    page(c, FULL, 2.7)
    for k in (0, 1):
        x = 0.05 + 6.8 * k
        b = (x, 0.05, x + 6.56, CM * 2.7 - 0.05)
        ground(c, *b, wall="#FFF6E3" if k else COOL)
        if k == 0:
            fridge(Art(c, (x + 2.75, 0.75), 0.92), cold="open")
        else:
            a = Art(c)
            a.shape(box(x + 0.5, 2.3, x + 3.6, 6.3, 0.08), "#C98B4E", "#7A4B22", 1.4)
            a.shape(box(x + 0.7, 2.5, x + 3.4, 6.1, 0.05), "#F3DDBC", "#7A4B22", 1.0)
            a.stroke([(x + 0.7, 4.25), (x + 3.4, 4.25)], "#7A4B22", 2.6, soft=False)
            thing(Art(c, (x + 1.4, 4.3), 0.72), "jar", "pottery")
            thing(Art(c, (x + 2.55, 4.3), 0.72), "cup", "pottery")
            thing(Art(c, (x + 2.0, 2.55), 0.95), "bowl", "wood")
        floor(c, b, 1.75, under=TABLE)
        a = Art(c, (x + 5.0, 0.75), 1.3)
        if k == 0:
            ring(a)
        can(a, wet=0.0 if k else 0.85)
