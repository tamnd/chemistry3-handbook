"""F4, Chapter 5, fig:ske-circle. Toluene with lines and with a circle, and naphthalene, where the circles mislead."""

from _f4_skel import COUNT, MARK, MINUS, page, skeleton

from chb.figlib import FULL, figure, molecules

TOLUENE = molecules.structure("structures/toluene.yaml")
NAPHTHALENE = molecules.structure("structures/naphthalene.yaml")
assert sum(b.order == 2 for b in TOLUENE.bonds) == 3 and sum(b.order == 2 for b in NAPHTHALENE.bonds) == 5


@figure("f4-05-circle-or-lines", size=(FULL, 1.8), aspect="auto", kind="drawing",
        alt="Toluene with three double lines in its ring, and the same with a circle in the ring. Naphthalene, two rings with one side in "
            "common, with five double lines, and the same with two circles. Below stands: ten electrons, and: looks like twelve.")
def circle_or_lines(c):
    page(c, FULL, 1.8)
    for x, mol, how, words, colour in ((1.7, TOLUENE, "lines", "three double lines", MARK), (4.5, TOLUENE, "circle", "six electrons", MARK),
                                       (7.9, NAPHTHALENE, "lines", "ten electrons", COUNT), (11.35, NAPHTHALENE, "circle", "looks like twelve", MINUS)):
        skeleton(c, mol, (x, 2.9), bond=0.85, aromatic=how)
        c.text((x, 0.95), r"\strut " + words, color=colour)
    c.text((3.1, 0.35), r"\strut toluene")
    c.text((9.7, 0.35), r"\strut naphthalene")
    c.segment((6.05, 0.4), (6.05, 4.2), color="light", width=0.8)
