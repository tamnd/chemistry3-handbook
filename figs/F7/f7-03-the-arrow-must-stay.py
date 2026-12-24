"""F7, Chapter 3, fig:fbd-stay. Three positions of an arrow on ammonia and on boron trifluoride, with the wrong places in grey."""

import math

import numpy as np
from _f7 import _spot
from _f7_02 import Y, fits, mirror, read
from _f7_03 import GHOST, RED, dart, page, shown, spin, tag

from chb.figlib import FULL, figure


def moves(normals, flat):
    """The list of moves: the turns about y, the mirrors along it, and with flat the same after the mirror across."""
    first = [spin(120 * k) for k in range(3)] + [mirror(n) for n in normals]
    return first + ([mirror(Y) @ m for m in first] if flat else [])


@figure("f7-03-the-arrow-must-stay", size=(FULL, 3.4), kind="molecule-3d",
        alt="Two rows of three pictures. Upper row, ammonia with a red arrow: along the axis it stays, with a green hook; slanted and across it is carried to grey places, with a red cross. Lower row, boron trifluoride: the upright arrow is turned down by the plane of the molecule, the slanted one and the one in the plane are carried around, three red crosses.")
def stay(c):
    page(c, FULL, 3.4)
    for row, (name, flat) in enumerate((("ammonia", False), ("boron-trifluoride", True))):
        model = read(name, (0, 1, 0) if flat else (0, -1, 0))
        far = [p for p in model[1] if np.hypot(p[0], p[2]) > 0.5]
        normals = [np.cross(p, Y) for p in far]
        group = moves(normals, flat)
        assert len(far) == 3 and all(fits(far, m) for m in group) and len(group) == (12 if flat else 6)
        way = np.array([far[0][0], 0, far[0][2]]) / np.hypot(far[0][0], far[0][2])
        aside = max((spin(60 + 120 * k) @ way for k in range(3)), key=lambda q: _spot(q, 20, 24, 1, (0, 0))[0][0])
        for k, tip in enumerate((np.array(Y, float), math.sin(math.radians(50)) * aside + math.cos(math.radians(50)) * np.array(Y), aside)):
            v = (20, 24, 0.72, (2.6 + 4.3 * k, 6.35 - 4.2 * row))
            places = []
            for m in group:
                q = m @ tip
                if all(np.linalg.norm(q - p) > 0.01 for p in [tip, *places]):
                    places.append(q)
            assert (not places) == (row == 0 and k == 0)
            long, more = 2.35, []
            for q in places:
                more += dart(c, v, 0.55 * q, long * q, GHOST, 1.7)
            more += dart(c, v, 0.55 * tip, long * tip, RED, 2.4, 0.5)
            shown(c, model, v, more)
            tag(c, (v[3][0] + 1.75, v[3][1] + 1.25), not places, 0.22)
    for k, words in enumerate(("along the axis", "at a slant", "across the axis")):
        c.text((2.6 + 4.3 * k, 0.3), words, size="small")
    c.segment((0.6, 4.3), (12.9, 4.3), color="light", width=0.8)
