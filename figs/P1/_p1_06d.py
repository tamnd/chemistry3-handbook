"""Shared by the figures of P1, Sections 6.5 and 6.6: the orbitals of hydrogen with n = 1 to 3, with lengths in pm. The text
has the same numbers."""

import math
import random

import numpy as np
from _p1_06 import A0

from chb import orbitals

PLUS, MINUS = "#0F6868", "#3B2F2F"        # the two signs of an orbital
RING = "#B3471B"                          # a node


def shell(n, l, r):
    """Of 10,000 dots, how many lie in a shell of 1 pm at the distance r in pm."""
    return 1e4 / A0 * float((r / A0 * orbitals.radial(n, l, r / A0)) ** 2)


STEP = 0.5
GRID = np.arange(STEP / 2, 3000, STEP)                                  # pm


def _shares(n, l):
    w = (GRID / A0 * orbitals.radial(n, l, GRID / A0)) ** 2 * STEP / A0
    assert abs(w.sum() - 1) < 1e-4, (n, l, w.sum())
    return np.cumsum(w)


def inside(n, l, r):
    """The share of the dots inside a ball of the radius r in pm."""
    return float(np.interp(r, GRID + STEP / 2, _shares(n, l)))


def peaks(n, l):
    f = [shell(n, l, r) for r in GRID[:2400]]
    return [round(float(GRID[i])) for i in range(1, len(f) - 1) if f[i - 1] < f[i] >= f[i + 1]]


NODES = {(2, 0): (2 * A0,), (3, 0): ((9 - 3 * math.sqrt(3)) / 2 * A0, (9 + 3 * math.sqrt(3)) / 2 * A0), (3, 1): (6 * A0,)}
for (_n, _l), _rs in NODES.items():
    assert len(_rs) == _n - _l - 1
    for _r in _rs:
        assert abs(float(orbitals.radial(_n, _l, _r / A0))) < 1e-9
assert [round(r) for r in NODES[2, 0] + NODES[3, 0]] == [106, 101, 376]
assert [abs(a - b) <= 1 for a, b in zip(peaks(2, 0) + peaks(2, 1), (40, 277, 212))] == [True] * 3
assert abs(inside(2, 0, 2 * A0) - 0.0527) < 5e-4 and abs(inside(1, 0, A0) - 0.3233) < 1e-3


def slice_dots(n, l, m, count, seed=6):
    """Places (y, z, sign) in pm in a thin slice through the nucleus, the plane x = 0: a place comes with a chance that
    follows the square of the orbital there."""
    rnd = random.Random(seed)
    w = np.cumsum(GRID * orbitals.radial(n, l, GRID / A0) ** 2)
    top = max(orbitals.ANGULAR[l, m](0.0, math.sin(t), math.cos(t)) ** 2 for t in np.linspace(0, math.pi, 181))
    out = []
    while len(out) < count:
        r = float(GRID[int(np.searchsorted(w, rnd.random() * w[-1]))]) + STEP * (rnd.random() - 0.5)
        t = 2 * math.pi * rnd.random()
        a = float(orbitals.ANGULAR[l, m](0.0, math.sin(t), math.cos(t)))
        if rnd.random() * float(top) <= a * a:
            out.append((r * math.sin(t), r * math.cos(t), 1 if a * float(orbitals.radial(n, l, r / A0)) > 0 else -1))
    return out
