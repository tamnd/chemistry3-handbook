"""I2, Chapter 7, fig:hmp-check-place. Three spinels to place by their d electrons."""

from _i2_07 import METAL, page, table
from chb.figlib import FULL, figure


@figure("i2-07-check-place-the-ion", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A table with three spinels. Nickel ferrite: nickel(II) with eight and iron(III) with five d electrons. Nickel chromite: nickel(II) with eight and chromium(III) with three. Spinel itself: magnesium and aluminium, no d electrons. The "
            "columns for the hole with four and the holes with six are empty.")
def check_place_the_ion(c):
    page(c, FULL, 2.35)
    y = table(c, (0.2, 3.0, 5.6, 9.0, 11.9), 5.4, ("", "2+ ion", "3+ ion", "hole with four", "two holes with six"), [[""] * 5] * 3, step=1.4)
    for k, (tex, two, three) in enumerate(((r"\mathrm{NiFe_2O_4}", r"\mathrm{Ni^{2+},\ d^8}", r"\mathrm{Fe^{3+},\ d^5}"), (r"\mathrm{NiCr_2O_4}", r"\mathrm{Ni^{2+},\ d^8}", r"\mathrm{Cr^{3+},\ d^3}"),
                                           (r"\mathrm{MgAl_2O_4}", r"\mathrm{Mg^{2+},\ d^0}", r"\mathrm{Al^{3+},\ d^0}"))):
        at = y + 1.4 * (2.5 - k)
        c.label((0.2, at), tex, pos="right", gap=0)
        c.label((3.0, at), two, pos="center", gap=0)
        c.label((5.6, at), three, pos="center", gap=0)
        c.rounded_rect(8.35, at - 0.35, 9.65, at + 0.35, 0.06, color=METAL, width=1.1, fill="white")
        for x in (11.15, 12.65):
            c.rounded_rect(x - 0.65, at - 0.35, x + 0.65, at + 0.35, 0.06, color=METAL, width=1.1, fill="white")
