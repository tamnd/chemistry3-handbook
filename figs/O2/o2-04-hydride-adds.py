"""O2, Chapter 4, fig:gri-hydride-adds. The tetrahydroborate ion and acetone: move A with hydrogen."""

from _o2 import move, page, state
from _o2_04 import go

from chb.figlib import FULL, figure, molecules

H = 1.35


@figure("o2-04-hydride-adds", size=(FULL, H), kind="mechanism",
        alt="The tetrahydroborate ion and acetone. One arrow goes from a bond between boron and hydrogen to the carbon atom of C=O, and one from the second bond of C=O to oxygen. After move A the "
            "hydrogen atom sits on carbon, the oxygen atom is negative, and BH3 stays.")
def hydride_adds(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/tetrahydroborate-and-acetone.yaml")
    d, _ = state(c, m, 1, 0.5, 1.7, bond=0.86)
    x = d.box[2] + 0.45
    go(c, x, 1.7, 1.5)
    move(c, "A", x + 0.7, 2.12)
    state(c, m, 2, x + 2.0, 1.7, bond=0.86)
