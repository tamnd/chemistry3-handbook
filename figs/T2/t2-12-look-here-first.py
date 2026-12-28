"""T2, Chapter 12, fig:mbr-look-here-first. Two waters, one wall, one push."""

from _t2 import WATER, page, words
from _t2_12 import SALT, cell

from chb.figlib import FULL, figure


@figure("t2-12-look-here-first", size=(FULL, 2.5), kind="drawing",
        alt="Two vessels with a wall in the middle, sea water on the left and fresh water on the right. Without a push the arrows "
            "of the water point to the sea water. With a strong push on the sea water they point to the fresh water.")
def views(c):
    page(c, FULL, 2.5)
    cell(c, 0.8, 1.5, 5.0, 3.0, 0, 5, -1)
    cell(c, 7.9, 1.5, 5.0, 3.0, 55, 6, 1)
    for x in (0.8, 7.9):
        words(c, x + 1.55, 1.05, "sea water", colour=SALT)
        words(c, x + 3.9, 1.05, "fresh water", colour=WATER)
    words(c, 3.3, 5.6, "no push:")
    words(c, 3.3, 5.1, "the water goes to the salt")
    words(c, 10.4, 5.6, "a strong push:")
    words(c, 10.4, 5.1, "the water comes out of the salt")
