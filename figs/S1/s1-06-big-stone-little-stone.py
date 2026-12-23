"""S1, Chapter 6, fig:flo-big-stone-little-stone. Two stones. Both sink."""

from _s1 import CM, page
from _s1_06 import lie, tub

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-big-stone-little-stone", size=(FULL, 2.5), kind="drawing",
        alt="A wide clear tub with water. A large stone and a small stone both lie on the bottom.")
def big_stone_little_stone(c):
    page(c, FULL, 2.5)
    x = CM * FULL / 2
    with tub(c, x, 0.3, 6.1, 5.3, 0.72) as (_, low):
        lie(c, "stone", (x - 1.9, low + 0.05), 1.75)
        lie(c, "small stone", (x + 2.9, low + 0.05), 1.75)
