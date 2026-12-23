"""S2, Chapter 10, fig:wtr-in-and-out. Water goes out as sweat, and Sam drinks."""

from _s2 import Art, floor, hand, page, person, strip
from _s2_10 import cup, forehead, running_legs

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-10-in-and-out", size=(FULL, 3.0), kind="drawing",
        alt="Two pictures. One: Sam runs, and drops of sweat stand on his face. Two: Sam stands and drinks water from a yellow cup.")
def in_and_out(c):
    page(c, FULL, 3.0)
    one, two = strip(c, 2, FULL, 3.0)
    floor(c, one, 1.2)
    floor(c, two, 1.2)
    at = (one[0] + 3.5, one[1] + 0.6)
    running_legs(Art(c, at, 0.95))
    a = person(c, "sam", at, 0.95, left=(-1.75, 2.7), right=(1.75, 3.2), look=(0.8, 0), legs=False)
    forehead(a)
    for y, w in ((4.4, 0.9), (3.4, 0.7), (2.5, 0.9)):
        Art(c, (one[0] + 0.45, one[1] + y)).stroke([(0, 0), (w, 0)], "#7E93A6", 2.0, soft=False)
    a = person(c, "sam", (two[0] + 3.3, two[1] + 0.6), 0.95, right=(1.0, 4.1), mood="o", look=(0.4, -0.8))
    cup(a.sub((0.62, 4.25), 0.85, 38))
    hand(a, "sam", (0.92, 4.08))
