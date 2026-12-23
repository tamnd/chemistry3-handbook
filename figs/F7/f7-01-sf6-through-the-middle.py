"""F7, Chapter 1, fig:kal-sf6. Sulfur hexafluoride with numbers at the fluorine atoms, before and after the inversion."""

import numpy as np
from _f7 import INVERSION, _spot, mark, page

from chb.figlib import FULL, figure, models, molecules
from chb.molecule import solid


@figure("f7-01-sf6-through-the-middle", size=(FULL, 2.3), kind="molecule-3d",
        alt="Sulfur hexafluoride twice, with a purple dotted line through each of its three pairs of fluorine atoms. Before the inversion the number 1 stands at the top, and 2 at the bottom. After it the numbers of each pair have changed places. The picture of the molecule is the same.")
def pairs(c):
    page(c, FULL, 2.3)
    mol = molecules.structure("structures/sulfur-hexafluoride.yaml")
    xyz = np.asarray(solid(mol)[1], float)
    rest = [i for i in range(len(xyz)) if np.linalg.norm(xyz[i]) > 0.5]
    order = []
    for i in sorted(rest, key=lambda i: (-xyz[i][1], -xyz[i][2])):
        if i not in order:
            order += [i, next(j for j in rest if np.allclose(xyz[j], -xyz[i], atol=1e-3))]
    for k in range(2):
        v = (28, 18, 1.05, (3.2 + 7.1 * k, 3.15))
        more = []
        for n, i in enumerate(order):
            j = order[n ^ 1] if k else i
            P = _spot(xyz[j], *v)[0]
            d = np.array(P) - v[3]
            d = d / np.linalg.norm(d)
            off = np.array([0.52, 0.0]) if abs(d[0]) < 0.3 else np.array([0.12 * np.sign(d[0]), 0.55 * np.sign(d[1])])
            more.append((9, lambda P=P, off=off, n=n: c.text((P[0] + off[0], P[1] + off[1]), str(n + 1), gap=0)))
            out = np.array(P) + d * (0.4 if abs(d[0]) < 0.3 else 0.85)
            back = np.array(P) + d * 0.3
            more.append((-9, lambda a=tuple(back), b=tuple(out): c.segment(a, b, color=INVERSION, width=1.0, dash="dotted")))
        models.molecule(c, mol, *v[:2], scale=v[2], at=v[3], more=more)
        c.text((v[3][0], 0.35), ("before", "after the inversion")[k])
    c.arrow((5.9, 3.15), (7.6, 3.15), color=INVERSION, width=1.6)
    c.label((6.55, 3.65), "i", pos="center", color=INVERSION)
    mark(c, (6.95, 3.65), 1, 0.2)
