"""O1, Chapter 11, fig:cjg-take-hydrogen. The amide ion takes the end hydrogen of ethyne as a proton."""

from _o1_11 import page, state, step, under, way

from chb.figlib import FULL, figure

H = 1.2


@figure("o1-11-take-the-end-hydrogen", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="The amide ion with an arrow from a lone pair to the end hydrogen of ethyne, and an arrow from the bond of this hydrogen to "
            "carbon. Then ammonia and the ethynide ion with a lone pair and a minus sign on the end carbon.")
def take(c):
    page(c, FULL, H)
    m = step("amide-and-ethyne")
    d, _ = state(c, m, 1, 0.3, 1.7, bond=1.05)
    under(c, d, "amide ion and ethyne", 0.55)
    x = way(c, d.box[2] + 0.35, 1.7, 0.9)
    e, _ = state(c, m, 2, x + 0.35, 1.7, bond=1.05)
    under(c, e, "ammonia and ethynide ion", 0.55)
