"""O1, Chapter 5, fig:trn-cholesterol. The skeleton of cholesterol from its edge and from its face."""

import numpy as np
from _o1_05r import page, words

from chb.figlib import FULL, figure, models, molecules

H = 2.75


@figure("o1-05-cholesterol-frame", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Two views of a model of cholesterol without its hydrogen atoms. From the edge the four rings make a thin plate with two methyl groups on one side. "
            "From the face you see three rings of six, one ring of five, an oxygen atom at one end and a chain of eight carbon atoms at the other.")
def frame(c):
    page(c, FULL, H)
    mol = molecules.structure("structures/cholesterol.yaml")
    xyz = np.array(mol.record["space"]["xyz"], float)
    ring = xyz[8:27]                                        # the carbon atoms of the frame, without the side chain
    axes = np.linalg.svd(ring - ring.mean(0))[2]
    axes[2] = np.cross(axes[0], axes[1])
    q = (xyz - xyz[:28].mean(0)) @ axes.T
    if q[0, 0] < 0:
        q = q * (-1, 1, -1)
    edge = np.stack([q[:, 0], q[:, 2], -q[:, 1]], axis=1)
    if edge[27, 1] < edge[8:27, 1].mean():
        edge, q = edge * (-1, -1, 1), q * (-1, 1, -1)
        edge, q = edge * (1, 1, 1), q
    models.molecule(c, mol, 0, 6, 0.55, (6.7, 5.5), hydrogens=False, xyz=edge)
    models.molecule(c, mol, 0, 0, 0.55, (6.7, 2.3), hydrogens=False, xyz=q)
    words(c, 1.0, 6.5, "from the edge")
    words(c, 1.0, 3.7, "from the face")
