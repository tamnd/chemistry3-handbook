"""O2, Chapter 3, fig:imi-builder. Acetone with morpholine gives an enamine. The still twin of interactive/imine-builder."""
# the lists of the twin are closed: three carbonyl compounds and four amines, all of them only on paper. The drawings come from the records
# acetone, morpholine and enamine-acetone-morpholine

from _o2_03 import FULL, card, figure, move, page, sk, words

H = 2.2


@figure("o2-03-imine-builder", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three fields. Left: acetone, with six hydrogen atoms on the neighbour carbon atoms. Middle: morpholine, with one hydrogen atom on nitrogen. "
            "Right: the product is an enamine, with a double bond between two carbon atoms, and the letters A, L and H.")
def builder(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.1, 3.7, "carbonyl compound"), (4.6, 8.2, "amine"), (9.1, 13.36, "product")):
        card(c, x0, 1.35, x1, 5.0)
        words(c, (x0 + x1) / 2, 5.3, t)
    sk(c, "acetone", 1.9, 3.2, 0.62)
    words(c, 4.15, 3.2, "$+$")
    sk(c, "morpholine", 6.4, 3.2, 0.62)
    c.arrow((8.35, 3.2), (8.95, 3.2), width=0.9)
    sk(c, "enamine-acetone-morpholine", 11.23, 3.2, 0.62)
    words(c, 1.9, 0.95, "6 H beside the C=O")
    words(c, 6.4, 0.95, "1 H on nitrogen")
    for k, m in enumerate("ALH"):
        move(c, m, 10.63 + 0.6 * k, 0.95)
    words(c, 11.23, 0.35, "enamine")
