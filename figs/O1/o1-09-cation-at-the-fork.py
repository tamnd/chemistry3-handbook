"""O1, Chapter 9, fig:eli-fork. One cation, and a molecule of ethanol that takes the carbon atom or a proton."""

from _o1_09 import CENTRE, GO, IN, arrow, mark, page, put_sk, state, step, way, words

from chb.figlib import FULL, figure

COVER, TAKE = step("ethanol-and-tertiary-cation"), step("ethanol-takes-a-proton-from-a-cation")


@figure("o1-09-cation-at-the-fork", size=(FULL, 2.75), kind="mechanism",
        alt="On the left a cation with three methyl groups at a carbon atom with a plus sign. Two arrows lead from it. Upper way: ethanol gives its pair to the "
            "carbon atom, and the product is 2-ethoxy-2-methylpropane. Lower way: ethanol gives its pair to a hydrogen atom of a methyl group, the pair of "
            "the C-H bond becomes the double bond, and the product is 2-methylpropene.")
def fork(c):
    page(c, FULL, 2.75)
    d, at = put_sk(c, "2-methylpropan-2-ylium", 0.25, 3.5, 0.75)
    mark(c, at(2), CENTRE, 0.3)
    words(c, 0.95, 2.2, "one cation")
    arrow(c, (2.1, 3.9), (3.2, 5.0))
    arrow(c, (2.1, 3.1), (3.2, 2.0))
    d, at = state(c, COVER, 1, 3.5, 5.35, bond=0.66)
    mark(c, at(2), CENTRE, 0.28)
    mark(c, at(7), IN, 0.28)
    way(c, 7.9, 5.35, 1.1)
    put_sk(c, "2-ethoxy-2-methylpropane", 9.6, 5.35, 0.66)
    words(c, 12.0, 5.35, "SN1", CENTRE, "right")
    d, at = state(c, TAKE, 1, 3.5, 1.6, bond=0.66)
    mark(c, at(2), CENTRE, 0.28)
    mark(c, at(7), IN, 0.28)
    mark(c, at(5), GO, 0.26)
    way(c, 7.9, 1.6, 1.1)
    put_sk(c, "2-methylpropene", 9.95, 1.6, 0.66)
    words(c, 12.0, 1.6, "E1", CENTRE, "right")
    c.segment((3.4, 3.5), (13.2, 3.5), color="light", width=0.7)
