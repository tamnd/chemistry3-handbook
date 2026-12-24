"""O2, Chapter 6, fig:alp-find. Five molecules for the check questions of Section 6.1."""

from _o2 import page
from _o2_01 import S3 as S
from _o2_01 import middle, mol, shape, tag

from chb.figlib import FULL, figure

H = 2.05
ESTER = shape("ethyl 3-oxobutanoate", "CC(=O)CC(=O)OCC", [(-2 * S, -0.5), (-S, 0), (-S, 1), (0, -0.5), (S, 0), (S, 1), (2 * S, -0.5), (3 * S, 0), (4 * S, -0.5)])


@figure("o2-06-find-the-alpha-hydrogens", size=(FULL, H), aspect="auto", kind="structure",
        alt="Five skeletons with letters. A: a chain of three carbon atoms with CHO at its end. B: a ring of six carbon atoms with C=O. C: a benzene ring with CHO. "
            "D: a methyl group, C=O, a CH2, a second C=O, then O and an ethyl group. E: a methyl group, C=O, then O and an ethyl group.")
def find(c):
    page(c, FULL, H)
    for letter, what, x, y, bond in (("A", "propanal", 2.0, 3.8, 0.7), ("B", "cyclohexanone", 6.7, 3.85, 0.66), ("C", "benzaldehyde", 11.3, 3.85, 0.62),
                                     ("D", ESTER, 4.0, 1.1, 0.72), ("E", "ethyl-acetate", 10.4, 1.1, 0.72)):
        d = mol(c, what, x, y, bond) if isinstance(what, str) else middle(c, what, x, y, bond)
        tag(c, letter, d.box[0] - 0.45, y + 0.5)
