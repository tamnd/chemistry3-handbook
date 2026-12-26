"""M1, Chapter 8, fig:cei-crowd. Models of 2,4,6-trimethylheptane and 2,2,4,4,6,6-hexamethylheptane."""

import numpy as np
from _m1_08 import FULL, GREY, W, figure, molecules, page, words

from chb import molecule as mo
from chb.figlib import models

ROWS = (("2-4-6-trimethylheptane", "one group on each second atom", 116), ("2-2-4-4-6-6-hexamethylheptane", "two groups on each second atom", 124))


def middle_angles(mol):
    """The angles at the CH2 atoms, in degrees, with the places turned so that the longest direction lies across the page."""
    full, xyz = mo.solid(mol)
    xyz = np.array(xyz, float)
    near = {i: [b.b if b.a == i else b.a for b in full.bonds if i in (b.a, b.b)] for i in range(len(full.atoms))}
    carbon = [i for i, a in enumerate(full.atoms) if a.symbol == "C"]
    out = []
    for i in carbon:
        cs = [j for j in near[i] if full.atoms[j].symbol == "C"]
        if len(cs) == 2:
            u, v = xyz[cs[0]] - xyz[i], xyz[cs[1]] - xyz[i]
            out.append((i, float(np.degrees(np.arccos(u @ v / np.linalg.norm(u) / np.linalg.norm(v))))))
    p = xyz - xyz[carbon].mean(axis=0)
    _, _, axes = np.linalg.svd(p[carbon])
    axes[2] = np.cross(axes[0], axes[1])
    return out, p @ axes.T


@figure("m1-08-crowd-in-the-chain", size=(FULL, 2.5), kind="molecule-3d",
        alt="Two ball and stick models of short chains. Left, 2,4,6-trimethylheptane, with room between the methyl groups. Right, 2,2,4,4,6,6-hexamethylheptane, where the methyl groups fill the space around the chain. The angle at the middle carbon atoms is 116 degrees on the left and 124 degrees on the right.")
def f(c):
    page(c, FULL, 2.5)
    for k, (name, text, angle) in enumerate(ROWS):
        mol = molecules.structure(f"structures/{name}.yaml")
        found, xyz = middle_angles(mol)
        assert found and round(sum(a for _, a in found) / len(found)) == angle, found
        x = W * (0.25 + 0.5 * k)
        models.molecule(c, mol, turn=0, tilt=18, scale=0.62, at=(x, 3.5), xyz=xyz)
        words(c, x, 0.95, text)
        words(c, x, 0.45, f"angle at the CH$_2$: {angle}°", GREY)
