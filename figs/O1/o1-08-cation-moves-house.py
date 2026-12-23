"""O1, Chapter 8, fig:sub-moves-house. A hydrogen atom moves over, and the plus sign moves the other way."""

from _o1_08 import CENTRE, IN, OUT, mark, page, state, step, way, words

from chb.figlib import FULL, figure

M = step("hydrogen-moves-over")


@figure("o1-08-cation-moves-house", size=(FULL, 3.0), kind="mechanism",
        alt="Four states in two rows. 1: 2-bromo-3-methylbutane loses bromide with a curved arrow. 2: a cation with the plus sign at a carbon atom with two carbon neighbours; "
            "a curved arrow goes from the bond of a hydrogen atom at the next carbon atom to the place between the two. 3: the plus sign is now at the carbon "
            "atom with three carbon neighbours, and a pair of water goes there. 4: the product with a plus sign at oxygen, on the other carbon atom than bromine was.")
def moves_house(c):
    page(c, FULL, 3.0)
    ya, yb = 5.75, 2.0
    for k, x, y, spots in ((1, 0.6, ya, ((4, CENTRE), (7, OUT))), (2, 7.0, ya, ((4, CENTRE), (5, IN))),
                           (3, 0.35, yb, ((2, CENTRE), (5, IN))), (4, 7.6, yb, ((2, CENTRE), (5, IN)))):
        d, at = state(c, M, k, x, y)
        for n, colour in spots:
            mark(c, at(n), colour, 0.3)
    way(c, 5.0, ya, 1.0)
    way(c, 11.8, ya, 1.0)
    way(c, 5.95, yb, 1.0)
    words(c, 2.6, 3.95, "bromide leaves")
    words(c, 9.2, 3.95, "H moves over with its pair")
    words(c, 3.4, 0.3, "the plus sign has moved, and water comes")
    words(c, 9.3, 0.3, "O is not where Br was")
