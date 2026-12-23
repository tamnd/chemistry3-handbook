"""A2, Chapter 5, fig:ifr-stretch-and-bend. The three vibrations of water, with arrows that are far too long. The places are those of structures/water.yaml.

The directions follow from the masses: in each swing the middle of the mass stays in its place, so the oxygen atom goes 16 times less far the other way.
"""

import math

from _a2_05 import FULL, INFRARED, np, page, text

from chb.figlib import figure
from chb.figlib import models as mo
from chb.figlib import molecules

H = 2.35
WATER = molecules.structure("structures/water.yaml")
O, H1, H2 = (np.array(p, float)[:2] for p in ((0, 0.1173, 0), (-0.7572, -0.4692, 0), (0.7572, -0.4692, 0)))
u1, u2 = ((h - O) / np.linalg.norm(h - O) for h in (H1, H2))
n1, n2 = np.array([u1[1], -u1[0]]), np.array([-u2[1], u2[0]])                # across each bond, both to the outside
n1, n2 = (n if n @ u > 0 else -n for n, u in ((n1, np.array([-1, 1])), (n2, np.array([1, 1]))))
MODES = (("both longer", 3657, u1, u2), ("one longer, one shorter", 3756, u1, -u2), ("the angle opens and closes", 1595, n1, n2))
assert abs(math.degrees(math.acos(u1 @ u2)) - 104.48) < 0.1
SCALE = 1.45


@figure("a2-05-stretch-and-bend", size=(FULL, H), kind="molecule-3d",
        alt="A water molecule three times, with arrows at its atoms. Both hydrogen atoms go outward along the bonds, 3657. One goes outward and the other inward, 3756. Both go across the bonds, so that the angle opens, 1595.")
def swings(c):
    page(c, FULL, H)
    for k, (words, note, a, b) in enumerate(MODES):
        x = 2.25 + 4.48 * k
        at = np.array([x, 3.7])
        mo.molecule(c, WATER, scale=SCALE, at=tuple(at))
        for h, d in ((H1, a), (H2, b)):
            p = at + SCALE * h
            if d @ (h - O) < -0.1:                                         # inward: beside the bond, on the outer side
                p = p + 0.42 * n2 - 0.1 * d
                c.arrow(tuple(p), tuple(p + 0.75 * d), color=INFRARED, width=2.0)
            else:
                c.arrow(tuple(p + 0.36 * d), tuple(p + 1.11 * d), color=INFRARED, width=2.0)
        back = -(a + b)                                                    # the way of the oxygen atom
        if np.linalg.norm(back) > 1e-3:
            back = back / np.linalg.norm(back)
            p = at + SCALE * O
            c.arrow(tuple(p + 0.55 * back), tuple(p + 0.85 * back), color=INFRARED, width=1.3)
        text(c, x, 1.15, f"{note} cm$^{{-1}}$", color=INFRARED, size="small")
        text(c, x, 0.5, words, size="small")

