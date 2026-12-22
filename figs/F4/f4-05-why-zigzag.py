"""F4, Chapter 5, fig:ske-why-zigzag. Hexane from the side: the angle at each carbon makes the zigzag."""

import math

import numpy as np
from _f4_skel import MARK, page

from chb.figlib import FULL, figure, models, molecules

HEXANE = molecules.structure("structures/hexane.yaml")
XYZ = np.asarray(models.mo.solid(HEXANE)[1], float)


def angle(i, j, k):
    u, v = XYZ[i] - XYZ[j], XYZ[k] - XYZ[j]
    return math.degrees(math.acos(u @ v / np.linalg.norm(u) / np.linalg.norm(v)))


ANGLES = [angle(k - 1, k, k + 1) for k in range(1, 5)]
assert all(round(a) in (111, 112) for a in ANGLES) and round(ANGLES[1]) == 111 and np.ptp(XYZ[:6, 2]) < 0.01
S = 0.95


@figure("f4-05-why-zigzag", size=(FULL, 2.0), aspect="auto", kind="molecule-3d",
        alt="A model of hexane from the side. The six carbon atoms make a zigzag, and a mark at one carbon shows the angle of "
            f"{ANGLES[1]:.0f} degrees between its two bonds to carbon. The hydrogens stand above, below, "
            "in front and behind. On the right the same zigzag as a line.")
def why_zigzag(c):
    page(c, FULL, 2.0)
    q = models.view(XYZ, 0, 0)[:, :2]
    a = -math.atan2(*(q[4] - q[0])[::-1])
    turn = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    places = XYZ @ turn.T
    mid = (places.min(axis=0) + places.max(axis=0))[:2] / 2
    models.molecule(c, HEXANE, scale=S, at=np.array([4.1, 2.75]) - S * mid, tilt=0, xyz=places)
    p, v, r = (np.array([4.1, 2.75]) + S * (places[k, :2] - mid) for k in (1, 2, 3))
    if v[1] < p[1]:                                     # the mark goes on a carbon whose hydrogens are on the other side
        p, v, r = (np.array([4.1, 2.75]) + S * (places[k, :2] - mid) for k in (2, 3, 4))
    c.angle(v, *((p, r) if p[0] < r[0] else (r, p)), r=19, color=MARK)
    c.text((v[0], v[1] - 1.05), f"{ANGLES[1]:.0f}°", color=MARK)
    c.text((4.1, 0.35), "the molecule from the side")
    line = [np.array([10.75, 2.75]) + 0.68 * (p[:2] - mid) for p in places[:6]]
    c.path(line, width=1.6, color=MARK)
    c.text((10.75, 0.35), "what the drawing keeps")
