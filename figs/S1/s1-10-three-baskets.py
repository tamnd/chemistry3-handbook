"""S1, Chapter 10, fig:frm-three-baskets. Nine things in three baskets: from plants, from animals, from the ground."""

from _s1 import CM, Art, ground, page
from _s1_10 import BASKETS, baskets

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-three-baskets", size=(FULL, 2.7), kind="drawing",
        alt="Three baskets with a sign. The basket with a tree has a wooden spoon, a cotton shirt and a paper book. The basket with a sheep has a wool "
            "jumper and a leather shoe. The basket with a hill has a glass, a metal pan, a cup of clay and a plastic bottle.")
def three_baskets(c):
    page(c, FULL, 2.7)
    ground(c, 0.05, 0.05, 13.4, CM * 2.7 - 0.05, floor=1.5)
    baskets(c)
    for x, w in zip(BASKETS.values(), ("plant", "animal", "ground"), strict=True):
        Art(c).word((x, 5.85), w)
