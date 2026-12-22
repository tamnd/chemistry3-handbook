"""F4, Chapter 3, fig:sal-ammonium. Ammonium chloride as two ions, and as two tiles."""

from _f4_ions import ion
from _f4_tags import PLUS, page, tint
from _f4_tiles import rows

from chb.figlib import WIDE, figure


@figure("f4-03-ammonium-is-one-ion", size=(WIDE, 1.55), aspect="auto", kind="structure",
        alt="Left: the ammonium ion, a nitrogen with four hydrogens inside of a ring, beside a chloride ion with four "
            "pairs of electrons. Right: one tile with NH4 plus over one tile with Cl minus, both of length one.")
def ammonium_is_one_ion(c):
    page(c, WIDE, 1.55)
    c.circle((1.75, 2.0), 1.4, fill=tint(PLUS, 0.9), color=PLUS, width=1.2)
    ion(c, "ammonium", 1.75, 2.0, bond=0.8)
    ion(c, "chloride", 4.2, 2.0)
    c.arrow((5.3, 2.0), (6.2, 2.0), color="muted", width=1.2)
    rows(c, 6.8, 1.25, (r"NH_4", 1), ("Cl", -1), 1, 1, unit=1.5, h=0.7)
    c.text((9.55, 2.38), "one", color="muted")
    c.text((9.55, 1.6), "for one", color="muted")
