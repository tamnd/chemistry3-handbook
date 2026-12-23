"""S1, Chapter 8, fig:bnd-clay-animals. One lump of clay as a snake, a snail and a cat."""

from _s1 import Art, page, strip
from _s1_08 import clay_cat, snail, snake

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-08-clay-animals", size=(FULL, 1.5), kind="drawing",
        alt="Three pictures of the same brown clay: a snake, a snail and a small cat.")
def animals(c):
    page(c, FULL, 1.5)
    for (x0, _, x1, _), f, s in zip(strip(c, 3, FULL, 1.5, top=1.1), (snake, snail, clay_cat), (1.12, 1.35, 1.3), strict=True):
        f(Art(c, ((x0 + x1) / 2 + 0.1, 0.6), s))
