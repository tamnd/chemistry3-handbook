"""S1, Chapter 11, fig:new-sort-the-box. The still twin of the moving figure: ten clean old things in their boxes."""

from _s1 import CM, Art, ground, page
from _s1_11 import XS, ten

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-11-sort-the-box", size=(FULL, 1.95), kind="drawing",
        alt="Four boxes and a bin, with ten things in them. Paper: a newspaper, a tube of card and a box of card. Glass: a jar and a bottle. Metal: two cans. Plastic: a bottle "
            "and a pot. In the bin for the rest is a rubber boot.")
def sort_the_box(c):
    page(c, FULL, 1.95)
    ground(c, 0.05, 0.05, 13.4, CM * 1.95 - 0.05)
    ten(c)
    for kind, x in XS.items():
        Art(c).word((x, 0.38), kind)
