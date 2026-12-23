"""S1, Chapter 6, fig:flo-big-wood-little-wood. One board, cut into a large and a small piece. Both float."""

from _s1 import CM, INK, Art, box, page
from _s1_06 import floats, tub

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-big-wood-little-wood", size=(FULL, 3.3), kind="drawing",
        alt="At the top lies a long wooden board with a dashed line where it was cut. Under it stands a wide clear tub with water. The large piece and the small piece of the board both lie at the top of the water.")
def big_wood_little_wood(c):
    page(c, FULL, 3.3)
    a, x = Art(c), CM * FULL / 2
    a.made(box(x - 4.4, 6.9, x + 4.4, 7.9, 0.06), "wood")
    for k in range(7):
        a.stroke([(x + 1.6, 6.62 + 0.24 * k), (x + 1.6, 6.74 + 0.24 * k)], INK, 2.2, soft=False)
    with tub(c, x, 0.3, 6.1, 5.3, 0.66) as (top, _):
        floats(c, "board", x - 1.75, top, 1.9)
        floats(c, "small board", x + 3.4, top, 1.9)
