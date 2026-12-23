"""S2, Chapter 2, fig:thw-coat-for-a-snowman. Two equal snowmen in the Sun, one of them in a coat."""

from _s2 import CM, Art, floor, page, the_sun, yard
from _s2_02 import SNOW, snowman

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-coat-for-a-snowman", size=(FULL, 2.9), kind="drawing",
        alt=("Two equal snowmen stand side by side on the snow in a yard, with the Sun over them. Both have a blue hat, a red scarf and a "
             "carrot nose. The left one is bare. The right one wears a thick purple coat with three buttons."))
def coat_for_a_snowman(c):
    page(c, FULL, 2.9)
    b = (0.05, 0.05, CM * FULL - 0.05, CM * 2.9 - 0.05)
    yard(c, b, 2.5)
    floor(c, b, 2.5, under=SNOW)
    the_sun(Art(c, (6.75, 6.0), 0.95))
    snowman(Art(c, (3.5, 0.75), 1.32))
    snowman(Art(c, (10.0, 0.75), 1.32), coat=True)
