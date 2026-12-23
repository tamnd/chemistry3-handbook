"""S2, Chapter 7, fig:rai-up-in-the-box. The box, cut open. Dashed arrows go from the water up to the lid."""

from _s2 import CM, TABLE, Art, ground, page, shadow, teddy
from _s2_07 import rainbox
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-up-in-the-box", size=(FULL, 2.8), kind="drawing",
        alt="A clear box with a little water and a blue lid, cut open. Three dashed arrows go up from the water to the lid. Nothing else is in the air "
            "of the box. Teddy sits beside it and says with open mouth that he sees nothing.")
def up_in_the_box(c):
    page(c, FULL, 2.8)
    h = CM * 2.8 - 0.05
    ground(c, 0.05, 0.05, 13.41, h, floor=2.4, under=TABLE)
    a = Art(c, (5.0, 1.1), 2.1)
    shadow(a, 1.9, -0.03)
    rainbox(a, "cool", arrows=(-1.0, 0.0, 1.0))
    teddy(c, (11.4, 1.1), 0.66, mood="o")
