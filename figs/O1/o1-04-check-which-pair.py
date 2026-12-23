"""O1, Chapter 4, fig:psh-check-pair. Three places with lone pairs in one molecule, for the check question."""

from _o1_04 import page, put, words

from chb.figlib import FULL, figure, molecules

H = 1.85


@figure("o1-04-check-which-pair", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A molecule in a row: an NH2 group with a lone pair, marked a, a CH2 group, a carbon atom with a double bond to "
            "an oxygen atom with two lone pairs, marked b, and at the same carbon atom a second NH2 group with a lone pair, "
            "marked c.")
def check_which_pair(c):
    page(c, FULL, H)
    mol = molecules.structure("structures/glycinamide.yaml")
    d = put(c, lambda cc, p: molecules.lewis(cc, mol, p, bond=1.35, h=(1, 5)), 3.6, 2.3)
    for i, t, dx, dy in ((1, "a", -0.45, -0.4), (4, "b", 0.62, 0.0), (5, "c", 0.0, -0.62)):
        p = d.atom(i)
        words(c, p[0] + dx, p[1] + dy, t, "accent")
