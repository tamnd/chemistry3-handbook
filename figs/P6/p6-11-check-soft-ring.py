"""P6, Chapter 11, fig:rdf-check-soft-ring. Two pictures of rings from water, warm and cold."""

from _p6_11 import COLD, FULL, WARM, WATER_S, page, screen, words

from chb.figlib import figure


@figure("p6-11-check-soft-ring", size=(FULL, 2.5), kind="photograph",
        alt="Two round pictures with soft dark rings around a white middle. In picture 1 the two inner rings are nearly one "
            "broad ring. In picture 2 they stand clearly apart, and the outer one of the two is darker; a third weak ring "
            "follows.")
def fig(c):
    page(c, FULL, 2.5)
    screen(c, 3.5, 3.5, 2.45, WATER_S[WARM], 75)
    screen(c, 9.8, 3.5, 2.45, WATER_S[COLD], 75)
    words(c, 3.5, 0.6, "picture 1")
    words(c, 9.8, 0.6, "picture 2")
