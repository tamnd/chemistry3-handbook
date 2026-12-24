"""Lewis drawings of wrong or special cases for O2, with each atom, bond and lone pair by hand. A right structure comes from structures/ or mechanisms/."""

import math

import numpy as np
from _o2_01 import ink


def lew(c, atoms, bonds, pairs=(), at=(0.0, 0.0), bond=0.9, signs=()):
    """atoms: {name: (letters, x, y)} in units of a bond. bonds: [(name, name, order)]. pairs: [(name, degrees)], one lone pair in this direction.
    signs: [(name, degrees, "+" or "-")]. Gives {name: place}."""
    spot = {n: np.asarray(at, float) + bond * np.array([x, y], float) for n, (_, x, y) in atoms.items()}
    for a, b, order in bonds:
        p, q = spot[a], spot[b]
        u = (q - p) / np.linalg.norm(q - p)
        n = np.array([-u[1], u[0]])
        for s in {1: (0,), 2: (-0.05, 0.05), 3: (-0.09, 0, 0.09)}[order]:
            c.segment(p + (0.2 if atoms[a][0] else 0) * u + s * n, q - (0.2 if atoms[b][0] else 0) * u + s * n, color="ink", width=0.9)
    for n, (letters, _, _) in atoms.items():
        if letters:
            c.label(spot[n], f"\\mathrm{{{letters}}}", pos="center", color=ink(letters[0]) if letters[0] not in "CHRZ" else "ink")
    for n, deg in pairs:
        a = math.radians(deg)
        u = np.array([math.cos(a), math.sin(a)])
        for s in (-0.07, 0.07):
            c.circle(spot[n] + 0.26 * u + s * np.array([-u[1], u[0]]), 0.03, color=None, fill="ink")
    for n, deg, sign in signs:
        a = math.radians(deg)
        c.label(spot[n] + 0.33 * np.array([math.cos(a), math.sin(a)]), f"\\scriptstyle{sign}", pos="center", gap=0)
    return spot
