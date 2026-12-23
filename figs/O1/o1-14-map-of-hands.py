"""O1, Chapter 14, fig:map-hands. What the ways of the map do with the hand of a carbon atom."""

from _o1_14 import INKS, grid, page

from chb.figlib import FULL, figure

H = 2.7


ROWS = [["the hand is", "when", "ways"],
        ["kept", "no bond of this carbon atom opens, or the\nnew bond comes where the old one was", "25 and the second half of 6"],
        ["turned", "a pair comes from behind", "12 to 15 and 26,\nand 22 without a cation"],
        ["lost", "the carbon atom is flat for a moment", "12 and 22 by a cation"],
        ["gone", "the carbon atom stays flat", "11, 23, 24"],
        ["made, both alike", "a flat carbon atom gets a fourth neighbour\nfrom either side", "1 to 9 and 21"]]


@figure("o1-14-map-of-hands", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with five rows. The hand is kept when no bond of the carbon atom opens, or the new bond comes where the old one "
            "was: way 25 and the second half of 6. It is turned when a pair comes from behind: 12 to 15 and 26, and "
            "22 without a cation. It is lost when the carbon atom is flat for a moment: 12 and 22 by a cation. It is gone when the carbon "
            "atom stays flat: 11, 23, 24. New hands are made, both alike, when a flat carbon atom gets a fourth neighbour from either "
            "side: 1 to 9 and 21.")
def map_of_hands(c):
    page(c, FULL, H)
    grid(c, 0.3, 6.6, (2.7, 6.0, 4.4), ROWS, pad=0.42, first=INKS)
