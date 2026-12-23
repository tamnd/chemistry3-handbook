"""E1, Chapter 1, fig:soa-where-will-it-sit. Five places in a glass of water with a drop of oil in it."""

from _e1 import fat_drop, page, water
from _e1_01 import STRUT, bubble_text

from chb.figlib import WIDE, figure

BLUE = "#1D4ED8"


@figure("e1-01-where-will-it-sit", size=(WIDE, 2.7), kind="drawing",
        alt="A glass of water with a drop of oil in it. Five places have letters: A in the air over the water, B at the surface of the water, C in the "
            "middle of the water, D at the edge of the drop of oil, E in the middle of the drop.")
def where_will_it_sit(c):
    page(c, WIDE, 2.7)
    x0, x1 = 1.2, 7.6
    water(c, x0, 0.4, x1, 4.7)
    c.path([(x0, 6.6), (x0, 0.4), (x1, 0.4), (x1, 6.6)], color="ink", width=1.4)
    drop = (5.4, 2.2)
    fat_drop(c, drop, 1.25)
    for p, letter in (((2.7, 5.7), "A"), ((3.9, 4.7), "B"), ((2.4, 2.4), "C"), ((drop[0] - 1.25, drop[1]), "D"), (drop, "E")):
        bubble_text(c, p, letter, BLUE, 0.28)
    for y, words in ((5.7, "air"), (4.0, "water"), (2.2, "oil")):
        c.text((8.2, y), STRUT + words, pos="right", gap=0)
        c.segment((8.1, y), (x1 - 0.25 if words != "oil" else drop[0] + 1.0, y), color="muted", width=0.6)
