"""O1, Chapter 8, fig:sub-problem-ring. A ring of three and an open chain with the same leaving group, for a problem."""

import numpy as np
from _o1_08 import page, words

from chb.figlib import WIDE, figure, molecules


@figure("o1-08-problem-three-ring", size=(WIDE, 1.2), kind="structure",
        alt="Two chlorides. Left, chlorocyclopropane: a ring of three carbon atoms, one of them with chlorine. Right, 2-chloropropane: an open chain of three carbon atoms with chlorine at the middle one.")
def three_ring(c):
    page(c, WIDE, 1.2)
    for x, name in ((2.9, "chlorocyclopropane"), (7.9, "2-chloropropane")):
        mol = molecules.structure(f"structures/{name}.yaml")
        xy = np.array(mol.xy)
        middle = (xy.min(axis=0) + xy.max(axis=0)) / 2
        molecules.skeletal(c, mol, at=np.array([x, 1.85]) + molecules.BOND * (xy[0] - middle))
        words(c, x, 0.35, name)
