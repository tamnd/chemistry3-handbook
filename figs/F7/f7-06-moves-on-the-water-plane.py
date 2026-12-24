"""F7, Chapter 6, fig:chr-water-plane. Water in the plane of y and z, with its axis and its two mirrors."""

import numpy as np
from _f7 import axis, page, plane
from _f7_06 import MIRROR, TURN, X, Y, Z, dart, models, molecules, spot3

from chb.figlib import WIDE, figure

VIEW = (34, 17, 1.75, (5.0, 3.55))


@figure("f7-06-moves-on-the-water-plane", size=(WIDE, 3.1), kind="molecule-3d",
        alt="A molecule of water in space with its oxygen atom at the top. One orange square, the mirror yz, holds all three atoms. A second one, the mirror xz, stands across the first and goes through the oxygen atom only. The two squares cross in the blue upright axis C2. Small arrows show x, y and z.")
def water(c):
    page(c, WIDE, 3.1)
    v = VIEW
    mol = molecules.structure("structures/water.yaml")
    xyz = np.array([(0, 0.1173, 0), (-0.7572, -0.4692, 0), (0.7572, -0.4692, 0)])
    more = plane(c, (0, 0, 1), *v, half=1.35) + plane(c, (1, 0, 0), *v, half=1.35) + axis(c, (0, 1, 0), 2, *v, half=1.62)
    models.molecule(c, mol, v[0], v[1], scale=v[2], at=v[3], xyz=xyz, more=more)
    c.label((1.75, 1.1), r"\sigma(yz)", pos="center", color=MIRROR)
    c.label((7.75, 0.75), r"\sigma(xz)", pos="center", color=MIRROR)
    c.label((5.65, 7.35), "C_2", pos="center", color=TURN)
    w = (VIEW[0], VIEW[1], 0.75, (9.3, 5.6))
    for way, color, word in (((1, 0, 0), X, "x"), ((0, 1, 0), Y, "y"), ((0, 0, 1), Z, "z")):
        for _, draw in dart(c, w, (0, 0, 0), 1.3 * np.array(way), color, 1.8):
            draw()
        c.label(spot3(1.65 * np.array(way), w)[0], word, pos="center", size="small", color=color)
