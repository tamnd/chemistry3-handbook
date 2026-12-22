"""F4, Chapter 7, fig:arr-bond-breaks. One arrow: both electrons of a bond go with the chlorine atom."""

from _f4_arrows import arrow, outer, put
from _f4_tags import page

from chb.figlib import FULL, figure, molecules

H = 1.65


@figure("f4-07-bond-breaks-to-one-side", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="A carbon atom with three methyl groups and a chlorine atom; one curved arrow from the bond of carbon and chlorine to the "
            "chlorine atom. After it a carbon atom with three bonds and a plus sign, and a chloride ion with four lone pairs. Below "
            "stands: chlorine has 7 electrons of its own before and 8 after, and carbon has 4 and then 3.")
def bond_breaks_to_one_side(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/tertiary-chloride-opens.yaml")
    assert outer(m.states[0].mol) == outer(m.states[1].mol) == 32
    y = 2.6
    d, _ = put(c, m, 1, 1.0, y, bond=1.05, letters=(1, 3, 4))
    arrow(c, "one-way", (d.box[2] + 0.9, y), 1.0)
    put(c, m, 2, d.box[2] + 2.9, y, bond=1.05, letters=(1, 3, 4))
    c.text((2.6, 0.4), "own electrons: C 4, Cl 7", color="muted")
    c.text((9.3, 0.4), "own electrons: C 3, Cl 8", color="muted")
