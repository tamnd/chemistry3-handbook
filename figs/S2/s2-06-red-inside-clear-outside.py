"""S2, Chapter 6, fig:dew-red-inside-clear-outside. Red juice in a cup, clear drops outside."""

from _s2 import CM, INK, TABLE, Art, floor, ground, page
from _s2_06 import cup_cut

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-red-inside-clear-outside", size=(FULL, 2.4), kind="drawing",
        alt=("A clear plastic cup on a table, cut open and seen from the side. Red juice stands in it. On the outside of both walls hang "
             "drops. They are clear like water, with a bright spot. The words are red juice and clear drops."))
def red_inside_clear_outside(c):
    page(c, FULL, 2.4)
    b = (0.05, 0.05, CM * FULL - 0.05, CM * 2.4 - 0.05)

    ground(c, *b)
    floor(c, b, 0.9, under=TABLE)
    a = Art(c, (5.4, 0.95), 1.32)
    cup_cut(a)
    a.word((0, 1.35), "red juice", size="large", color="#FFFFFF")
    for q in ((1.47, 2.02), (1.4, 1.2)):
        a.stroke([q, (2.45, 1.62)], INK, 1.2, soft=False)
    a.word((3.55, 1.62), "clear drops", size="large")
