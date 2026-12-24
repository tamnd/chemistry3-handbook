"""O2, Chapter 1, fig:mov-check-find. Five molecules for the check questions of Section 1.1."""

from _o2 import page
from _o2_01 import mol, tag

from chb.figlib import FULL, figure

H = 2.05
WHO = (("A", "cinnamaldehyde", 1.75, 3.75, 0.52), ("B", "ethyl-acetate", 6.4, 3.75, 0.66), ("C", "acetic-acid", 10.9, 3.75, 0.68),
       ("D", "n-methylethanamide", 3.6, 1.15, 0.68), ("E", "carvone-r", 9.2, 1.2, 0.58))


@figure("o2-01-check-find-the-group", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Five skeletons with letters. A: a benzene ring, a C=C bond and C=O at the end. B: a chain of two carbon atoms, O, then C=O with a methyl group. "
            "C: a methyl group, C=O and OH. D: a methyl group, C=O, NH and a methyl group. E: a ring with C=O and a C=C bond, a methyl group and a side chain.")
def find(c):
    page(c, FULL, H)
    for letter, name, x, y, bond in WHO:
        d = mol(c, name, x + 0.35, y, bond)
        tag(c, letter, d.box[0] - 0.4, y + 0.55)
