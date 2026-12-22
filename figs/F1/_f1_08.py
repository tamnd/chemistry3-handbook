"""Shared by the figures of F1, Chapter 8: the colours, the list of water, and the crystal of ice.

The list of water is structures/water.yaml, and the ice is data/F1/cod-1538173-ice. Each number that the text gives from
them is checked here with an `assert`.
"""

import csv
import itertools
import math
import os

import numpy as np

from chb.figlib import elements, models, molecules

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")

# The colours of the chapter. All have 4:1 or more on white.
FIRST = "#2F6690"        # the first arrow, a; blue
SECOND = "#B3471B"       # the second arrow, b; red-brown
SUM = "#0F6868"          # a sum, or the way that counts; green
HEAVY = 1.7              # the width of an arrow of the text

# ------------------------------------------------------------------------------- water
WATER = molecules.structure("structures/water.yaml")
O, H1, H2 = (np.array(p) for p in models.mo.solid(WATER)[1])
OH1, OH2 = H1 - O, H2 - O
assert [round(float(v), 4) for v in (*OH1, *OH2)] == [-0.7572, -0.5865, 0, 0.7572, -0.5865, 0]
assert round(float(np.linalg.norm(OH1)), 4) == 0.9578 and round(float(np.linalg.norm(H2 - H1)), 4) == 1.5144
assert round(float(OH1 @ OH2), 4) == -0.2294 and round(float(OH1 @ OH1), 4) == 0.9173


def between(a, b):
    """The angle between two arrows in degrees."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    return math.degrees(math.acos(float(a @ b) / float(np.linalg.norm(a) * np.linalg.norm(b))))


assert round(between(OH1, OH2), 2) == 104.48 and round(between(-OH1, OH2), 2) == 75.52
assert round(1.85 / float(abs((OH1 + OH2)[1])), 3) == 1.577 and round(1.577 * 0.9578, 2) == 1.51
CORNERS = [np.array(p, float) for p in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
assert all(p @ q == -1 for p, q in itertools.combinations(CORNERS, 2)) and round(between(*CORNERS[:2]), 2) == 109.47
assert not sum(CORNERS).any()

# ------------------------------------------------------------------------------- ice (goto1990)
with open(os.path.join(ROOT, "data", "F1", "cod-1538173-ice", "extract", "cell.csv")) as _f:
    _cell = {r["name"]: float(r["value"]) for r in csv.DictReader(_f)}
EDGE_A, EDGE_C = _cell["_cell_length_a"], _cell["_cell_length_c"]
assert (EDGE_A, EDGE_C, _cell["_cell_angle_gamma"]) == (4.506, 7.346, 120)
OXYGEN = (1 / 3, 2 / 3, 0.0618)
NEAR = [(2 / 3, 1 / 3, -0.0618), (-1 / 3, 1 / 3, -0.0618), (2 / 3, 4 / 3, -0.0618), (1 / 3, 2 / 3, 0.4382)]


def place(p):
    """The place of three shares of the edges of ice, in angstrom, with x to the right, y up (the edge c) and z to the eye."""
    x, y, z = p
    return np.array([EDGE_A * (x - y / 2), EDGE_C * z, -EDGE_A * y * math.sqrt(3) / 2])


assert [round(float(np.linalg.norm(place(p) - place(OXYGEN))), 3) for p in NEAR] == [2.755, 2.755, 2.755, 2.765]
WRONG = [math.dist([EDGE_A * p[0], EDGE_A * p[1], EDGE_C * p[2]], [EDGE_A * OXYGEN[0], EDGE_A * OXYGEN[1], EDGE_C * OXYGEN[2]]) for p in NEAR]
assert [round(d, 2) for d in WRONG[:2]] == [2.31, 3.48]


def atom(c, p, symbol, r=0.3):
    """A ball with the letter of its element."""
    elements.atom(c, tuple(p), symbol, r, "symbol")


def nucleus(c, p, symbol, scale=1.0):
    """A pale ball with a point at its centre, so that an arrow can start and end at the nucleus."""
    c.circle(tuple(p), scale * (0.34 if symbol == "O" else 0.26), fill="#F3C9C9" if symbol == "O" else "#EEF0F2", color="muted", width=0.7)
    c.point(tuple(p), r=1.5)


def drop(c, at, r):
    """A hanging drop of water, seen from the side."""
    pts = []
    for k in range(121):
        t = 2 * math.pi * k / 120
        pts.append((at[0] + r * math.sin(t) * math.sin(t / 2) ** 1.6, at[1] + 1.35 * r * math.cos(t)))
    c.polygon(pts, fill="#D6E6F2", color="ink", width=0.9)
