"""O2, Chapter 2, fig:add-cation. One cation in two drawings: the oxygen atom gives a pair to the poor carbon atom."""

from _o2_02 import CENTRE, FULL, figure, page, record, ring, say, sign, st

M = record("ethoxyethyl-cation-two-drawings")
H = 1.85


@figure("o2-02-cation-with-help", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two drawings of the cation that is left when water has gone, with a double headed arrow between them. Left: the carbon atom has the positive charge and only three "
            "bonds, and a curved arrow goes from a lone pair of the oxygen atom to the bond between them. Right: C=O with the positive charge at the oxygen atom.")
def cation(c):
    page(c, FULL, H)
    y = 2.75
    _, p = st(c, M, 1, 3.1, y, bond=1.05)
    _, q = st(c, M, 2, 10.3, y, bond=1.05)
    ring(c, p(2), CENTRE, 0.2)
    ring(c, q(2), CENTRE, 0.2)
    sign(c, 6.7, y, "<->", 1.1)
    say(c, 6.7, y - 0.55, "one particle,", "two drawings", colour="mutedtext")
    say(c, 3.1, 0.75, "six electrons at the carbon atom", "counts less")
    say(c, 10.3, 0.75, "eight electrons at C and at O", "counts more")
