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


# ------------------------------------------------------------------------------- things in space
class Stage:
    """A drawing in space without perspective. Each part has a depth, and `show` paints from back to front."""

    def __init__(self, c, turn=25, tilt=20, at=(0, 0), scale=1.0):
        c.fixed = 1.0
        self.c, self.parts = c, []
        self.how = {"turn": turn, "tilt": tilt, "at": at, "scale": scale, "flat": True}

    def at(self, p):
        """The point of the page."""
        return tuple(float(v) for v in models._place(np.asarray(p, float), **self.how)[0])

    def depth(self, p):
        return models._place(np.asarray(p, float), **self.how)[1]

    def line(self, p, q, n=8, lift=0.0, **kw):
        p, q = np.asarray(p, float), np.asarray(q, float)
        if kw.get("dash", "solid") != "solid":
            n = 1
        for k in range(n):
            u, v = p + (q - p) * k / n, p + (q - p) * min(k + 1.12, n) / n      # a small overlap closes the seams
            self.parts.append((self.depth((u + v) / 2) + lift, lambda u=u, v=v: self.c.segment(self.at(u), self.at(v), **kw)))

    def arrow(self, p, q, start=0.0, end=0.0, lift=0.0, **kw):
        """An arrow from p to q. start and end cut a length of the page off its two ends."""
        kw.setdefault("width", HEAVY)
        u, v = np.array(self.at(p)), np.array(self.at(q))
        way = (v - u) / np.linalg.norm(v - u)
        z = (self.depth(p) + self.depth(q)) / 2 + lift
        self.parts.append((z, lambda: self.c.arrow(tuple(u + start * way), tuple(v - end * way), **kw)))

    def face(self, points, fill, color="none", width=0, lift=0.0):
        z = sum(self.depth(p) for p in points) / len(points) + lift
        self.parts.append((z, lambda: self.c.polygon([self.at(p) for p in points], fill=fill, color=color, width=width)))

    def ball(self, p, symbol, r=0.27, letter=True, lift=0.0):
        self.parts.append((self.depth(p) + lift, lambda: elements.atom(self.c, self.at(p), symbol, r, "symbol" if letter else "none")))

    def ring(self, middle, u, v, r, a0=0.0, a1=360.0, n=60, lift=0.0, **kw):
        """An arc in the plane of the two directions u and v."""
        m, u, v = (np.asarray(w, float) for w in (middle, u, v))
        points = [m + r * (math.cos(t) * u + math.sin(t) * v) for t in np.radians(np.linspace(a0, a1, n + 1))]
        z = sum(self.depth(p) for p in points) / len(points) + lift
        self.parts.append((z, lambda: self.c.path([self.at(p) for p in points], **kw)))

    def show(self):
        for _, draw in sorted(self.parts, key=lambda t: t[0]):
            draw()


# ------------------------------------------------------------------------------- hydrogen peroxide (herberth2021)
_oa, _ob, _ha, _hb = (np.array(p) for p in models.mo.solid(molecules.structure("structures/hydrogen-peroxide.yaml"))[1])
CHAIN = [_ha, _oa, _ob, _hb]


def twist(p):
    """The dihedral angle of a chain of four places, in degrees, with its sign."""
    a, b, c = (np.asarray(p[k + 1], float) - np.asarray(p[k], float) for k in range(3))
    m, n = np.cross(a, b), np.cross(b, c)
    return math.copysign(between(m, n), float(a @ n))


assert round(twist(CHAIN), 1) == 113.7 and round(float(np.linalg.norm(_ha - _hb)), 2) == 2.39


def chain(angle):
    """Hydrogen peroxide with another twist, and the same lengths and bond angles."""
    r, x = math.hypot(CHAIN[0][1], CHAIN[0][2]), CHAIN[0][0]
    half = math.radians(angle / 2)
    return [np.array(p) for p in ((x, r * math.cos(half), r * math.sin(half)), (0.7259, 0, 0), (-0.7259, 0, 0),
                                  (-x, r * math.cos(half), -r * math.sin(half)))]


assert np.allclose(chain(113.697), CHAIN, atol=1e-3)
for _t in (60, 113.7, -113.7):
    assert abs(twist(chain(_t)) - _t) < 1e-6


# ------------------------------------------------------------------------------- the floor of the box of ice, from above
TURNED = np.array([-0.5, math.sqrt(3) / 2])             # the direction of the edge b


def floor(x, y, a=EDGE_A):
    """The place of two shares on the floor of the box of ice, in angstrom, with a to the right."""
    return np.array([a * x, 0.0]) + a * y * TURNED


assert abs(float(floor(1 / 3, 2 / 3)[0])) < 1e-9 and round(float(floor(1 / 3, 2 / 3)[1]), 2) == 2.60
