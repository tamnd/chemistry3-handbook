"""O1, Chapter 9, fig:eli-three-arrows. One E2 step with its three arrows and a number for each."""

from _o1_09 import GO, IN, OUT, mark, number, page, state, step, way, words

from chb.figlib import FULL, figure


@figure("o1-09-three-arrows-e2", size=(FULL, 2.15), kind="mechanism",
        alt="Ethoxide and 2-bromo-2-methylpropane with three numbered curved arrows. 1 goes from the pair of oxygen to a hydrogen atom of a methyl group. "
            "2 goes from the C-H bond to the bond between the two carbon atoms. 3 goes from the C-Br bond to bromine. The products are ethanol, "
            "2-methylpropene and bromide.")
def three_arrows(c):
    page(c, FULL, 2.15)
    m = step("ethoxide-and-tertiary-bromide")
    d, at = state(c, m, 1, 0.3, 2.95)
    for n, colour in ((2, IN), (3, GO), (8, OUT)):
        mark(c, at(n), colour, 0.32)
    number(c, *((at(2) + at(3)) / 2 + [0.15, 0.75]), 1)
    number(c, *((at(4) + at(3)) / 2 + [-0.45, -0.1]), 2)
    number(c, *((at(5) + at(8)) / 2 + [0.75, -0.05]), 3)
    way(c, 6.7, 2.95, 1.0)
    d, at = state(c, m, 2, 8.3, 2.95)
    for n, colour in ((2, IN), (3, GO), (8, OUT)):
        mark(c, at(n), colour, 0.32)
    words(c, 0.3, 0.3, "1 O-H forms", IN, "right")
    words(c, 3.0, 0.3, "2 C-H becomes the second C-C bond", GO, "right")
    words(c, 9.0, 0.3, "3 C-Br breaks", OUT, "right")
