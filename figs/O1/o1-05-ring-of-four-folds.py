"""O1, Chapter 5, fig:trn-folds. The folded ring of four and the ring of five with one corner up, from the records."""

import numpy as np
from _o1_05r import page, twist, words

from chb.figlib import FULL, figure, models, molecules

COLOURS = "real"
H = 1.75


@figure("o1-05-ring-of-four-folds", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Two models of the carbon atoms as balls and sticks, seen nearly from the side. In cyclobutane the ring of four carbon atoms is folded along a line "
            "from corner to corner. In cyclopentane one of the five corners stands above the others.")
def folds(c):
    page(c, FULL, H)
    for x, name, n, turn, tilt, say in ((3.4, "cyclobutane", 4, 33, 20, "cyclobutane is folded"),
                                        (10.0, "cyclopentane", 5, 25, 16, "cyclopentane is bent")):
        path = {4: "structures/cyclobutane.yaml", 5: "structures/cyclopentane.yaml"}[n]
        mol = molecules.structure(path)
        xyz = np.array(mol.record["space"]["xyz"], float)
        xyz = xyz - xyz[:n].mean(0)
        axes = np.linalg.svd(xyz[:n])[2]
        at = xyz @ np.array([axes[0], axes[2], np.cross(axes[0], axes[2])]).T
        assert 15 < max(abs(twist(xyz[:n], k)) for k in range(n)) < 50
        models.molecule(c, mol, turn, tilt, 1.35, (x, 2.9), hydrogens=False, xyz=at)
        c.fixed = 0
        words(c, x, 0.4, say)
