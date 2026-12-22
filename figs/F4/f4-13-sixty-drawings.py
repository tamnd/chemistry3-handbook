"""F4, Chapter 13, fig:wor-sixty-drawings. The fifteen rows of the milestone that give a drawing."""

from _f4_sixty import board
from _f4_world import GIVEN, page

from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = [[(14, 0.8), (19, 1), (21, 1.05), (26, 0.9)], [(32, 1), (37, 1.15), (39, 1.2), (41, 1.1)], [(42, 1), (45, 0.9), (51, 1), (54, 1.2)],
        [(55, 1.35), (56, 1.2), (59, 1.5)]]
assert sorted(n for r in ROWS for n, _ in r) == sorted(GIVEN["drawing"])


@figure("f4-13-sixty-drawings", size=(FULL, 3.45), aspect="auto", kind="structure",
        alt="Fifteen panels with skeletal formulas, for the rows 14, 19, 21, 26, 32, 37, 39, 41, 42, 45, 51, 54, 55, 56 and 59. There are "
            "small molecules, a square complex of platinum with two Cl on one side and two NH3 on the other, rings with side groups, "
            "wedges at the centres, two sugars and one long chain with double bonds.")
def sixty_drawings(c):
    page(c, FULL, 3.45)
    board(c, ROWS, high=2.1)
