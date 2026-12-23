"""S2, Chapter 6, fig:dew-the-trial. The opening: the trial of the can."""

from _s2 import CM, TABLE, WATER, WATER_EDGE, Art, floor, ground, page, person, spline, teddy
from _s2_06 import reach
from _s2_can import can

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-the-trial", size=(FULL, 3.3), kind="story",
        alt=("A cold drink can stands on a table in a wet ring. Its outside is full of clear drops. On the left sits Teddy with the white "
             "curls of a judge, and he points at the can. On the right stands Mai. She holds her hand in front of the can."))
def the_trial(c):
    page(c, FULL, 3.3)
    b = (0.05, 0.05, CM * FULL - 0.05, CM * 3.3 - 0.05)

    ground(c, *b)
    a = person(c, "mai", (10.5, 0.9), 0.82, left=None, right=(1.0, 1.75), look=(-1, -0.3), mood="flat", legs=False)
    floor(c, b, 2.7, under=TABLE)
    t = teddy(c, (3.1, 1.2), 0.98, left=(-1.6, 1.0), right=(2.0, 2.0), mood="flat")
    for x, y in ((-1.28, 3.2), (-1.36, 3.6), (-1.3, 4.0), (-1.05, 4.38), (-0.68, 4.62), (-0.24, 4.74), (0.24, 4.74), (0.68, 4.62), (1.05, 4.38), (1.3, 4.0), (1.36, 3.6), (1.28, 3.2)):
        t.dot((x, y), 0.27, "#F4F6F8", "#8D95A0", 1.1)          # the white curls of a judge
    d = Art(c, (7.0, 1.2), 1.35)
    d.shape(spline([(-1.45, 0.0), (-0.9, 0.3), (0.2, 0.33), (1.2, 0.24), (1.4, -0.05), (0.8, -0.3), (-0.3, -0.33), (-1.2, -0.22)]), WATER, WATER_EDGE, 1.2)
    can(d, wet=1.0)
    reach(a, "mai", -1, (8.75, 3.0), (8.45, 3.2))
