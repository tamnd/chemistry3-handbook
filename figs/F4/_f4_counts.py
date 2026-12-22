"""How many forms a square or an octahedron has with given ligands, by a count of all ways and of all turns."""

import itertools

import numpy as np

SQUARE = [(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0)]
OCTAHEDRON = [(0, 0, 1), (0, 0, -1), (1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0)]


def moves(places, mirrors=False):
    """The turns that take the shape into itself, as orders of its places. With mirrors, the mirror images too."""
    out = set()
    for order in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            m = np.zeros((3, 3), int)
            for row, (col, sign) in enumerate(zip(order, signs, strict=True)):
                m[row, col] = sign
            if not mirrors and round(np.linalg.det(m)) != 1:
                continue
            to = [tuple(int(v) for v in m @ np.array(p)) for p in places]
            if set(to) == set(places):
                out.add(tuple(places.index(p) for p in to))
    return out


def forms(places, ligands, mirrors=False):
    """The number of forms that no turn makes equal. With mirrors, a form and its mirror image are one."""
    group = moves(places, mirrors)
    return len({min(tuple(way[k] for k in g) for g in group) for way in set(itertools.permutations(ligands))})
