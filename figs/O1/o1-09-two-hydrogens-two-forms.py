"""O1, Chapter 9, fig:eli-two-forms. Two shapes of 2-bromobutane that can lose HBr, and the alkene of each."""

from _o1_09 import arrow, circle, page, put_sk, words

from chb.figlib import FULL, figure


@figure("o1-09-two-hydrogens-two-forms", size=(FULL, 1.95), kind="structure",
        alt="Two Newman circles, each with Br at the top in front and a hydrogen atom straight below behind. In the first circle the front methyl group is on the right "
            "and the back one on the left; the arrow leads to E-but-2-ene. In the second both are on the right, side by side; the arrow leads to Z-but-2-ene.")
def two_forms(c):
    page(c, FULL, 1.95)
    for x, back, alkene, form in ((1.95, ("H", "CH3", "H"), "2e-but-2-ene", "E"), (8.85, ("H", "H", "CH3"), "2z-but-2-ene", "Z")):
        circle(c, (x, 2.65), ("Br", "CH3", "H"), back, 180, r=0.55, reach=1.25)
        arrow(c, (x + 1.75, 2.65), (x + 2.55, 2.65))
        put_sk(c, alkene, x + 2.75, 2.65, 0.65)
        words(c, x + 3.4, 1.2, r"\emph{%s}" % form)
    words(c, 1.95, 0.3, "methyl groups apart", "mutedtext")
    words(c, 8.85, 0.3, "methyl groups side by side", "mutedtext")
