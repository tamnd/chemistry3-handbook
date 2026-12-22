"""F4, Chapter 5, fig:ske-stearic. Stearic acid with all its atoms and as a skeleton."""

from _f4_skel import MARK, page, skeleton, whole

from chb.figlib import FULL, figure, molecules

ACID = molecules.structure("structures/stearic-acid.yaml")
FULL_ACID = ACID.with_hydrogens()
assert (len(FULL_ACID.atoms), len(FULL_ACID.bonds), len(ACID.atoms), len(ACID.bonds)) == (56, 55, 20, 19)
assert sum(a.h for a in ACID.atoms if a.symbol == "C") == 35


@figure("f4-05-stearic-both-ways", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Stearic acid, C18H36O2, twice. Above with a letter for each of its 56 atoms and 55 bonds. Below as a skeleton: a zigzag "
            "of 17 lines, with a double line to O and a line to OH at one end. It shows 20 atoms and 19 bonds.")
def stearic_both_ways(c):
    page(c, FULL, 2.2)
    whole(c, ACID, (FULL * 1.27, 4.1), bond=0.72)
    c.text((FULL * 1.27, 2.45), "56 atoms and 55 bonds, all drawn", color="mutedtext")
    skeleton(c, ACID, (FULL * 1.27, 1.35))
    c.text((FULL * 1.27, 0.3), "the same molecule: 35 hydrogens are not drawn, and one is", color=MARK)
