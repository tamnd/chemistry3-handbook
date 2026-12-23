"""S1, Chapter 6, fig:flo-pumpkin-and-spoon. The bet: a huge pumpkin, a small spoon and a tub of water."""

from _s1 import CM, Art, ground, hand, page, person, spoon, table, towel
from _s1_06 import pumpkin, tub

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-pumpkin-and-spoon", size=(FULL, 3.5), kind="story",
        alt="Sam stands on the floor beside a table and holds up a small metal spoon. The grandfather stands behind the table and holds a huge orange pumpkin in both hands. On the table stands a clear tub with water.")
def pumpkin_and_spoon(c):
    page(c, FULL, 3.5)
    ground(c, 0.05, 0.05, CM * FULL - 0.05, CM * 3.5 - 0.05, floor=2.2)
    g = person(c, "grandfather", (9.9, 1.0), 0.72, left=(-1.32, 3.0), right=(1.32, 3.0), look=(-1, -0.2))
    table(c, 4.3, 13.0, 3.0, 0.75, leg=0.55)
    towel(Art(c, (6.35, 2.7)), 1.75, h=0.14)
    with tub(c, 6.35, 2.7, 1.55, 1.75, 0.72):
        pass
    pumpkin(Art(c, (9.9, 3.15), 0.88))
    for x in (-1.32, 1.32):
        hand(g, "grandfather", (x, 3.0))
    spoon(Art(c, (3.62, 4.0), 0.42, turn=-12), "metal")
    s = person(c, "sam", (2.0, 0.6), 0.78, left=(-1.05, 2.1), right=(2.05, 4.5), mood="o", look=(1, 0.1))
    hand(s, "sam", (2.05, 4.5))
