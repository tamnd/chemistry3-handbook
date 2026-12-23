"""S2, Chapter 1, fig:pud-four-suspects. Four ideas: the dog, the crack, the Sun, the wind."""

from _s2 import POOL, cards, gust, page, pool, rim, the_sun
from _s2_01 import crack, dog

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-four-suspects", size=(FULL, 1.7), kind="drawing",
        alt="Four cards. One: a dog drinks from a puddle. Two: a crack in the ground. Three: the Sun. Four: three lines of wind.")
def four_suspects(c):
    page(c, FULL, 1.7)
    one, two, three, four = cards(c, 1.7, "1234")
    pool(one.sub((-0.8, 0.05)), rim(0.55, [(x, 0.7 * y) for x, y in POOL]), shine=False)
    dog(one.sub((0.06, 0.12), 0.78))
    g = two.sub((0, 0.95))
    g.shape([(-1.2, -0.75), (1.2, -0.75), (0.95, 0.75), (-0.95, 0.75)], "#E6D3AB", "#C2A46E", 1.2)
    crack(g, 0.82)
    the_sun(three.sub((0, 1.2), 1.12))
    gust(four.sub((-1.15, 0.8), 1.25), 1.6)
