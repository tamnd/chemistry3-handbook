"""Shared by the figures of F4 Chapter 10: a molecule turned on the page, numbers at the places of a ring, and a plain
ring of six with groups on it.

The corners of a plain ring have the numbers 0 to 5, from the top corner with the clock. One unit is one centimetre.
"""

import math
from dataclasses import replace

import numpy as np
from chb.figlib import molecules

from _f4_skel import (
    BOND,
    COUNT,
    MARK,
    MINUS,
    PLUS,
    centred,
    cross,
    hook,
    page,
    skeleton,
    tint,
)

STRUT = r"\strut "
GROUPS = {"X": COUNT, "Y": MARK, "Z": PLUS}


def turned(mol, deg=0.0, flip=False):
    """The same molecule with its drawing turned against the clock, after a flip from left to right if asked."""
    a = math.radians(deg)
    s = -1 if flip else 1
    return replace(mol, xy=[(s * x * math.cos(a) - y * math.sin(a), s * x * math.sin(a) + y * math.cos(a)) for x, y in mol.xy])


def straight(mol, a, b, deg=0.0, flip=False):
    """The drawing turned so that the line from atom a to atom b (numbers from 1) has the direction deg."""
    m = turned(mol, 0, flip)
    (x0, y0), (x1, y1) = m.xy[a - 1], m.xy[b - 1]
    return turned(m, deg - math.degrees(math.atan2(y1 - y0, x1 - x0)))


def molecule(c, mol, p, bond=BOND, around=(), **kw):
    """The skeleton of a molecule. The middle of its box is at p, or the middle of the atoms around."""
    if not around:
        return skeleton(c, mol, p, bond, **kw)
    mid = np.mean([mol.xy[n - 1] for n in around], axis=0)
    first = np.asarray(p, float) + bond * (np.asarray(mol.xy[0]) - mid)
    return molecules.skeletal(c, mol, first, bond, **kw)


def locants(c, drawn, numbers, colour=COUNT, inside=0.36, out=(), gap=0.3, lit=None):
    """Numbers at atoms: numbers is {atom: text}. Each one stands inside the ring of its atom, or beside it if the atom is
    in out. lit is {atom: colour} for the ones with a colour of their own."""
    rings = [set(r) for r in drawn.mol.rings()]
    for n, text in numbers.items():
        p = np.asarray(drawn.atom(n), float)
        own = [r for r in rings if n - 1 in r]
        ink = (lit or {}).get(n, colour)
        if n in out or not own:
            near = [np.asarray(drawn.atom(k + 1)) - p for k in drawn.mol._near(n - 1)]
            u = -np.sum([v / np.hypot(*v) for v in near], axis=0)
            q = p + gap * u / np.hypot(*u)
        else:
            mid = np.mean([drawn.at[k] for k in min(own, key=len)], axis=0)
            q = p + inside * (mid - p) / np.hypot(*(mid - p))
        c.label(q, rf"\mathbf{{{text}}}", pos="center", color=ink, size="scriptsize")


def upright(mol, group, ring, deg=90.0, flip=False):
    """The drawing with the bond from an atom of the ring to its group in the direction deg."""
    return straight(mol, ring, group, deg, flip)


def bonded(mol, way):
    """Check that the atoms of a way (numbers from 1) go round a ring, and give the way."""
    assert all(b - 1 in mol._near(a - 1) for a, b in zip(way, way[1:] + way[:1], strict=True)), way
    return way


def carried(mol, way):
    """The places on the way, from 1, that carry a group."""
    return [k for k, n in enumerate(way, 1) if any(m + 1 not in way for m in mol._near(n - 1))]


def corner(p, k, r):
    a = math.radians(90 - 60 * k)
    return (p[0] + r * math.cos(a), p[1] + r * math.sin(a))


def ring(c, p, r=BOND, marks=None, numbers=None, size=0.17, stub=0.36, colour="ink", letters=True, colours=None):
    """A ring of six with alternate double lines. marks is {corner: letter}: a disc with its letter outside the corner.
    numbers is {corner: text}, inside."""
    at = [corner(p, k, r) for k in range(6)]
    for k in range(6):
        a, b = np.array(at[k]), np.array(at[(k + 1) % 6])
        c.segment(a, b, color=colour, width=molecules.LINE)
        if k % 2 == 0:
            m = np.array(p)
            c.segment(a + 0.16 * (m - a) + 0.05 * (b - a), b + 0.16 * (m - b) + 0.05 * (a - b), color=colour, width=molecules.LINE)
    for k, letter in (marks or {}).items():
        ink = (colours or GROUPS).get(letter, MARK)
        c.segment(at[k], corner(p, k, r + stub), color=colour, width=molecules.LINE)
        q = corner(p, k, r + stub + size * 0.6)
        c.circle(q, size, n=40, fill=tint(ink, 0.75) if letters else ink, color=ink, width=0.8)
        if letters:
            c.label(q, rf"\mathrm{{{letter}}}", pos="center", size="scriptsize", color=ink)
    for k, text in (numbers or {}).items():
        c.label(corner(p, k, r * 0.56), rf"\mathbf{{{text}}}", pos="center", size="scriptsize", color=COUNT)



def ways(kinds):
    """All ways to put groups on six corners, in heaps of the ones that a turn or a flip of the ring makes equal. kinds is
    a string such as "XYZ"."""
    from itertools import permutations
    seen, heaps = set(), []
    for spots in permutations(range(6), len(kinds)):
        w = [""] * 6
        for s, k in zip(spots, kinds, strict=True):
            w[s] = k
        if tuple(w) in seen:
            continue
        heap = {tuple(v[(i + t) % 6] for i in range(6)) for v in (w, w[::-1]) for t in range(6)}
        seen |= heap
        heaps.append(sorted(heap, reverse=True))
    return heaps


assert [len(ways(k)) for k in ("X", "XX", "XY", "XXX", "XXY", "XYZ")] == [1, 3, 3, 3, 6, 10]
assert sorted(len(h) for h in ways("XX")) == [3, 6, 6] and sum(len(h) for h in ways("XYZ")) == 120

__all__ = ["BOND", "COUNT", "GROUPS", "MARK", "MINUS", "PLUS", "STRUT", "bonded", "carried", "centred", "corner", "cross", "hook", "locants", "molecule",
           "page", "ring", "skeleton", "straight", "tint", "turned", "upright", "ways"]
