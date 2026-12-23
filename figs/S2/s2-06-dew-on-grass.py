"""S2, Chapter 6, fig:dew-dew-on-grass. Drops on the grass on a clear morning."""

from _s2 import CM, SKY, Art, floor, ground, page, the_sun
from _s2_06 import dewy_grass

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-dew-on-grass", size=(FULL, 2.2), kind="drawing",
        alt=("Blades of grass from near, early in the morning. The sky is clear, and the Sun stands low. Clear round drops sit on each "
             "blade."))
def dew_on_grass(c):
    page(c, FULL, 2.2)
    b = (0.05, 0.05, CM * FULL - 0.05, CM * 2.2 - 0.05)

    ground(c, *b, wall=SKY)
    the_sun(Art(c, (11.4, 2.7), 0.95))
    floor(c, b, 1.6, under="#A9D69A")
    dewy_grass(Art(c, (0, 0.9), 1.0), 0.9, 12.6, h=3.7, n=30)
