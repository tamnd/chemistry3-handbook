"""S14, Chapter 6, fig:shp-one-bottle. One molecule of dichloromethane from two sides, and the flat drawing that each side gives."""

import itertools
import math

import numpy as np
from _s14 import page
from _s14_06 import CORNERS, cross, shape

from chb.figlib import WIDE, figure

P = np.array(CORNERS) / math.sqrt(3)                       # Cl, Cl, H, H
K = 1 / math.sqrt(2)
SPIN = np.array([(K, -K, 0), (K, K, 0), (0, 0, 1)])        # a turn on the page, so that the four stand as a plus sign
FIRST = P @ SPIN.T
SECOND = np.stack([P[:, 0], P[:, 2], -P[:, 1]], axis=1) @ SPIN.T
for a, b in itertools.combinations(range(4), 2):           # both are the same molecule: all angles agree
    assert abs(FIRST[a] @ FIRST[b] - SECOND[a] @ SECOND[b]) < 1e-12
assert abs(np.linalg.det(SECOND[:3]) - np.linalg.det(FIRST[:3])) < 1e-12


def ends(way):
    """The symbols up, right, down, left of the flat drawing."""
    out = {}
    for s, d in zip(("Cl", "Cl", "H", "H"), way, strict=True):
        out[max(((0, 1), (1, 0), (0, -1), (-1, 0)), key=lambda u, d=d: u[0] * d[0] + u[1] * d[1])] = s
    return [out[u] for u in ((0, 1), (1, 0), (0, -1), (-1, 0))]


@figure("s14-06-one-bottle", size=(WIDE, 2.75), kind="molecule-3d",
        alt="Above, one model of dichloromethane from two sides, with an arrow that says turn. Below, the flat drawing that each view "
            "gives: in the left one the two Cl are neighbours, in the right one they are across from each other.")
def bottle(c):
    page(c, WIDE, 2.75)
    for x, way, words in ((2.6, FIRST, "Cl are neighbours"), (8.2, SECOND, "Cl are across")):
        shape(c, 4, places=way, bond=1.5, centre="C", ends=["Cl", "Cl", "H", "H"], turn=7, tilt=5, scale=0.95, at=(x, 5.3))
        c.arrow((x, 3.75), (x, 3.2), width=1.3)
        cross(c, (x, 1.75), ends(way), bond=0.95)
        c.text((x, 0.28), words, size="small")
    assert ends(FIRST).index("Cl") + 1 != ends(FIRST)[::-1].index("Cl") and ends(SECOND)[0] == ends(SECOND)[2]
    c.arrow((4.8, 5.3), (6.0, 5.3), width=1.6, both=True)
    c.text((5.4, 5.6), "turn", size="small")
    c.text((5.4, 3.48), "flattened", size="small", color="mutedtext")
    c.text((5.4, 6.7), "one molecule", size="small")
