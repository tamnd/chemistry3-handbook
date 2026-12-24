"""O2, Chapter 6, fig:alp-chain. The enolate of methyl 3-oxobutanoate and bromoethane: the moves H and E."""

from _o2 import move, page
from _o2_01 import frame, say

from chb.figlib import FULL, figure, molecules

H = 2.45
M = molecules.mechanism("mechanisms/oxobutanoate-and-bromoethane.yaml")


@figure("o2-06-carbon-chain-grows", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three drawings. First methyl 3-oxobutanoate with a methoxide ion: arrows from methoxide to the H atom between the two C=O groups, from the C-H bond to the bond between carbon atoms, and from C=O to oxygen. "
            "Then the enolate with bromoethane: arrows from O minus, from C=C to the carbon atom of bromoethane, and from the C-Br bond to bromine. Last the product with an ethyl group at the alpha carbon, and a bromide ion. The two steps have the letters H and E.")
def chain(c):
    page(c, FULL, H)
    y, x = 4.1, 0.15
    for k in range(3):
        new = ((4, 13, "#1D4ED8"),) if k == 2 else ()
        _, e = frame(c, M, k + 1, x, y, pin=2, bond=0.66, new=new)
        if k < 2:
            molecules.reaction_arrow(c, (e + 0.2, y - 0.1), "<=>" if k == 0 else "->", 0.8)
            move(c, "HE"[k], e + 0.6, y + 0.45)
        x = e + 1.2
    say(c, 2.2, 0.35, "a base takes the proton", "mutedtext")
    say(c, 6.9, 0.35, "the enolate attacks", "mutedtext")
    say(c, 11.6, 0.35, "one more C−C bond", "mutedtext")
