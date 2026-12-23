"""S14, Chapter 3, fig:brg-eighteen-and-eighteen. Three ions with their electrons in shells: 10, 18 and 18."""

from _s14_03 import STRUT, atom, page

from chb.figlib import FULL, figure

IONS = ((r"\mathrm{Na^{+}}", "11", (2, 8)), (r"\mathrm{Cl^{-}}", "17", (2, 8, 8)), (r"\mathrm{K^{+}}", "19", (2, 8, 8)))
assert [sum(s) for _, _, s in IONS] == [10, 18, 18]


@figure("s14-03-eighteen-and-eighteen", size=(FULL, 2.1), kind="particles",
        alt="Three ions with rings of electrons. The sodium ion has 2 and 8, together 10. The chloride ion has 2, 8 and 8, together 18. The potassium ion has 2, 8 and 8, together 18. The numbers of protons in the middle are 11, 17 and 19.")
def eighteen(c):
    page(c, FULL, 2.1)
    for k, (name, protons, shells) in enumerate(IONS):
        x = 2.3 + 4.45 * k
        atom(c, x, 3.3, protons, shells, first=0.62, step=0.5)
        c.label((x - 1.5, 4.85), name, pos="center", size="large")
        c.text((x, 0.75), STRUT + f"{sum(shells)} electrons")
