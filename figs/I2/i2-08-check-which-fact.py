"""I2, Chapter 8, fig:mlo-check-fact. Six facts to sort for the check question."""

from _i2_08 import page
from chb.figlib import FULL, figure

CARDS = (("A", "three below, two above", "with six ligands"), ("B", "26,600 and 16,050", r"$\mathrm{CN^-}$ and $\mathrm{F^-}$ on Cr(III)"), ("C", "two below, three above", "with four in a tetrahedron"),
         ("D", "34,150 without a charge", r"$\mathrm{CO}$ on chromium(0)"), ("E", "a part of the magnet", "sits on the chlorine"), ("F", "4 single electrons", r"in $\mathrm{[Fe(H_2O)_6]^{2+}}$"))


@figure("i2-08-check-which-fact", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Six cards. A: three below, two above, with six ligands. B: 26,600 and 16,050, cyanide and fluoride on chromium(III). C: two below, three above, with four in a "
            "tetrahedron. D: 34,150 without a charge, carbon monoxide on chromium(0). E: a part of the magnet sits on the chlorine. F: four single electrons in the iron(II) ion with six water.")
def check_which_fact(c):
    page(c, FULL, 1.75)
    for k, (letter, one, two) in enumerate(CARDS):
        x, y = 0.15 + 4.42 * (k % 3), 2.35 - 2.15 * (k // 3)
        c.rounded_rect(x, y, x + 4.25, y + 1.95, 0.12, color="muted", width=1.0, fill="white")
        c.text((x + 0.35, y + 1.6), rf"\textbf{{{letter}}}", gap=0)
        c.text((x + 2.12, y + 1.1), r"\strut " + one, gap=0)
        c.text((x + 2.12, y + 0.48), r"\strut " + two, gap=0, color="muted")
