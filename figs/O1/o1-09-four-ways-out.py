"""O1, Chapter 9, fig:eli-four-ways. 2-Bromopropane and the four ways to an ether and to an alkene."""

from _o1_09 import CENTRE, GO, IN, OUT, arrow, mark, page, put_sk, words

from chb.figlib import FULL, figure


@figure("o1-09-four-ways-out", size=(FULL, 3.0), kind="drawing",
        alt="2-Bromopropane stands at the top, its cation at the bottom, the ether 2-ethoxypropane on the left and propene on the right. From the bromide one arrow leads straight to the "
            "ether, SN2, and one straight to propene, E2; in both ethoxide takes part. A third arrow leads down to the cation, slow and without a partner. From the cation one arrow leads to "
            "the ether, SN1, and one to propene, E1.")
def four_ways(c):
    page(c, FULL, 3.0)
    d, at = put_sk(c, "2-bromopropane", 6.05, 6.55, 0.75)
    for a in range(1, 5):
        if d.mol.atoms[a - 1].symbol == "Br":
            mark(c, at(a), OUT, 0.32)
    d, at = put_sk(c, "propan-2-yl-cation", 6.05, 1.25, 0.75)
    mark(c, at(2), CENTRE, 0.3)
    put_sk(c, "2-ethoxypropane", 0.5, 3.95, 0.75)
    put_sk(c, "propene", 11.4, 3.95, 0.75)
    words(c, 1.8, 2.95, "the ether")
    words(c, 12.05, 2.95, "the alkene")
    arrow(c, (5.5, 6.3), (3.0, 4.75), IN, 1.6)
    arrow(c, (7.9, 6.3), (10.8, 4.75), IN, 1.6)
    arrow(c, (6.7, 5.55), (6.7, 2.05), CENTRE, 1.6)
    arrow(c, (5.5, 1.55), (3.0, 2.75), CENTRE, 1.6)
    arrow(c, (7.9, 1.55), (10.8, 2.75), CENTRE, 1.6)
    words(c, 3.9, 5.95, "SN2", IN, "left")
    words(c, 0.1, 6.45, "ethoxide comes to carbon", "mutedtext", "right")
    words(c, 9.65, 5.95, "E2", IN, "right")
    words(c, 9.0, 6.45, "ethoxide takes a proton", "mutedtext", "right")
    words(c, 6.9, 4.1, "slow,", "mutedtext", "right")
    words(c, 6.9, 3.65, "without a partner", "mutedtext", "right")
    words(c, 3.9, 1.65, "SN1", CENTRE, "left")
    words(c, 9.65, 1.65, "E1", CENTRE, "right")
    words(c, 6.7, 0.35, "the cation")
