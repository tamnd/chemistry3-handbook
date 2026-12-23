"""O1, Chapter 10, fig:alk-boron-first. 2-Methylpropene and borane from the record, and the alcohol after it."""

from _o1_10 import GREY, POOR, mid, page, ring, state, step, under, way, words

from chb.figlib import FULL, figure

H = 2.0


@figure("o1-10-boron-comes-first", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="2-Methylpropene under borane, with two curved arrows: from the double bond to boron, and from a bond between boron and hydrogen to the other carbon atom. After it, "
            "boron sits at the end and hydrogen on the branched carbon atom. A second arrow, hydrogen peroxide in alkaline water, leads to 2-methylpropan-1-ol.")
def boron(c):
    page(c, FULL, H)
    m = step("2-methylpropene-and-borane")
    d, at = state(c, m, 1, 0.35, 2.9, bond=0.95, letters=(1, 2, 3, 4))
    ring(c, at(6), 0.27, POOR)
    under(c, d, "both arrows at once")
    way(c, 4.4, 2.7, 0.7)
    d, _ = state(c, m, 2, 5.2, 2.9, bond=0.95, letters=(1, 2, 3, 4))
    under(c, d, "B and H on one side")
    way(c, 9.15, 2.7, 1.5)
    words(c, 9.9, 3.1, r"$\mathrm{H_2O_2,\ OH^{-}}$")
    words(c, 9.9, 2.3, "read B as OH", GREY)
    mid(c, "2-methylpropan-1-ol", 12.1, 2.75, bond=0.62)
