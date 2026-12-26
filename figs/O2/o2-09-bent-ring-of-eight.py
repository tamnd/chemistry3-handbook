"""O2, Chapter 9, fig:bnz-tub. The ring of eight as a tub with its p orbitals, and a flat ring of eight for comparison. The moving figure has the same name."""

import math

import numpy as np
from _o2_09 import MINUS, PLUS, RIGHT, WRONG, egg, page, seen, tub, words

from chb.figlib import FULL, figure, tint

H = 2.75
TURN, TILT, SCALE = 8, 20, 1.32
LONG, WIDE, AWAY = 0.36, 0.2, 0.52


def flat():
    """A regular ring of eight with sides of 1.40 angstroms, in one plane."""
    r = 1.40 / (2 * math.sin(math.pi / 8))
    return [(np.array([r * math.cos(math.radians(45 * k + 22.5)), 0.0, r * math.sin(math.radians(45 * k + 22.5))]), np.array([0.0, 1.0, 0.0])) for k in range(8)]


def ring(c, x, y, atoms, double=True):
    """The ring with one p orbital on each atom, from back to front."""
    mid = np.array([x, y])
    parts = []
    for k, (p, d) in enumerate(atoms):
        q = atoms[(k + 1) % 8][0]
        a, b = seen(p, TURN, TILT), seen(q, TURN, TILT)
        u = (b - a)[:2] / max(np.hypot(*(b - a)[:2]), 1e-9)
        v = np.array([-u[1], u[0]]) * 0.055
        for s in ((1, -1) if double and k % 2 == 0 else (0,)):
            parts.append(((a[2] + b[2]) / 2, "line", (mid + SCALE * (a[:2] + s * v), mid + SCALE * (b[:2] + s * v)), "ink"))
        for s, colour in ((1, PLUS), (-1, MINUS)):
            m = seen(p + s * AWAY * d, TURN, TILT)
            parts.append((m[2], "egg", mid + SCALE * egg(m, seen(d, TURN, TILT), LONG, WIDE), colour))
        parts.append((a[2] + 0.01, "ball", mid + SCALE * a[:2], "ink"))
    for _, kind, p, colour in sorted(parts, key=lambda t: t[0]):
        if kind == "line":
            c.path(list(p), color="ink", width=2.0, layer=1)
        elif kind == "egg":
            c.path(p, color=colour, width=0.8, closed=True, fill=tint(colour, 0.5), layer=1)
        else:
            c.circle(p, 0.11, n=30, fill="#43474D", color="ink", width=0.6, layer=1)


@figure("o2-09-bent-ring-of-eight", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Left, the ring of eight as a tub. Four double bonds lie at two heights, and the p orbitals of neighbouring double bonds point in different directions. Right, an imagined flat ring of "
            "eight with all p orbitals side by side and upright.")
def eight(c):
    page(c, FULL, H)
    ring(c, 3.4, 3.9, tub())
    ring(c, 10.05, 3.9, flat(), double=False)
    words(c, 3.4, 0.95, "the real ring, a tub", RIGHT)
    words(c, 3.4, 0.45, "neighbours turned by 58 degrees")
    words(c, 10.05, 0.95, "a flat ring, imagined", WRONG)
    words(c, 10.05, 0.45, "all side by side")
