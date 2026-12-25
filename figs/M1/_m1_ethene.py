"""A chain of 24 carbon atoms from its bond lengths, its angles and its turns: the same numbers as in the moving figure btl-chain-of-ethene-turn."""

import numpy as np

BOND, ANGLE = 0.154, 112.0                                # nm and degrees, as the text of the chapter has them
STRETCHED = [180.0] * 21
BENT = [180, 180, 60, 180, 180, 180, 60, 60, 180, 180, -60, 180, 180, 60, 180, 60, 180, 180, -60, 180, 180]


def chain(turns):
    """The places in nm: each atom from the three before it, the bond, the angle and the turn round the bond in the middle."""
    a = np.radians(180 - ANGLE)
    p = [np.zeros(3), np.array([BOND, 0, 0]), np.array([BOND * (1 + np.cos(a)), BOND * np.sin(a), 0])]
    for t in np.radians(turns):
        u = (p[-1] - p[-2]) / BOND
        n = np.cross(p[-2] - p[-3], u)
        n = n / np.linalg.norm(n)
        m = np.cross(n, u)
        p.append(p[-1] + BOND * (u * np.cos(a) + m * np.sin(a) * np.cos(t) + n * np.sin(a) * np.sin(t)))
    return np.array(p)


def view(p):
    """Turned so that the longest way lies on the page and the shortest one points at the reader."""
    q = p - p.mean(axis=0)
    _, _, v = np.linalg.svd(q, full_matrices=False)
    if np.linalg.det(v) < 0:
        v[2] = -v[2]
    return q @ v.T


def nearest(p, gap=4):
    """The smallest distance in nm between two atoms with at least `gap` bonds between them."""
    return min(np.linalg.norm(p[i] - p[j]) for i in range(len(p)) for j in range(i + gap, len(p)))
