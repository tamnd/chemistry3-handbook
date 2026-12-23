"""O1, Chapter 4, fig:psh-richest. Three places with lone pairs in one ion, in the order of Table A."""

from _o1 import RICH
from _o1_04 import page, put, ring, table, words
from _o1_numbers import PKA

from chb.figlib import FULL, figure, molecules

H = 2.15


@figure("o1-04-richest-pair", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The anion of the amino acid serine, with rings around three places that have lone pairs: 1 at nitrogen, 2 at the "
            "oxygen atom with the minus sign, 3 at the oxygen atom of the OH group. A table gives a relative of each: "
            "methylamine with the acid methylammonium and a pKa of 10.66, the ethanoate ion with ethanoic acid and 4.76, "
            "water with the oxonium ion and 0.0.")
def richest_pair(c):
    page(c, FULL, H)
    mol = molecules.structure("structures/serinate.yaml")
    d = put(c, lambda cc, p: molecules.lewis(cc, mol, p, bond=1.05, h=(1, 4)), 0.5, 2.9)
    n, oh, o = d.atom(1), d.atom(4), d.atom(7)
    for p, t, at in ((n, "1", (0.6, 0.22)), (o, "2", (0.1, 0.66)), (oh, "3", (0.55, -0.48))):
        ring(c, p, 0.42, RICH)
        words(c, p[0] + at[0], p[1] + at[1], t, RICH)
    rows = [["", "relative that has a number", "acid with H", "p$K_\\mathrm{a}$"],
            ["1", "methylamine", "methylammonium", f"{PKA['methylammonium'][0]:.2f}"],
            ["2", "the ethanoate ion", "ethanoic acid", f"{PKA['ethanoic acid'][0]:.2f}"],
            ["3", "water", "the oxonium ion", f"{PKA['oxonium'][0]:.1f}"]]
    table(c, 5.75, 4.3, (0.4, 3.5, 2.6, 1.0), rows, 0.62)
