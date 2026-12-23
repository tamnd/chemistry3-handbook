"""O1, Chapter 1, fig:car-frames. A chain, a branch, a ring and a cage of ten carbon atoms, without the hydrogens."""

from itertools import combinations

import numpy as np
from _o1_01 import STRUT, page, read

from chb.figlib import FULL, figure, models

COLOURS = "real"
FRAMES = (("decane", "a chain", 1.95, 9), ("2-methylnonane", "a branch", 5.8, 9), ("cyclodecane", "a ring", 9.2, 10), ("adamantane", "a cage", 12.0, 12))


def open_view(xyz):
    """The view in which the smallest distance between two balls on the page is as large as it can be."""
    def least(way):
        q = models.view(xyz, *way)[:, :2]
        return min(np.hypot(*(a - b)) for a, b in combinations(q, 2))

    return max(((turn, tilt) for turn in range(0, 180, 10) for tilt in range(0, 91, 10)), key=least)


@figure("o1-01-carbon-frame-3d", size=(FULL, 1.6), aspect="auto", kind="molecule-3d",
        alt="Four models of ten carbon atoms each, without the hydrogens: a chain with nine bonds, a chain with one branch and nine bonds, a ring "
            "with ten bonds, and a cage with twelve bonds.")
def frames(c):
    page(c, FULL, 1.6)
    for name, words, x, bonds in FRAMES:
        mol = read(name)
        assert sum(a.symbol == "C" for a in mol.atoms) == 10 and len(mol.bonds) == bonds
        xyz = np.asarray(models.mo.solid(mol)[1], float)[:10]
        if name == "adamantane":                       # one corner of the cage points up, and we look from a little above
            up = xyz[7] - xyz.mean(axis=0)
            up /= np.linalg.norm(up)
            side = np.cross(up, xyz[1] - xyz[7])
            side /= np.linalg.norm(side)
            s, t = np.radians(12), np.radians(14)
            side, back = np.cos(s) * side + np.sin(s) * np.cross(up, side), np.cos(s) * np.cross(up, side) - np.sin(s) * side
            seen = xyz @ np.array([side, np.cos(t) * up - np.sin(t) * back, np.cos(t) * back + np.sin(t) * up]).T
        else:
            seen = models.view(xyz, *open_view(xyz))
        q = seen[:, :2]
        a = 0.0
        if name in ("decane", "2-methylnonane"):                    # the long way of the chain lies level on the page
            d = q[8] - q[0]
            a = -np.arctan2(d[1], d[0])
        k = {"cyclodecane": 0.4, "adamantane": 0.52}.get(name, 0.34)
        turnto = np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
        q = q @ turnto
        mid = (q.min(axis=0) + q.max(axis=0)) / 2
        z = seen[:, 2]
        at = np.array([x, 2.35]) + k * (q - mid)
        parts = [((z[b.a] + z[b.b]) / 2 - 0.01, b) for b in mol.bonds] + [(z[i], i) for i in range(10)]
        for _, it in sorted(parts, key=lambda t: t[0]):
            if isinstance(it, int):
                c.circle(at[it], 0.17, n=40, fill="#3F4650", color="#111827", width=0.6)
                c.circle(at[it] + np.array([-0.05, 0.06]), 0.035, n=14, fill="#E5E7EB", color=None)
            else:
                c.segment(at[it.a], at[it.b], color="#111827", width=2.6)
        c.text((x, 0.75), STRUT + words)
        c.text((x, 0.3), STRUT + name, color="mutedtext")
