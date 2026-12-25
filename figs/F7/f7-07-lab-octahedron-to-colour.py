"""F7, Chapter 7, fig:apt-lab-net. The net of an octahedron with numbers in the corners, and the four finished bodies."""

import numpy as np
from _f7_07 import BODY, DARK, PAPER, POINT, octahedron, page

from chb.figlib import FULL, figure

H = 3 ** 0.5 / 2
UP, LOW = (1, 2, 3, 1), (4, 6, 5, 4)


def net():
    """The eight triangles as lists of (number, place). The side is 1 and the strip has its lower edge at zero."""
    up = [(n, (k, H)) for k, n in enumerate(UP)]
    low = [(n, (k + 0.5, 0)) for k, n in enumerate(LOW)]
    out = []
    for k in range(3):
        out += [(up[k], low[k], up[k + 1]), (low[k], low[k + 1], up[k + 1])]
    out.append((up[1], up[2], (1, (1.5, 2 * H))))
    out.append((low[2], low[1], (4, (2, -H))))
    return out


@figure("f7-07-lab-octahedron-to-colour", size=(FULL, 2.9), kind="drawing",
        alt="At the left the net: a strip of six equal triangles, with one more triangle on its upper edge and one on its lower edge. The corners have numbers. At the upper edge of the strip they are 1, 2, 3, 1, at its lower edge 4, 6, 5, 4, the upper tip is 1 and the lower tip is 4. At the right the four closed bodies I to IV with their coloured points.")
def lab(c):
    page(c, FULL, 2.9)
    faces = net()
    for f in faces:                                                              # each triangle has the sense of the body
        a, b, d = (np.array(POINT[n], float) for n, _ in f)
        p, q, r = (np.array(xy) for _, xy in f)
        turn = (q - p)[0] * (r - p)[1] - (q - p)[1] * (r - p)[0]
        assert np.linalg.det([a, b, d]) * turn > 0
    assert len({frozenset(n for n, _ in f) for f in faces}) == 8
    s, x0, y0 = 1.72, 0.25, 2.95
    for f in faces:
        spots = [(x0 + s * x, y0 + s * y) for _, (x, y) in f]
        mid = np.mean(spots, axis=0)
        c.path(spots, closed=True, color=DARK, fill=PAPER, width=1.0)
        for (n, _), p in zip(f, spots, strict=True):
            c.text(tuple(np.array(p) + 0.36 * (mid - p)), str(n), size="small")
    for k, (name, word) in enumerate(BODY.items()):
        at = (8.25 + 3.4 * (k % 2), 5.55 - 3.55 * (k // 2))
        octahedron(c, (16, 16, 1.25, at), word, r=0.25, numbered=True, body=True)
        c.text((at[0] - 1.35, at[1] + 1.2), name)
