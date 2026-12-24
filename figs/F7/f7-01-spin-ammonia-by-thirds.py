"""F7, Chapter 1, fig:kal-ammonia-spin. Ammonia on its axis at 0, 40 and 120 degrees, seen nearly along the axis."""

import math

import numpy as np
from _f7 import SAME, TURN, _spot, axis, page
from _f7_01 import cross, hook

from chb.figlib import FULL, figure, models, molecules
from chb.molecule import solid

TILT, SCALE = 52, 1.55


@figure("f7-01-spin-ammonia-by-thirds", size=(FULL, 2.1), kind="molecule-3d",
        alt="Ammonia seen from above at three angles. At 0 degrees and at 120 degrees the three hydrogen atoms stand in three grey rings, and a green hook stands beside the number. At 40 degrees they stand between the rings, with a red cross.")
def spin(c):
    page(c, FULL, 2.1)
    mol = molecules.structure("structures/ammonia.yaml")
    old = np.asarray(solid(mol)[1], float)
    for k, by in enumerate((0, 40, 120)):
        at = (2.3 + 4.4 * k, 2.95)
        v = (90, TILT, SCALE, at)
        a = math.radians(by)
        new = np.stack([old[:, 0] * math.cos(a) + old[:, 2] * math.sin(a), old[:, 1], old[:, 2] * math.cos(a) - old[:, 0] * math.sin(a)], axis=1)
        rings = []
        for p in old[1:]:
            P, z = _spot(p, *v)
            rings.append((z - 0.6, lambda P=P: c.circle(P, 0.56, color="muted", width=1.0, dash="dashed")))
        models.molecule(c, mol, *v[:2], scale=SCALE, at=at, xyz=new, more=[*axis(c, (0, 1, 0), 3, *v, half=1.15), *rings])
        fits = min(np.linalg.norm(new[1] - q) for q in old[1:]) < 1e-3
        assert fits == (by % 120 == 0)
        c.label((at[0] - 0.3, 0.4), f"{by}^\\circ", pos="center", color=TURN if by else SAME)
        (hook if fits else cross)(c, (at[0] + 0.55, 0.4))
