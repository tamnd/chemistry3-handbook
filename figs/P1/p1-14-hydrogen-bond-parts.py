"""P1, Chapter 14, fig:sti-hydrogen-bond-parts. Two molecules of water as in ice, and the names of the parts."""

import numpy as np
from _p1_14 import CORNERS, OO, held

from chb.figlib import FULL, domains, figure, models, molecules

VIEW = {"turn": 0, "tilt": 12, "scale": 2.1, "at": (3.7, 2.2)}
ROUND = [np.radians(a) for a in (150, 30, 270)]                # one hydrogen down, one lone pair up, one behind
AWAY = np.array([(1, 0, 0)] + [(-1 / 3, 8 ** 0.5 / 3 * np.cos(a), 8 ** 0.5 / 3 * np.sin(a)) for a in ROUND])
MIRROR = AWAY * (-1, 1, 1)
assert np.allclose(AWAY @ AWAY.T, CORNERS @ CORNERS.T)          # the same four corners, turned


@figure("p1-14-hydrogen-bond-parts", size=(FULL, 2.3), kind="molecule-3d",
        alt="Two water molecules side by side. A hydrogen of the left one points straight at the oxygen of the right one. "
            "It meets a bump there, a lone pair. A dashed line marks the hydrogen bond, and the distance from oxygen to oxygen "
            "is 277 picometres.")
def parts(c):                                           # one unit is 1 cm
    water, far = molecules.structure("structures/water.yaml"), np.array([OO / 100, 0, 0])
    left = np.array([(0, 0, 0), 0.96 * AWAY[0], 0.96 * AWAY[1]])
    right = np.array([far, far + 0.96 * MIRROR[1], far + 0.96 * MIRROR[2]])
    more = models.pieces(c, water, xyz=right, **VIEW)
    more += [domains.lobe(c, o, d, VIEW) for o, d in ((left[0], AWAY[2]), (left[0], AWAY[3]), (far, MIRROR[0]), (far, MIRROR[3]))]
    more.append(held(c, left[1], far, VIEW))
    models.molecule(c, water, xyz=left, more=more, **VIEW)
    p, h, q = (models._place(x, **VIEW)[0] for x in (left[0], left[1], far))
    c.text((p + h) / 2 + (0.6, 1.9), "covalent bond", pos="above")
    c.segment((p + h) / 2 + (0.6, 1.9), (p + h) / 2 + (0.05, 0.12), width=0.5)
    m = h + (0.95, 0)
    c.text(m + (0.5, 1.2), "hydrogen bond", pos="above")
    c.segment(m + (0.5, 1.2), m + (0, 0.12), width=0.5)
    e = q - (1.35, 0.35)
    c.text(e - (0.1, 0.55), "lone pair", pos="below")
    c.segment(e - (0.1, 0.55), e + (0.05, 0), width=0.5)
    y = q[1] - 2.05
    c.arrow(((p + q)[0] / 2, y), (p[0], y), width=0.8)
    c.arrow(((p + q)[0] / 2, y), (q[0], y), width=0.8)
    c.text(((p + q)[0] / 2, y), "277 pm", pos="below")
    c.view(0, 13.0, -0.5, 4.6)
