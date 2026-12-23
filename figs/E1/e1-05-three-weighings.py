"""E1, Chapter 5, fig:tea-weighings. Three weighings for the strength and the yield of a pot."""

from _e1_05 import BROWN, COFFEE, MILD, lines, mug, page, quad
from _e1_14 import scale

from chb.figlib import FULL, figure

POWDER, DRINK, SAMPLE, CRUST = 15.0, 250.0, 50.0, 0.63
assert round(CRUST / SAMPLE * DRINK / POWDER * 100) == 21


@figure("e1-05-three-weighings", size=(FULL, 1.6), kind="drawing",
        alt="Three kitchen scales. On the first is a heap of dry powder, 15.0 g. On the second is a cup with the drink, 250 g. On the third is a dish with a brown crust, 0.63 g, "
            "that is left of 50 g of the drink.")
def weighings(c):
    page(c, FULL, 1.6)
    for x, words in ((2.2, "15.0 g"), (6.7, "250 g"), (11.2, "0.63 g")):
        top = scale(c, x, 1.3, 2.6, words)
        if x < 3:
            c.path([(x - 0.75, top), (x - 0.4, top + 0.42), (x - 0.08, top + 0.62), (x + 0.1, top + 0.6), (x + 0.42, top + 0.38), (x + 0.75, top)], closed=True, color=COFFEE, width=0.8, fill=MILD)
        elif x < 8:
            mug(c, x, top, 1.35, 1.2, 0.8, COFFEE)
        else:
            c.path([(x - 0.85, top + 0.4), (x - 0.6, top), (x + 0.6, top), (x + 0.85, top + 0.4)], width=1.3)
            quad(c, x - 0.6, top + 0.02, x + 0.6, top + 0.09, fill=BROWN)
    lines(c, 2.2, 0.75, ("the dry powder",))
    lines(c, 6.7, 0.75, ("the drink, without", "the cup"))
    lines(c, 11.2, 0.75, ("what 50 g of the drink", "leave, without the dish"))
