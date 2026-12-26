"""M1, Chapter 1, fig:btl-name-with-brackets. What the word poly takes hold of in three names."""

from _m1_01 import ONE, WRONG, cross, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

ROWS = (("polystyrene", "poly", "styrene", "one word: no brackets", False), ("poly(vinyl chloride)", "poly", "(vinyl chloride)", "two words: brackets", False),
        ("polyvinyl chloride", "polyvinyl", "chloride", "reads as a chloride of polyvinyl", True), ("poly(4-methylstyrene)", "poly", "(4-methylstyrene)", "begins with a number: brackets", False))


@figure("m1-01-name-with-brackets", size=(FULL, 1.8), kind="map",
        alt="Four names in two boxes each. Poly and styrene. Poly and, in brackets, vinyl chloride. Polyvinyl and chloride, with a red cross, because it reads as a chloride of polyvinyl. Poly and, in brackets, 4-methylstyrene.")
def names(c):
    page(c, FULL, 1.8)
    for k, (_, a, b, why, bad) in enumerate(ROWS):
        y = 3.95 - 1.08 * k
        colour = WRONG if bad else ONE
        wa, wb = (2.0 if bad else 1.2), (1.9 if bad or k == 0 else 3.7)
        c.rounded_rect(0.7, y - 0.33, 0.7 + wa, y + 0.33, 0.08, fill=tint(colour, 0.7), color=colour, width=0.9, layer=FILL)
        c.rounded_rect(0.8 + wa, y - 0.33, 0.8 + wa + wb, y + 0.33, 0.08, fill="white", color=colour, width=0.9, layer=FILL)
        words(c, 0.7 + wa / 2, y, a)
        words(c, 0.8 + wa + wb / 2, y, b)
        words(c, 7.2, y, why, "ink", pos="right")
        if bad:
            cross(c, 6.6, y)
