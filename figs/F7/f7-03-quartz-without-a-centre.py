"""F7, Chapter 3, fig:fbd-quartz. Quartz along its main axis and from the side, and what the inversion makes of it."""

import itertools
import math

import numpy as np
from _f7_03 import INVERSION, TURN, C, page, quartz

from chb.figlib import FULL, elements, figure

AXIS = np.array([4.913437 / 2, 4.913437 * math.sqrt(3) / 6, 0])                 # the threefold axis at (2/3, 1/3) of the cell


def spiral():
    """The atoms of quartz around AXIS, the bonds, and the numbers of the atoms of one spiral from the lowest one up."""
    atoms, bonds = quartz(3, (-1, 0, 1, 2))
    atoms = [(s, q - AXIS) for s, q in atoms]
    near = sorted((n for n, (s, q) in enumerate(atoms) if s == "Si" and np.hypot(q[0], q[1]) < 1.9 and -0.1 < q[2] < 1.4 * C), key=lambda n: atoms[n][1][2])
    chain = [near[0]]
    for a, b in itertools.pairwise(near):
        o = [j for i, j in bonds if i == a and (b, j) in bonds]
        assert len(o) == 1                                                      # one oxygen atom joins two neighbours
        chain += [o[0], b]
    return atoms, bonds, chain


@figure("f7-03-quartz-without-a-centre", size=(FULL, 3.1), kind="crystal",
        alt="Left quartz, seen along the main axis: silicon atoms with the numbers 0, 1 and 2 for their heights, and beside it one spiral of the chain Si-O-Si-O from the side. A blue bent arrow goes from 0 over 1 to 2 around the axis. Right the same after the inversion: the numbers 1 and 2 have changed places, the bent arrow runs the other way round, and the spiral climbs the other way.")
def both(c):
    page(c, FULL, 3.1)
    atoms, bonds, chain = spiral()
    c.segment((6.73, 0.5), (6.73, 7.5), color="light", width=0.8)
    ways = []
    for x, sign, words in ((0, 1, "quartz"), (6.85, -1, "after the inversion")):
        k, at = 0.44, (x + 2.2, 4.3)
        put = lambda q, at=at, s=sign, k=k: (at[0] + k * s * q[0], at[1] + k * s * q[1])
        layer = {n for n, (s, q) in enumerate(atoms) if -0.1 < q[2] < C - 0.5 and np.hypot(q[0], q[1]) < 4.75 and s == "Si"}
        ox = {}
        for i, j in bonds:
            ox.setdefault(j, []).append(i)
        flat = {tuple(np.round(atoms[n][1][:2], 1)): n for n in layer}
        for j, pair in ox.items():
            ends = [flat.get(tuple(np.round(atoms[i][1][:2], 1))) for i in pair]
            if len(pair) == 2 and None not in ends:
                for i in ends:
                    c.segment(put(atoms[i][1]), put(atoms[j][1]), color="muted", width=1.1)
                c.circle(put(atoms[j][1]), 0.09, color=None, fill="#DC2626")
        steps = {}
        for n in layer:
            h = round(atoms[n][1][2] / (C / 3))
            h = (sign * h) % 3
            elements.atom(c, put(atoms[n][1]), "Si", 0.2, show="none")
            c.label(put(atoms[n][1]), str(h), pos="center", size="footnotesize", tick=True)
            if np.hypot(*atoms[n][1][:2]) < 1.9:
                p = put(atoms[n][1])
                steps[h] = math.degrees(math.atan2(p[1] - at[1], p[0] - at[0]))
        by = (steps[1] - steps[0] + 180) % 360 - 180
        assert abs(abs(by) - 120) < 1 and abs((steps[2] - steps[1] - by + 180) % 360 - 180) < 1
        ways.append(by > 0)
        t = np.radians(np.linspace(steps[0] + 0.05 * by, steps[0] + 1.95 * by, 40))
        c.path([(at[0] + 0.33 * math.cos(u), at[1] + 0.33 * math.sin(u)) for u in t], color=TURN, width=1.8, arrow="->")
        # from the side: the page has x to the right and the main axis up
        k, foot = 0.62, (x + 5.45, 1.75)
        height = max(atoms[n][1][2] for n in chain)
        side = lambda q, foot=foot, s=sign, k=k, top=height: (foot[0] + k * s * q[0], foot[1] + k * (q[2] if s > 0 else top - q[2]))
        depth = {n: -sign * atoms[n][1][1] for n in chain}
        items = [(depth[n], "atom", n, None) for n in chain] + [((depth[a] + depth[b]) / 2, "bond", a, b) for a, b in itertools.pairwise(chain)]
        c.segment((foot[0], 1.35), (foot[0], 6.7), color=TURN, width=1.0, dash="dashed")
        for d, kind, a, b in sorted(items, key=lambda t: t[0]):
            if kind == "bond":
                c.segment(side(atoms[a][1]), side(atoms[b][1]), color="ink" if d > 0 else "muted", width=2.4 if d > 0 else 1.2)
            else:
                s = atoms[a][0]
                elements.atom(c, side(atoms[a][1]), s, (0.24 if s == "Si" else 0.17) * (1.12 if d > 0 else 0.92), show="none")
        c.text((x + 2.2, 1.0), "along the axis", size="small")
        c.text((x + 5.3, 1.0), "from the side", size="small")
        c.text((x + 3.4, 7.35), words, color="ink" if sign > 0 else INVERSION)
    assert ways[0] != ways[1]
