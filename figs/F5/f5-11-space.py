"""F5, Chapter 11, Section 4: rings in space, and drawings that lead the eye wrong.

The places in space come from the records in structures/. `flat` turns a molecule so that its two longest directions lie in the
plane of the paper; `see` then turns it about the upright axis and tilts it about the level one, as the moving figure
turn-cholesterol does.
"""

import itertools

import numpy as np
from _f5_11 import BAD, CHOSEN, FINE, GOOD, LOST, RAW, STRUT, Graph, link, net, page, ring, tint

from chb.figlib import FULL, figure, molecules
from chb.figlib import molecules as mo

ROUND = molecules.structure("structures/cholesterol.yaml")
CAGE = molecules.structure("structures/adamantane.yaml")


def heavy(mol):
    """The atoms besides hydrogen in space, and their bonds from 0."""
    full, places = mo.solid(mol)
    keep = [i for i, a in enumerate(full.atoms) if a.symbol != "H"]
    new = {i: k for k, i in enumerate(keep)}
    return np.asarray(places, float)[keep], [(new[b.a], new[b.b]) for b in full.bonds if b.a in new and b.b in new], [full.atoms[i].symbol for i in keep]


def flat(p):
    """The first direction goes along the molecule and the third one stands on it. The signs are fixed by hand."""
    q = p - p.mean(axis=0)
    _, _, axes = np.linalg.svd(q)
    axes = np.array([a * np.sign(a[np.argmax(abs(a))]) for a in axes])
    if np.linalg.det(axes) < 0:
        axes[2] *= -1
    return q @ axes.T


def see(p, turn, tilt):
    """x to the right, y up, z towards the eye."""
    a, b = np.radians(turn), np.radians(tilt)
    x, y, z = p[:, 0] * np.cos(a) + p[:, 2] * np.sin(a), p[:, 1], -p[:, 0] * np.sin(a) + p[:, 2] * np.cos(a)
    return np.stack([x, y * np.cos(b) - z * np.sin(b), y * np.sin(b) + z * np.cos(b)], axis=1)


def in_rings(n, bonds):
    """A bond is in a ring when its ends are joined without it."""
    out = set()
    for k, (a, b) in enumerate(bonds):
        near, seen = {i: [] for i in range(n)}, {a}
        for j, (p, q) in enumerate(bonds):
            if j != k:
                near[p].append(q)
                near[q].append(p)
        todo = [a]
        while todo:
            for j in near[todo.pop()]:
                if j not in seen:
                    seen.add(j)
                    todo.append(j)
        if b in seen:
            out.add(k)
    return out


def ways_of_six(bonds):
    """The rings with six corners, as sets of atoms."""
    joined = {frozenset(b) for b in bonds}
    n = max(max(b) for b in bonds) + 1
    found = set()
    for six in itertools.combinations(range(n), 6):
        inside = [b for b in joined if b <= set(six)]
        if len(inside) == 6 and all(sum(i in b for b in inside) == 2 for i in six):
            found.add(six)
    return sorted(found)


def cage(c, p, bonds, at, scale, r, lit=()):
    order = sorted(range(len(bonds)), key=lambda k: p[bonds[k][0]][2] + p[bonds[k][1]][2])
    for k in order:
        a, b = bonds[k]
        on = a in lit and b in lit
        link(c, at + scale * p[a][:2], at + scale * p[b][:2], color=CHOSEN if on else RAW if not lit else "light", width=3.2 if on else 1.8)
    for k in sorted(range(len(p)), key=lambda k: p[k][2]):
        c.circle(at + scale * p[k][:2], r, n=36, fill=tint(CHOSEN, 0.7) if k in lit else "white", color=CHOSEN if k in lit else "ink", width=1.1)


@figure("f5-11-cage-counts-three", size=(0.95 * FULL, 2.45), kind="drawing",
        alt="The cage of adamantane without its hydrogens, with ten carbon atoms and twelve bonds. On the right the same cage four times and smaller, each time with another ring of six bonds in blue. Below: the eye finds 4, and 12 minus 10 plus 1 is 3.")
