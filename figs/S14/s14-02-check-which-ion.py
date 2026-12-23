"""S14, Chapter 2, fig:giv-check-which-ion. Three particles with the same shells and different numbers of protons."""

from _s14_02 import STRUT, atom, page

from chb.figlib import FULL, figure


@figure("s14-02-check-which-ion", size=(FULL, 1.35), kind="particles",
        alt="Three particles with the same rings, two electrons inside and eight outside. The nuclei have 9, 10 and 13 protons.")
def check_which_ion(c):
    page(c, FULL, 1.35)
    for k, z in enumerate((9, 10, 13)):
        x = 2.5 + 4.25 * k
        atom(c, x, 1.95, f"{z}+", (2, 8), first=0.55, step=0.42, r=0.095)
        c.text((x, 0.42), STRUT + f"particle {'ABC'[k]}")
