"""Shared by the figures of the problems and of the wrong ideas of P1, Chapter 11: rings with letters, and the numbers of the answers.

The measured moments are those of Nelson, Lide and Maryott, NSRDS-NBS 10 (1967). The angles are those of CCCBDB, release 22.
"""

import itertools
import math

import numpy as np
from _p1_11 import BEST

from chb.figlib import domains

TURN = np.radians


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def cross(fold):
    """Four unit vectors: two opposite ones `fold` degrees above the plane, and two as far below it."""
    a = TURN(fold)
    return np.array([(np.cos(a), np.sin(a), 0), (-np.cos(a), np.sin(a), 0), (0, -np.sin(a), np.cos(a)), (0, -np.sin(a), -np.cos(a))])


FIVE_RING = np.array([(0, 1, 0), (0, -1, 0), *[(np.sin(t), 0, np.cos(t)) for t in TURN([18, 90, 162, 234, 306])]])
CUBE = np.array(list(itertools.product((1, -1), repeat=3))) / np.sqrt(3)
_flat, _high = np.sqrt(2 / 3), 1 / np.sqrt(3)
TURNED = np.array([(_flat * np.cos(t), s * _high, _flat * np.sin(t)) for s, first in ((1, 45), (-1, 0)) for t in TURN(first + np.arange(4) * 90)])
OCTAHEDRON = np.array([(0, 1, 0), (0, 0, 1), (1, 0, 0), (0, 0, -1), (-1, 0, 0), (0, -1, 0)])
PRISM = np.array([unit((np.sin(t), h, np.cos(t))) for h in (0.75, -0.75) for t in TURN([30, 150, 270])])
HEXAGON = np.array([(np.sin(t), 0, np.cos(t)) for t in TURN(np.arange(6) * 60)])


def distances(places):
    """The different distances between two of the places: how many ways there are to choose two of them."""
    return {round(float(np.linalg.norm(np.subtract(a, b))), 6) for a, b in itertools.combinations(places, 2)}


# The numbers of the answers.
for _fold, _sum in ((0, 3.828), (10, 3.802), (35.264, 3.674)):
    _a = TURN(_fold)
    assert round(domains.energy(cross(_fold)), 3) == _sum == round(1 / np.cos(_a) + 4 / np.sqrt(2 + 2 * np.sin(_a) ** 2), 3)
assert min((domains.energy(cross(f / 10)), f / 10) for f in range(700))[1] == 35.3 and round(domains.energy(cross(35.264)), 4) == BEST[4]
assert round(domains.energy(FIVE_RING), 3) == 14.453 and round(domains.energy(CUBE[1:]), 3) == 14.806
assert round(domains.energy(CUBE), 3) == 19.741 and round(domains.energy(TURNED), 3) == 19.682
assert [len(distances(p)) for p in (OCTAHEDRON, PRISM, HEXAGON)] == [2, 3, 3]
RINGS = {way: 2 * 1.69 * math.cos(math.radians(a / 2)) for way, a in (("o", 60), ("m", 120), ("p", 180))}
assert [round(x, 2) for x in RINGS.values()] == [2.93, 1.69, 0]


def ring(c, at, chlorine=(), size=0.95):
    """A ring of six C with letters, drawn flat, as benzene. The places in `chlorine` have a Cl, all others an H; 0 is on top."""
    at = np.asarray(at, float)
    way = [np.array([math.sin(math.radians(60 * k)), math.cos(math.radians(60 * k))]) for k in range(6)]
    for k in range(6):
        a, b = at + size * way[k], at + size * way[(k + 1) % 6]
        d = b - a
        c.segment(a + 0.24 * d, b - 0.24 * d, width=1.0)
        if k % 2 == 0:
            inside = 0.13 * unit(at - (a + b) / 2)
            c.segment(a + 0.3 * d + inside, b - 0.3 * d + inside, width=1.0)
        c.text(a, "C", pos="center")
        c.segment(at + (size + 0.2) * way[k], at + (size + 0.52) * way[k], width=1.0)
        c.text(at + (size + 0.76) * way[k], "Cl" if k in chlorine else "H", pos="center", color="accent" if k in chlorine else "ink")
