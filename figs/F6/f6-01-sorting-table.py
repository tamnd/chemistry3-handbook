"""F6, Chapter 1, fig:fcm-sorting. The woodcut of the sorting table from the book of Agricola, 1556, after the edition of 1912, page 268."""

from _f6_01 import GREY, WIDE, figure, page, say

from chb.figlib import photo

COLOURS = "real"


@figure("f6-01-sorting-table", size=(WIDE, 3.3), aspect="auto", kind="photograph",
        alt="An old woodcut of a room with a long table full of pieces of ore. Four women sit behind the table or at its end and sort, and two men stand before it. One woman lets ore fall from a "
            "tray into a tub. In front stand more tubs and a block with an axe.")
def sorting(c):
    page(c, WIDE, 3.3)
    photo.show(c, photo.read("photos/agricola-sorting-ore"), 7.75, (0.05, 8.33), credit=False)
    for k, (letter, words) in enumerate((("A", "long table"), ("B", "tray"), ("C", "tub"))):
        say(c, 8.1, 5.6 - 0.65 * k, rf"\textbf{{{letter}}}\quad {words}", pos="right")
    say(c, 8.1, 1.3, ["woodcut", "of 1556"], pos="right", color=GREY)
