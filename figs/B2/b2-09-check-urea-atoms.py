"""B2, Chapter 9: check urea atoms."""

from _b2_09 import NITROGEN, STRUT, page, tail
from chb.figlib import FULL, figure


@figure("b2-09-check-urea-atoms", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="The end of an arginine ion. R is bound to an NH with the letter W. This is bound to a carbon atom with the letter X, "
            "and the carbon atom is bound to two more nitrogen atoms with the letters Y and Z. One of them has a double bond and a "
            "plus charge.")
def check_urea_atoms(c):
    page(c, FULL, 1.75)
    p = tail(c, (4.1, 2.35), "arginine", bond=1.15)
    for (x, y), t, dx, dy in zip(p[1:], "WXYZ", (0, 0.1, 0.85, 0.75), (0.75, 0.55, -0.1, 0.35)):
        c.circle((x + dx, y + dy), 0.25, fill="white", color=NITROGEN, width=1.2, layer=3)
        c.text((x + dx, y + dy), STRUT + t, gap=0, color=NITROGEN)
