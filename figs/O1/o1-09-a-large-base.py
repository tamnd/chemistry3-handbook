"""O1, Chapter 9, fig:eli-large-base. The bromide with one inner hydrogen atom, and a small and a large base, all as large as their room."""

import numpy as np
from _o1_08 import PAINT, RADIUS, _area, carry, seen
from _o1_09 import RIGHT, mo, page, record, words

from chb.figlib import FULL, figure


def about(p, o, axis, deg):
    k = np.asarray(axis, float) / np.linalg.norm(axis)
    t, q = np.radians(deg), p - o
    return o + q * np.cos(t) + np.cross(k, q) * np.sin(t) + np.outer(q @ k, k) * (1 - np.cos(t))


def bromide():
    """2-Bromo-2,3-dimethylbutane with C2 at the origin, C3 on its left, and the inner H (atom 11) up, opposite to Br (atom 7)."""
    mol, p = carry(record("2-bromo-2-3-dimethylbutane"), 4, 2, (-1, 0, 0))
    behind = [0, 1, 2, 7, 8, 9, 10, 11, 12, 13]             # C3 with its two methyl groups and all hydrogen atoms of these three
    turn = lambda q, n: np.arctan2(q[n][2], q[n][1])
    p[behind] = about(p[behind], p[3], (1, 0, 0), np.degrees(turn(p, 6) + np.pi - turn(p, 10)))
    p = about(p, p[3], (1, 0, 0), -np.degrees(turn(p, 10)))
    assert abs(abs(np.degrees(turn(p, 10) - turn(p, 6))) - 180) < 1e-6 and p[10][1] > 0
    return mol, p


def base(name, oxygen, carbon, h, along, others, leave):
    """The base with its oxygen atom 2.2 angstroms from the hydrogen atom h, turned to where it has room and shows its oxygen atom."""
    along = along / np.linalg.norm(along)
    o = h + 2.2 * along
    best = None
    side = np.cross(along, (0, 0, 1))
    for roll in range(0, 360, 15):
        d = about(np.array([-np.cos(np.radians(115)) * along + np.sin(np.radians(115)) * side / np.linalg.norm(side)]), np.zeros(3), along, roll)[0]
        for spin in range(0, 120, 20):
            mol, p = carry(record(name), oxygen, carbon, d)
            p = about(p, np.zeros(3), d, spin) + o
            keep = [i for i in range(len(p)) if i + 1 not in (*leave, oxygen)]
            room = min(2.7, min(np.linalg.norm(p[i] - q) for i in keep for q in others)) - 0.5 * d[2]
            if best is None or room > best[0]:
                best = (room, p, mol)
    return best


@figure("o1-09-a-large-base", size=(FULL, 2.6), kind="molecule-3d",
        alt="Two pictures with balls as large as the room that the atoms take. Left, the ethoxide ion with its red oxygen atom at the inner hydrogen atom of the bromide, "
            "which is green. Right, the tert-butoxide ion, whose three methyl groups surround the oxygen atom, at an outer hydrogen atom.")
def large_base(c):
    page(c, FULL, 2.9)
    mol, p = bromide()
    outer = max((k for k in range(14, 20)), key=lambda k: p[k][1] + p[k][2])
    for x, name, o, first, target, leave, say in ((3.4, "ethanol", 3, 2, 10, (9,), "ethoxide at the inner hydrogen"), (10.1, "2-ethoxy-2-methylpropane", 3, 4, outer, None, "\\emph{tert}-butoxide at an outer hydrogen")):
        owner = min(range(6), key=lambda k: np.linalg.norm(p[k] - p[target]))
        full, places = mo.solid(record(name))
        places = np.asarray(places, float)
        if leave is None:                                     # tert-butoxide is the ether without its ethyl group
            leave = [k + 1 for k in range(len(places)) if min(range(7), key=lambda i, k=k: np.linalg.norm(places[i] - places[k])) in (0, 1)]
        room, q, _ = base(name, o, first, p[target], p[target] - p[owner], p, leave)
        keep = [k for k in range(len(q)) if k + 1 not in leave]
        kinds = [mol.atoms[k].symbol for k in range(len(p))] + [full.atoms[k].symbol for k in keep]
        balls, shapes = seen(np.vstack([p, q[keep]]), [RADIUS[s] for s in kinds], 0, 0)
        for k in np.argsort(balls[:, 2]):
            for line in shapes[k]:
                if abs(_area(line)) > 0.02:
                    c.path(np.array([x, 2.15]) + 0.42 * np.asarray(line), closed=True, fill="#34B3A0" if k == target else PAINT[kinds[k]], color="ink", width=0.55)
        words(c, x, 0.25, say, RIGHT)
