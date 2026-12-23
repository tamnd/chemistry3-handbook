"""O1, Chapter 5, fig:trn-decane. Four shapes of decane with 0, 2, 3 and 4 gauche bonds, and the distance of the ends of each."""

import numpy as np
from _o1_05 import chain, ends, page, words

from chb.figlib import FULL, figure, models, molecules

COLOURS = "real"
H = 3.0
SHAPES = ((180,) * 7, (180, 60, 180, 180, -60, 180, 180), (60, 180, 180, 60, 180, 60, 180), (60, 60, 180, 60, 60, 180, 180))
FAR = [round(ends(chain(s), 10) + 1e-9, 1) for s in SHAPES]
assert FAR == [11.3, 7.7, 8.0, 4.6]


@figure("o1-05-decane-ball", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Four models of one molecule of decane with ten carbon atoms. The first is a stretched zigzag with 11.3 ångströms between "
            "the ends. The others have two, three and four gauche bonds, and their ends are 7.7, 8.0 and 4.6 ångströms apart. The last "
            "one is a small ball.")
def decane_ball(c):
    page(c, FULL, H)
    mol = molecules.structure("structures/decane.yaml")
    for k, (shape, far) in enumerate(zip(SHAPES, FAR, strict=True)):
        x, y = 3.5 + 6.6 * (k % 2), 5.9 - 3.7 * (k // 2)
        xyz = chain(shape)
        xyz = xyz - xyz[:10].mean(0)
        axes = np.linalg.svd(xyz[:10])[2]                  # the widest side of the chain lies in the page
        axes[2] = np.cross(axes[0], axes[1])
        models.molecule(c, mol, 12, 14, 0.4, (x, y), xyz=xyz @ axes.T)
        bent = sum(t != 180 for t in shape)
        words(c, x, y - 1.75, f"{bent or 'no'} gauche bonds, ends {far} Å apart")
