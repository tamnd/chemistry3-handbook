"""S1, Chapter 6, fig:flo-problem-what-is-wrong. A picture with two mistakes: the stone floats and the board lies on the bottom."""

from _s1 import CM, page
from _s1_06 import floats, lie, tub

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-problem-what-is-wrong", size=(FULL, 2.6), kind="drawing",
        alt="A wide clear tub with water. A stone lies at the top of the water, and an apple lies beside it, also at the top. A wooden board and a metal spoon lie on the bottom.")
def problem_what_is_wrong(c):
    page(c, FULL, 2.6)
    x = CM * FULL / 2
    with tub(c, x, 0.3, 6.1, 5.6, 0.68) as (top, low):
        lie(c, "stone", (x - 2.6, top - 0.75), 1.25)
        floats(c, "apple", x + 2.4, top, 1.1)
        lie(c, "board", (x - 2.4, low + 0.05), 1.2)
        lie(c, "metal spoon", (x + 2.6, low + 0.06), 0.85)
