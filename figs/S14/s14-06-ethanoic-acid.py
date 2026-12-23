"""S14, Chapter 6, fig:shp-ethanoic-acid. A carbon with a tetrahedron beside a carbon with a flat triangle.

The record has no places in space. They are built here from rounded lengths and angles: a drawing, and no measurement."""

import math

import numpy as np
from _s14 import LONE, SHARED, page
from _s14_06 import IDEAL, built, flat, models

from chb.figlib import FULL, figure, tint


def away(origin, angle, r):
    return np.asarray(origin, float) + r * np.array([math.cos(math.radians(angle)), math.sin(math.radians(angle)), 0])


C2 = np.zeros(3)
C1, O1, O2 = away(C2, 180, 1.50), away(C2, 55, 1.21), away(C2, -69, 1.36)
H4 = away(O2, 5, 0.97)
S, T = math.sin(math.radians(IDEAL)), math.cos(math.radians(180 - IDEAL))
H123 = [C1 + 1.09 * np.array([-T, S * math.cos(math.radians(a)), S * math.sin(math.radians(a))]) for a in (90, 210, 330)]
assert all(abs(np.linalg.norm(h - C2) - np.linalg.norm(H123[0] - C2)) < 1e-9 for h in H123)
ATOMS = [("C", C1), ("C", C2), ("O", O1), ("O", O2), *(("H", h) for h in H123), ("H", H4)]
BONDS = [(0, 1, 1), (1, 2, 2), (1, 3, 1), (0, 4, 1), (0, 5, 1), (0, 6, 1), (3, 7, 1)]


@figure("s14-06-ethanoic-acid", size=(FULL, 2.05), kind="molecule-3d",
        alt="Left, the Lewis structure of ethanoic acid. Right, the model. Behind the first carbon there is a pale orange tetrahedron through "
            "its three H and the second carbon. Behind the second carbon there is a pale green triangle through C, O and O.")
def acid(c):
    page(c, FULL, 2.05)
    atoms = [("C", 0, 0), ("C", 1, 0), ("O", 1.6, 0.9), ("O", 1.6, -0.9), ("H", -1, 0), ("H", 0, 1), ("H", 0, -1), ("H", 2.6, -0.9)]
    flat(c, (1.7, 2.9), atoms, BONDS[:3] + [(0, 4, 1), (0, 5, 1), (0, 6, 1), (3, 7, 1)], [(2, 150), (2, -30), (3, 195), (3, -75)], bond=1.12)
    view = {"turn": -24.0, "tilt": 16.0, "at": (10.0, 3.0), "scale": 1.15}
    put = lambda p: models._place(np.asarray(p, float), **view)[0]                     # noqa: E731
    more = [(-50, lambda: c.path([put(p) for p in (C1, O1, O2)], closed=True, fill=tint(SHARED, 0.78), color=SHARED, width=0.6)),
            (-60, lambda: [c.path([put(p) for p in q], closed=True, fill=tint(LONE, 0.8), color=LONE, width=0.6)
                           for q in ((H123[0], H123[1], H123[2]), (H123[0], H123[1], C2), (H123[1], H123[2], C2), (H123[0], H123[2], C2))])]
    built(c, ATOMS, BONDS, more=more, **view)
    c.arrow((5.75, 2.9), (6.45, 2.9), width=1.4)
    c.text((7.7, 0.35), "4 groups: tetrahedron", size="small", color=LONE)
    c.text((11.5, 0.35), "3 groups: flat triangle", size="small", color=SHARED)
