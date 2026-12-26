"""B2, Chapter 9: ammonia set free."""

from _b2_09 import INK, METAL, NITROGEN, amino, disc, page, tray, words
from chb.figlib import FULL, figure


@figure("b2-09-ammonia-set-free", size=(FULL, 1.95), aspect="auto", kind="mechanism",
        alt="Three molecules in a row. In glutamate the carbon atom beside the acid group has an NH3 group. An arrow with NAD plus "
            "that becomes NADH leads to a molecule with a double bond from this carbon atom to nitrogen. An arrow with water going "
            "in and ammonium coming out leads to 2-oxoglutarate, with a double bond to O.")
def ammonia_set_free(c):
    page(c, FULL, 1.95)
    for x, top, name in ((1.0, "N", "glutamate"), (5.75, "N2", "an imine"), (10.5, "O", "2-oxoglutarate")):
        p = amino(c, (x, 2.1), "", top=top, side=("C", [(2, 0)]))
        c.text((p[-1][0] + 0.25, p[-1][1] - 0.1), "$R$", gap=0)
        words(c, x + 0.75, 0.75, name)
    for x in (3.35, 8.1):
        c.arrow((x, 2.3), (x + 1.35, 2.3), color=INK, width=1.1)
    tray(c, 3.45, 3.75, False)
    tray(c, 4.6, 3.75, True)
    c.path([(3.45, 2.95), (3.65, 2.45), (4.4, 2.45), (4.6, 2.85)], color=METAL, width=1.0)
    words(c, 8.1, 3.3, r"$\mathrm{H_2O}$")
    disc(c, (9.35, 3.3), NITROGEN, 0.42)
    words(c, 9.35, 3.3, r"$\mathrm{NH_4^+}$")
    c.path([(8.1, 3.0), (8.3, 2.45), (9.1, 2.45), (9.35, 2.85)], color=METAL, width=1.0)
