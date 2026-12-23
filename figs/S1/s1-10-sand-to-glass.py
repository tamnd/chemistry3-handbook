"""S1, Chapter 10, fig:frm-sand-to-glass. Sand, a very hot fire in a glass house, and a drinking glass."""

from _s1 import Art, page, person, strip, thing
from _s1_10 import floor, furnace, hat, sandheap

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-sand-to-glass", size=(FULL, 2.6), kind="story",
        alt="Three pictures. One: a heap of pale sand. Two: a worker with a hood and a clear shield before the face stands behind a yellow line on the "
            "floor, away from a furnace with a fire in it. Three: a clear drinking glass.")
def sand_to_glass(c):
    page(c, FULL, 2.6)
    b1, b2, b3 = strip(c, 3, FULL, 2.6)
    for b in (b1, b2, b3):
        floor(c, b, 1.3)
    sandheap(Art(c, ((b1[0] + b1[2]) / 2, 0.95), 1.0), 1.6)
    furnace(Art(c, (b2[0] + 1.12, 1.0), 0.62))
    Art(c).stroke([(b2[0] + 2.55, 1.25), (b2[0] + 2.75, 0.12)], "#D6A419", 4.0, soft=False)
    p = person(c, "smelter", (b2[0] + 3.65, 0.75), 0.35, left=(-1.0, 2.0), right=(1.0, 2.0), look=(-0.9, 0))
    hat(p, "smelter")
    thing(Art(c, ((b3[0] + b3[2]) / 2, 0.95), 2.1), "glass", "glass")
