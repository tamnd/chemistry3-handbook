"""O2, Chapter 4, fig:gri-ester-takes-two. Ethyl acetate and two parts of the methyl reagent: A, L, A."""

from _o2 import move, page, state
from _o2_04 import go, new, say, sk

from chb.figlib import FULL, figure, molecules

H = 2.6


@figure("o2-04-ester-takes-two", size=(FULL, H), kind="mechanism",
        alt="Four drawings and the alcohol. The methyl group of the first reagent comes to the carbon atom of C=O in ethyl acetate, move A. The pair on the negative oxygen atom comes back and the "
            "ethoxide group leaves, move L. Acetone is there and takes the methyl group of a second reagent, move A. Then water gives 2-methylpropan-2-ol.")
def ester(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/ethyl-acetate-takes-two-methyls.yaml")
    d, _ = state(c, m, 1, 0.25, 5.1, bond=0.8, letters=(1,))
    x = d.box[2] + 0.35
    go(c, x, 4.9, 1.3)
    move(c, "A", x + 0.6, 5.3)
    state(c, m, 2, x + 1.75, 4.9, bond=0.8)
    go(c, 0.25, 1.6, 1.2)
    move(c, "L", 0.8, 2.0)
    say(c, 0.25, 1.1, r"$\mathrm{C_2H_5O^-}$ leaves", "mutedtext", "right")
    d, _ = state(c, m, 3, 1.75, 1.7, bond=0.8, letters=(10,))
    x = d.box[2] + 0.35
    go(c, x, 1.6, 1.2)
    move(c, "A", x + 0.55, 2.0)
    d, _ = state(c, m, 4, x + 1.5, 1.6, bond=0.8)
    x = d.box[2] + 0.25
    go(c, x, 1.6, 1.6, "then water")
    d = sk(c, "2-methylpropan-2-ol", x + 1.85, 1.6, 0.75, left=True)
    say(c, 6.1, 0.3, "the ketone between", "mutedtext")