def counts(c):
    w = 2.54 * 0.95 * FULL
    page(c, 0.95 * FULL, 2.45)
    p, bonds, _ = heavy(CAGE)
    assert (len(p), len(bonds)) == (10, 12)
    six = ways_of_six(bonds)
    assert len(six) == 4
    # one corner with three carbon neighbours points up, and the cage is turned a little
    near = {i: [b if a == i else a for a, b in bonds if i in (a, b)] for i in range(10)}
    top = next(i for i in range(10) if len(near[i]) == 3)
    q = p - p.mean(axis=0)
    up = q[top] / np.linalg.norm(q[top])
    side = q[near[top][0]] - up * (q[near[top][0]] @ up)
    side /= np.linalg.norm(side)
    q = np.stack([q @ side, q @ up, q @ np.cross(side, up)], axis=1)
    q = see(q, 22, 12)
    cage(c, q, bonds, np.array([2.75, 3.5]), 1.05, 0.2)
    c.text((2.75, 0.95), STRUT + "10 atoms, 12 bonds")
    for k, lit in enumerate(six):
        cage(c, q, bonds, np.array([7.1 + 3.4 * (k % 2), 4.75 - 2.35 * (k // 2)]), 0.55, 0.1, lit)
    c.text((8.8, 0.95), STRUT + "4 rings for the eye")
    c.label((w / 2, 0.35), r"12 - 10 + 1 = 3", pos="center")


TURN, TILT = 0, -75


@figure("f5-11-turn-cholesterol", size=(FULL, 2.2), kind="drawing",
        alt="Cholesterol in space without hydrogens, twice. Left from above: four blue rings side by side and grey bonds in the chain. Right the same molecule tilted by 75 degrees, almost from the side: the rings are a wavy band and not flat. "
            "Below stands 31 minus 28 plus 1 is 4, for both.")
def turn(c):
    page(c, FULL, 2.2)
    p, bonds, symbols = heavy(ROUND)
    rings = in_rings(len(p), bonds)
    assert (len(p), len(bonds), len(rings)) == (28, 31, 20) and symbols.count("O") == 1
    q = flat(p)
    for x, turn_, tilt, words in ((3.4, 0, 0, "from above"), (10.06, TURN, TILT, "tilted by 75 degrees")):
        r = see(q, turn_, tilt)
        at = np.array([x, 3.3])
        for k in sorted(range(len(bonds)), key=lambda k: r[bonds[k][0]][2] + r[bonds[k][1]][2]):
            a, b = bonds[k]
            link(c, at + 0.36 * r[a][:2], at + 0.36 * r[b][:2], color=CHOSEN if k in rings else RAW, width=3.0 if k in rings else 1.8)
        for k in range(len(p)):
            c.circle(at + 0.36 * r[k][:2], 0.085, n=24, fill=BAD if symbols[k] == "O" else "white", color=BAD if symbols[k] == "O" else "ink", width=0.9)
        c.text((x, 1.0), STRUT + words)
    c.label((6.73, 0.4), r"31 - 28 + 1 = 4", pos="center")


@figure("f5-11-error-program-sees-shape", size=(FULL, 2.3), kind="drawing",
        alt="Left, six carbon discs joined in a ring, but one is pulled far to the right, so that two long lines run to it and it looks like no ring. The program says 6 minus 6 plus 1 is 1. Right, seven discs in a chain that is bent round "
            "until its two ends lie on each other. No bond joins the ends. It looks closed, and the program says 6 minus 7 plus 1 is 0.")
def shape(c):
    page(c, FULL, 2.3)
    g = Graph("C1CCCCC1")
    at = [np.array(p) for p in ((5.9, 2.4), (2.1, 4.3), (1.0, 4.35), (0.6, 3.3), (0.95, 2.2), (2.0, 2.05))]
    net(c, g, at, r=0.25)
    c.text((3.3, 1.2), STRUT + "It looks open.")
    c.label((3.3, 0.55), r"6 - 6 + 1 = 1\ \mathrm{ring}", pos="center", color=GOOD)
    h = Graph("CCCCCCC")
    six = ring(6, (10.1, 3.45), 1.25, start=0)
    net(c, h, [*six, six[0] + np.array([0.12, -0.3])], r=0.25, fills={1: tint(LOST, 0.7), 7: tint(LOST, 0.7)})
    c.text((11.95, 3.9), STRUT + "atom 1", pos="right", gap=0, size=FINE, color=LOST)
    c.text((11.95, 2.95), STRUT + "atom 7", pos="right", gap=0, size=FINE, color=LOST)
    c.text((10.1, 1.2), STRUT + "It looks closed.")
    c.label((10.1, 0.55), r"6 - 7 + 1 = 0\ \mathrm{rings}", pos="center", color=GOOD)
    assert (len(g.rings()), len(h.rings())) == (1, 0)
    c.segment((6.95, 0.3), (6.95, 5.5), color="light", width=1.0)


@figure("f5-11-check-rings", size=(0.95 * FULL, 1.75), kind="drawing",
        alt="Three graphs of points and lines. A: five points on a circle, each joined to the two that are not beside it, so that the lines form a star. B: four points as a square with its four sides and both diagonals. C: seven points in a "
            "bent chain whose two ends come close together but are not joined.")
def check(c):
    w = 2.54 * 0.95 * FULL
    page(c, 0.95 * FULL, 1.75)
    five = ring(5, (w / 6, 2.6), 1.35)
    four = ring(4, (w / 2, 2.55), 1.4, start=135)
    seven = [np.array([5 * w / 6, 2.55]) + 1.35 * np.array([np.cos(t), np.sin(t)]) for t in np.radians(np.linspace(75, 75 - 325, 7))]
    kinds = (("A", five, [(k, (k + 2) % 5) for k in range(5)], 1), ("B", four, list(itertools.combinations(range(4), 2)), 3), ("C", seven, [(k, k + 1) for k in range(6)], 0))
    for k, (name, at, bonds, rings) in enumerate(kinds):
        assert len(bonds) - len(at) + 1 == rings
        for a, b in bonds:
            c.segment(at[a], at[b], color=RAW, width=1.8)
        for p in at:
            c.circle(p, 0.13, n=32, fill="ink", color="ink")
        c.text((w * (2 * k + 1) / 6, 0.4), STRUT + name)
