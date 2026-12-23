"""S2, Chapter 7, fig:rai-rain-in-a-box. The opening: a clear box on a table, drops under its lid, and one that falls."""

from _s2 import CM, TABLE, Art, ground, page, person, shadow, towel
from _s2_07 import JOINED, rainbox
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-rain-in-a-box", size=(FULL, 3.0), kind="drawing",
        alt="A clear plastic box with a lid stands on a towel on a table. A little water is in it. Many drops hang under the lid, and one drop falls. "
            "Mai on the left and Sam on the right look at it from the side. Nothing is over the box.")
def rain_in_a_box(c):
    page(c, FULL, 3.0)
    h = CM * 3.0 - 0.05
    ground(c, 0.05, 0.05, 13.41, h)
    person(c, "mai", (1.75, 0.9), 0.78, left=None, right=None, look=(1, -0.3), mood="o")
    person(c, "sam", (11.7, 0.9), 0.78, left=None, right=None, look=(-1, -0.3))
    ground(c, 0.05, 0.05, 13.41, h, floor=2.6, wall=None, under=TABLE)
    a = Art(c, (6.73, 1.5), 1.55)
    shadow(a, 2.1, -0.16)
    towel(a, 2.15)
    rainbox(a, "cool", JOINED, [(0.8, 1.15, 0.17)], ring=-0.35)
