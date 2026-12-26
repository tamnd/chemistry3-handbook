"""M1, Chapter 4, fig:stg-one-link-one-water. An acid with two ends and an amine with two ends make one link and one water."""

from _m1_04 import TWO, WARM, page, piece, shape, words

from chb.figlib import BACK, FULL, figure
from chb.figlib.molecules import reaction_arrow


@figure("m1-04-one-link-one-water", size=(FULL, 2.45), kind="structure",
        alt="Top: hexanedioic acid, with an acid group at each end, and hexane-1,6-diamine, with an amine group at each end. The OH of one acid group and one hydrogen atom of the "
            "near amine group are marked. Bottom: the two are one molecule with an amide link in the middle, an acid group at the left end and an amine group at the right end, "
            "and one molecule of water has left.")
def link(c):
    page(c, FULL, 2.45)
    a = shape(c, "hexanedioic-acid", 2.75, 4.75, bond=0.62)
    words(c, 5.65, 4.7, "+")
    b = shape(c, "hexane-1-6-diamine", 9.15, 4.7, bond=0.62, h=(8,))
    for p in (a.atom(3), b.atom(9)):
        c.circle(tuple(p), 0.3, fill=WARM, color=TWO, width=1.0, layer=BACK)
    words(c, 2.75, 5.85, "two acid ends")
    words(c, 9.15, 5.85, "two amine ends")
    reaction_arrow(c, (0.15, 1.75), length=0.8)
    d, at = piece(c, ["CO", "C", "C", "C", "C", "CO", "N", "C", "C", "C", "C", "C", "C"], 1.75, 1.6, bond=0.6, ends=("OH", "NH2"))
    p, q = at(5), at(6)
    c.circle(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + 0.05), 0.75, fill=WARM, color=TWO, width=1.0, dash="dashed", layer=BACK)
    words(c, 11.55, 1.7, "+")
    words(c, 12.35, 1.7, r"H$_2$O")
