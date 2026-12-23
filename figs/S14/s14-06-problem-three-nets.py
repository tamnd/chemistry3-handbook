"""S14, Chapter 6, fig:shp-problem-three-nets. Three nets of four equal triangles."""

import itertools
import math

import numpy as np
from _s14 import SHARED, page

from chb.figlib import FULL, figure, tint

H = math.sqrt(3) / 2


def at(i, j):
    """A point of the lattice of equal triangles with edge 1."""
    return np.array([i + j / 2, j * H])


NETS = {"A": [[(0, 0), (1, 0), (0, 1)], [(1, 0), (2, 0), (1, 1)], [(1, 0), (1, 1), (0, 1)], [(0, 1), (1, 1), (0, 2)]],
        "B": [[(0, 0), (1, 0), (0, 1)], [(1, 0), (1, 1), (0, 1)], [(1, 0), (2, 0), (1, 1)], [(2, 0), (2, 1), (1, 1)]],
        "C": [[(1, 0), (2, 0), (1, 1)], [(1, 0), (1, 1), (0, 1)], [(1, 0), (0, 1), (0, 0)], [(1, 0), (0, 0), (1, -1)]]}


@figure("s14-06-problem-three-nets", size=(FULL, 1.7), kind="drawing",
        alt="Three flat nets of four equal triangles with dashed folds. A: a large triangle with a small one in its middle. B: a strip of four "
            "triangles in a row. C: four triangles that all meet at one corner, like a fan.")
def nets(c):
    page(c, FULL, 1.7)
    for (name, faces), x in zip(NETS.items(), (2.4, 6.9, 11.4), strict=True):
        pts = np.array([at(*p) for f in faces for p in f])
        k, middle = 1.55, (pts.min(axis=0) + pts.max(axis=0)) / 2
        put = lambda p, k=k, m=middle, x=x: np.array([x, 2.0]) + k * (at(*p) - m)              # noqa: E731
        edges = {}
        for f in faces:
            assert all(abs(np.linalg.norm(at(*p) - at(*q)) - 1) < 1e-9 for p, q in itertools.combinations(f, 2))
            c.path([put(p) for p in f], closed=True, fill=tint(SHARED, 0.86), color=None)
            for p, q in itertools.combinations(sorted(f), 2):
                edges[p, q] = edges.get((p, q), 0) + 1
        assert sorted(edges.values()).count(2) == 3
        for (p, q), n in edges.items():
            c.segment(put(p), put(q), color=SHARED, width=1.5, dash="dashed" if n == 2 else "solid")
        c.text((x - 1.9, 3.85), rf"\textbf{{{name}}}")
