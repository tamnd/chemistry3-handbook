"""O1, Chapter 4, fig:psh-ethene. The second line of ethene gives the pair, and one carbon atom stays with six electrons."""

from _o1 import POOR
from _o1_04 import page, ring, state, step, way, words

from chb.figlib import FULL, figure

H = 1.85


@figure("o1-04-ethene-takes-a-proton", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Ethene under an oxonium ion, with an arrow from the double bond to a hydrogen atom and an arrow from the bond of this "
            "hydrogen atom to oxygen. Then an ion with three hydrogen atoms on the left carbon atom and a plus sign on the right "
            "one, marked: 6 electrons here. A water molecule stands beside it.")
def ethene(c):
    page(c, FULL, H)
    m = step("ethene-and-oxonium")
    d, _ = state(c, m, 1, 0.4, 2.55, bond=1.25, letters=(1, 2))
    x = way(c, d.box[2] + 0.4, 2.55, 1.0)
    e, at = state(c, m, 2, x + 0.6, 2.55, bond=1.25, letters=(1, 2))
    p = at(2)
    ring(c, p + [0.12, 0.02], 0.52, POOR, dash="dashed")
    words(c, p[0], p[1] - 0.95, "6 electrons here", POOR)
