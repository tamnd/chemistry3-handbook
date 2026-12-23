"""S1, Chapter 7, fig:stk-two-cans. The opening: two cans on a table, and the one large magnet in the hand of the grandfather."""

from _s1 import Art, ground, hand, page, person, shadow, table, teddy
from _s1_07 import can, magnet

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-07-two-cans", size=(FULL, 3.6), kind="story",
        alt="The grandfather stands behind a table with a big dark grey magnet in his hand. Two cans of shining metal stand on the table. The can on the left leans over and sticks to "
            "the magnet. The can on the right stands straight. Mai and Teddy look at the cans with open mouths.")
def two_cans(c):
    page(c, FULL, 3.6)
    ground(c, 0, 0, 13.46, 9.14)
    person(c, "mai", (1.75, 1.5), 0.74, left=(-1.0, 2.2), right=(1.3, 2.9), mood="o", look=(1, -0.8))
    teddy(c, (11.6, 2.9), 0.74, left=(-1.6, 2.2), right=(1.5, 1.6), mood="o")
    g = person(c, "grandfather", (6.9, 1.35), 0.74, left=(-0.95, 2.6), right=(1.25, 2.35), look=(-0.3, -1))
    table(c, 0.1, 13.36, 3.6, 3.0)
    a = Art(c, (4.4, 1.35), 1.0, turn=-13)
    shadow(Art(c, (4.85, 1.35)), 1.0)
    can(a, "steel", sign=False)
    b = Art(c, (7.75, 1.35), 1.0)
    shadow(b, 1.0)
    can(b, "aluminium", sign=False)
    magnet(Art(c, (6.15, 3.45), 0.95, turn=77))
    hand(g, "grandfather", (-0.62, 2.3))
