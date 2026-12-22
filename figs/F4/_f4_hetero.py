"""Shared by the figures of F4 Chapter 10 on rings with other atoms and on two rings: the way round a ring that the names
use, the place of the first atom on the page, numbers inside a chosen ring, and the nine places of purine."""

import math

import numpy as np
from chb.figlib import tint
from chb.figlib.molecules import FILL

from _f4_ring import bonded, straight, turned

FIRST = "OSN"                            # which atom has the number 1


def way(mol, ring=None):
    """The atoms of a ring from place 1 on. The count begins at O, or else S, or else N, and the other atoms that are not
    carbon get the lowest numbers. In a nitrogen ring the N with a hydrogen goes first."""
    ring = list(ring or [n + 1 for n in mol.rings()[0]])
    ways = [r[k:] + r[:k] for r in (ring, ring[::-1]) for k in range(len(ring))]
    symbol = {n: mol.atoms[n - 1].symbol for n in ring}
    top = min((FIRST.index(s) for s in symbol.values() if s != "C"))

    def rank(w):
        return (symbol[w[0]] != FIRST[top], places(mol, w), -mol.atoms[w[0] - 1].h)

    return bonded(mol, min(ways, key=rank))


def places(mol, w):
    """The numbers of the atoms that are not carbon."""
    return [k for k, n in enumerate(w, 1) if mol.atoms[n - 1].symbol != "C"]


def tip(mol, atom, ring, deg=90.0, flip=False):
    """The drawing turned so that the atom lies in the direction deg from the middle of its ring."""
    m = turned(mol, 0, flip)
    mid = np.mean([m.xy[n - 1] for n in ring], axis=0)
    x, y = np.asarray(m.xy[atom - 1]) - mid
    return turned(m, deg - math.degrees(math.atan2(y, x)))


def inside(c, drawn, numbers, ring, colour, d=0.34, size="scriptsize"):
    """Numbers at atoms, each one toward the middle of the ring that is given."""
    mid = np.mean([drawn.atom(n) for n in ring], axis=0)
    for n, text in numbers.items():
        p = np.asarray(drawn.atom(n), float)
        ink = colour[n] if isinstance(colour, dict) else colour
        c.label(p + d * (mid - p) / np.hypot(*(mid - p)), rf"\mathbf{{{text}}}", pos="center", color=ink, size=size)


def beside(c, drawn, numbers, colour, d=0.27, size="scriptsize"):
    """Numbers beside atoms: numbers is {atom: (text, direction in degrees)}."""
    for n, (text, deg) in numbers.items():
        a = math.radians(deg)
        p = np.asarray(drawn.atom(n), float) + d * np.array([math.cos(a), math.sin(a)])
        c.label(tuple(p), rf"\mathbf{{{text}}}", pos="center", color=colour[n] if isinstance(colour, dict) else colour, size=size)


def floor(c, points, colour, k=0.8):
    """A light ground inside a ring."""
    c.polygon([tuple(p) for p in points], fill=tint(colour, k), color=None, layer=FILL)


def purine(mol, w):
    """The usual drawing of the nine places w of a purine: the ring of six on the left, place 1 at the left side."""
    bonded(mol, w[:6])
    assert all(b - 1 in mol._near(a - 1) for a, b in ((w[4], w[6]), (w[6], w[7]), (w[7], w[8]), (w[8], w[3])))
    assert places(mol, w) == [1, 3, 7, 9]
    for flip in (False, True):
        m = straight(mol, w[3], w[4], 90, flip)
        if m.xy[w[0] - 1][0] < m.xy[w[3] - 1][0]:
            return m
    raise ValueError("no such drawing")


def nine(c, drawn, w, six, five, d=0.34, which=range(1, 10)):
    """The nine numbers: 1 to 6 in the ring of six, 7 to 9 in the ring of five."""
    inside(c, drawn, {w[k - 1]: str(k) for k in which if k < 7}, w[:6], six, d)
    inside(c, drawn, {w[k - 1]: str(k) for k in which if k > 6}, (w[3], w[4], w[6], w[7], w[8]), five, d)


PURINE = (2, 1, 9, 8, 4, 3, 5, 6, 7)                  # structures/purine.yaml and purine-9h.yaml
CAFFEINE = (9, 11, 13, 5, 6, 7, 2, 3, 4)
THEOBROMINE = (9, 10, 12, 5, 6, 7, 2, 3, 4)
