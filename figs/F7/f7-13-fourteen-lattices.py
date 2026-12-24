"""F7, Chapter 13, fig:wlp-fourteen. One box of each of the 14 lattices in space."""

import itertools
import math

import numpy as np
from _f7_13 import STEP, page

from chb.figlib import FULL, figure

def slant(alpha, beta, gamma, a, b, c):
    """The three edges from their lengths and the angles between them in degrees."""
    x, y, z = (math.cos(math.radians(w)) for w in (alpha, beta, gamma))
    s = math.sqrt(1 - z * z)
    u = (x - y * z) / s
    return [(a, 0, 0), (b * z, b * s, 0), (c * y, c * u, c * math.sqrt(1 - y * y - u * u))]


MORE = {"P": [], "R": [], "I": [(0.5, 0.5, 0.5)], "C": [(0.5, 0.5, 0), (0.5, 0.5, 1)],
        "F": [(0.5, 0.5, 0), (0.5, 0.5, 1), (0.5, 0, 0.5), (0.5, 1, 0.5), (0, 0.5, 0.5), (1, 0.5, 0.5)]}
ORTHO, TETRA, CUBE = slant(90, 90, 90, 0.85, 1.1, 1.45), slant(90, 90, 90, 1.0, 1.0, 1.6), slant(90, 90, 90, 1.1, 1.1, 1.1)
MONO = slant(90, 108, 90, 0.95, 1.1, 1.35)
BOXES = [("triclinic", "P", slant(80, 104, 74, 0.95, 1.1, 1.35)), ("monoclinic", "P", MONO), ("monoclinic", "C", MONO), *(("orthorhombic", k, ORTHO) for k in "PCIF"),
         ("tetragonal", "P", TETRA), ("tetragonal", "I", TETRA), ("rhombohedral", "R", slant(74, 74, 74, 1.0, 1.0, 1.0)), ("hexagonal", "P", slant(90, 90, 120, 1.0, 1.0, 1.5)),
         *(("cubic", k, CUBE) for k in "PIF")]


@figure("f7-13-fourteen-lattices", size=(FULL, 3.3), kind="drawing",
        alt="Fourteen boxes in two rows. Upper row: triclinic P, monoclinic P and C, orthorhombic P, C, I and F. Lower row: tetragonal P and I, rhombohedral R, hexagonal P, cubic P, I and F. Dark points stand at the corners, and red points in the middle of the box or of its faces.")
def f(c):
    page(c, FULL, 3.3)
    number = 0
    for k, (name, more, box) in enumerate(BOXES):
        E = np.array(box) * 1.02
        def at(p, E=E):
            x, y, z = np.array(p, dtype=float) @ E
            return np.array([x + 0.33 * y, z + 0.27 * y])
        corners = [at(p) for p in itertools.product((0, 1), repeat=3)]
        mid = (np.min(corners, axis=0) + np.max(corners, axis=0)) / 2
        o = np.array([0.98 + 1.915 * (k % 7), 6.35 - 3.95 * (k // 7)]) - mid
        for d in range(3):
            for u, v in itertools.product((0, 1), repeat=2):
                p, q = [u, v], [u, v]
                p.insert(d, 0)
                q.insert(d, 1)
                hidden = d != 1 and p[1] == 1 and ((d == 0 and p[2] == 0) or (d == 2 and p[0] == 0)) or (d == 1 and p[0] == 0 and p[2] == 0)
                c.segment(tuple(o + at(p)), tuple(o + at(q)), **({"color": "muted", "width": 0.7, "dash": "dotted"} if hidden else {"color": "ink", "width": 1.0}))
        for p in corners:
            c.circle(tuple(o + p), 0.075, color=None, fill="ink")
        for p in MORE[more]:
            c.circle(tuple(o + at(p)), 0.085, color="ink", fill=STEP, width=0.5)
        number += 1
        c.text((0.98 + 1.915 * (k % 7), 4.85 - 3.95 * (k // 7)), more)
        same = [i for i, b in enumerate(BOXES) if b[0] == name]
        if k == same[0]:
            x, w, y = 0.98 + 1.915 * (sum(same) / len(same) % 7), 1.915 * len(same) / 2 - 0.15, 4.5 - 3.95 * (k // 7)
            c.segment((x - w, y), (x + w, y), color="light", width=1.0)
            c.text((x, y - 0.27), name, size="small")
    assert number == 14 and len({(n, m) for n, m, _ in BOXES}) == 14
