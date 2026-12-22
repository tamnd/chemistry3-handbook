"""P1, Chapter 10, fig:lew-opening. Chlorine and oxygen as cubes, as dots and as lines, after Lewis 1916."""

import numpy as np
from _p1_10 import MARK, Dots, draw

from chb.figlib import FULL, figure
from chb.figlib import tint

CL2 = Dots([("Cl", 0, 0), ("Cl", 1.05, 0)], {(0, 1): 1}, [6, 6])
O2 = Dots([("O", 0, 0), ("O", 1.05, 0)], {(0, 1): 2}, [4, 4])
assert (CL2.electrons, O2.electrons) == (14, 12) and CL2.full and O2.full
U, G = 0.95, np.array([0.42, 0.3])          # the side of a cube, and the way to its back face


def corner(p, i, j, k):
    return np.array(p) + np.array([i * U, j * U]) + k * G


def cubes(c, at, face):
    """Two cubes that share one edge (face False) or one face. The electrons they share are filled."""
    seen = {}
    step = np.array([U, 0]) if face else np.array([U, 0]) + (np.array([0, 0]) if face else -G * 0 + np.array([G[0], G[1]]))
    for n in range(2):
        p = np.array(at) + n * step
        for i, j, k in np.ndindex(2, 2, 2):
            for d in np.eye(3, dtype=int):
                e = np.array([i, j, k]) + d
                if e.max() < 2:
                    hidden = (i, j, k) == (0, 0, 1) or tuple(e) == (0, 0, 1)
                    c.segment(corner(p, i, j, k), corner(p, *e), width=0.8, dash="dotted" if hidden else "solid", color="muted" if hidden else "ink")
            key = tuple(np.round(corner(p, i, j, k), 3))
            seen[key] = seen.get(key, 0) + 1
    for p, n in seen.items():
        c.circle(np.array(p), 0.085, n=30, width=0.8, fill=MARK if n == 2 else "white", layer=3)
    return seen


@figure("p1-10-opening", size=(FULL, 2.55), kind="drawing",
        alt="Two rows, chlorine and oxygen, each drawn in three ways. As cubes with an electron at each corner: the two "
            "cubes of chlorine share an edge with two electrons, the two cubes of oxygen share a face with four. As "
            "letters with dots: two dots between Cl and Cl, four dots between O and O. As letters with lines: one line "
            "for chlorine, two for oxygen.")
def opening(c):
    c.fixed = 1.0
    for y, mol, face, name, shared in ((2.7, CL2, False, "chlorine", 2), (0, O2, True, "oxygen", 4)):
        c.text((-0.35, y + 0.55), name, pos="left", gap=0)
        seen = cubes(c, (0.2, y), face)
        assert sum(n == 2 for n in seen.values()) == shared and len(seen) == mol.electrons
        draw(c, mol, (5.7, y + 0.6), bond=0.75, shared="dots")
        draw(c, mol, (9.1, y + 0.6), bond=1.0)
    for x, w in ((1.7, "cubes"), (6.09, "dots"), (9.62, "lines")):
        c.text((x, 4.75), w, pos="center", color=MARK)
