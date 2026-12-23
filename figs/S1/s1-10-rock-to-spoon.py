"""S1, Chapter 10, fig:frm-rock-to-spoon. A red rock, a furnace, and a spoon of metal."""

from _s1 import Art, page, person, strip, thing
from _s1_10 import floor, furnace, hat, redrock

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-rock-to-spoon", size=(FULL, 2.6), kind="story",
        alt="Three pictures. One: a dark red rock with bands. Two: a worker with a hood and a clear shield before the face stands far from a great furnace "
            "with a fire in it. Three: a shiny metal spoon.")
def rock_to_spoon(c):
    page(c, FULL, 2.6)
    b1, b2, b3 = strip(c, 3, FULL, 2.6)
    for b in (b1, b2, b3):
        floor(c, b, 1.3)
    redrock(Art(c, ((b1[0] + b1[2]) / 2, 0.95), 1.0), 1.5)
    furnace(Art(c, (b2[0] + 1.35, 0.85), 0.8), brick="#8C94A0", line="#3F4650")
    p = person(c, "smelter", (b2[0] + 3.4, 0.8), 0.5, left=(-1.0, 2.0), right=(1.0, 2.0), mood="calm", look=(-0.9, 0))
    hat(p, "smelter")
    thing(Art(c, ((b3[0] + b3[2]) / 2, 0.95), 1.8), "spoon", "metal")
