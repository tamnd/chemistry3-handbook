"""E1, Chapter 8, fig:lau-cage. The cage of zeolite A as corners and edges, with 12 sodium ions, and with 6 calcium ions."""

import itertools
import math

from _e1 import ion, page
from _e1_08 import STRUT

from chb.figlib import BACK, FILL, FULL, figure

NA, CA = "#B45309", "#86198F"
A, B = 1 + math.sqrt(2), 1 + 2 * math.sqrt(2)
CORNERS = sorted({tuple(s * v for s, v in zip(signs, order, strict=True)) for order in itertools.permutations((1, A, B)) for signs in itertools.product((1, -1), repeat=3)})
EDGES = [(p, q) for p, q in itertools.combinations(CORNERS, 2) if abs(math.dist(p, q) - 2) < 1e-6]
assert len(CORNERS) == 48 and len(EDGES) == 72             # 24 silicon and 24 aluminium atoms, each shared with cages beside it
SODIUM, CALCIUM = 12, 6
assert SODIUM * 1 == CALCIUM * 2 == 12


def flat(p, at, s, turn=24, tilt=17):
    """The projection of p, and its depth."""
    a, b = math.radians(turn), math.radians(tilt)
    x, y, z = p[0] * math.cos(a) + p[1] * math.sin(a), -p[0] * math.sin(a) + p[1] * math.cos(a), p[2]
    return (at[0] + s * x, at[1] + s * (z * math.cos(b) + y * math.sin(b))), y * math.cos(b) - z * math.sin(b)


def cage(c, at, s=0.5):
    for p, q in EDGES:
        (u, d), (v, e) = flat(p, at, s), flat(q, at, s)
        front = d + e < 0
        c.segment(u, v, color="ink" if front else "light", width=1.3 if front else 0.9, layer=FILL if front else BACK)


@figure("e1-08-cage-that-swaps", size=(FULL, 2.45), kind="crystal",
        alt="Two pictures of one cage of zeolite A, a hollow body of 48 corners. Left: 12 sodium ions in the cage. Right: 6 calcium ions in it. "
            "An arrow between them says: 6 calcium ions in, 12 sodium ions out.")
def swap(c):
    page(c, FULL, 2.45)
    for x in (2.75, 10.7):
        cage(c, (x, 3.35))
    ring = [(2.75 + 1.32 * math.cos(math.radians(40 * k + 10)), 3.35 + 1.28 * math.sin(math.radians(40 * k + 10))) for k in range(9)]
    core = [(2.75 + 0.42 * math.cos(math.radians(120 * k + 90)), 3.35 + 0.42 * math.sin(math.radians(120 * k + 90))) for k in range(3)]
    assert len(ring + core) == SODIUM
    for p in ring + core:
        ion(c, p, r"\mathrm{Na^{+}}", r=0.29, colour=NA)
    for k in range(CALCIUM):
        ion(c, (10.7 + 0.98 * math.cos(math.radians(60 * k + 30)), 3.35 + 0.98 * math.sin(math.radians(60 * k + 30))), r"\mathrm{Ca^{2+}}", r=0.31, colour=CA)
    c.arrow((5.45, 3.35), (8.0, 3.35), width=1.4)
    c.label((6.73, 3.85), r"6\,\mathrm{Ca^{2+}}\ \mathrm{in}", pos="center", color=CA)
    c.label((6.73, 2.85), r"12\,\mathrm{Na^{+}}\ \mathrm{out}", pos="center", color=NA)
    c.text((2.75, 0.3), STRUT + "before the wash: 12 plus charges")
    c.text((10.5, 0.3), STRUT + "after the wash: 12 plus charges")


