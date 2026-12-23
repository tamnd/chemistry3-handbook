"""O1, Chapter 5, fig:trn-decalins. The two decalins, drawn from their places in space, with the hydrogens where the rings meet."""

import numpy as np
from _o1_05r import CENTRE, DEAR, page, unit, words

from chb.figlib import FULL, figure, molecules

H = 1.95


def drawing(c, name, at, tilt, turn, scale):
    mol = molecules.structure(name)
    xyz = np.array(mol.record["space"]["xyz"], float)
    r = xyz[:10] - xyz[:10].mean(0)
    axes = np.linalg.svd(r)[2]
    axes[2] = np.cross(axes[0], axes[1])
    q = (xyz - xyz[:10].mean(0)) @ axes.T                    # long side, short side, thin side
    a, b = np.radians(turn), np.radians(tilt)
    x = q[:, 0] * np.cos(a) + q[:, 1] * np.sin(a)
    d = -q[:, 0] * np.sin(a) + q[:, 1] * np.cos(a)
    p = np.stack([x, q[:, 2] * np.cos(b) + d * np.sin(b)], axis=1) * scale + at
    far = np.linalg.norm(xyz[:, None] - xyz[None], axis=2)
    for i in range(10):
        for j in range(i):
            if far[i, j] < 1.65:
                shared = {i, j} == {3, 8}
                c.segment(p[i], p[j], color=CENTRE if shared else "ink", width=2.6 if shared else 1.2)
    for i in (3, 8):
        h = next(j for j in range(10, len(xyz)) if far[i, j] < 1.2)
        end = p[i] + 0.8 * unit(p[h] - p[i])
        c.segment(p[i], end - 0.17 * unit(p[h] - p[i]), color=DEAR, width=1.0)
        c.text(end, "H", color=DEAR)


@figure("o1-05-two-rings-in-one", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two molecules of two chairs that share one bond. In trans-decalin the two hydrogen atoms at the shared bond stand on opposite sides and the "
            "molecule is flat and long. In cis-decalin they stand on one side and the two rings make an angle, as a roof does.")
def two_rings(c):
    page(c, FULL, H)
    drawing(c, "structures/decalin-trans.yaml", np.array([3.4, 2.9]), 16, 12, 0.95)
    drawing(c, "structures/decalin-cis.yaml", np.array([10.1, 2.8]), 28, 150, 0.95)
    words(c, 3.4, 0.45, r"\textit{trans}: no flip")
    words(c, 10.1, 0.45, r"\textit{cis}: both rings flip together")
