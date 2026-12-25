"""Shared by the figures of F7, Chapter 11: six ligands on the axes, the five d clouds between them, and the strengths. The dark blue shade is plus
and the light grey one is minus. A ligand without a sign is a ball of a warm colour. The shapes are sketches and not computed, the numbers are computed.

    paint([*sticks(c, v), *balls(c, v), *d_cloud(c, v, "xy", 0.7)])
    strength("z2", SIX)                                    # 3.0, in the unit e_sigma
    side("xy", SIX)                                        # 4.0, in the unit e_pi

A view is v = (turn, tilt, scale, at), with x to the reader, y to the right and z up. The order of the six places is z, -z, x, -x, y, -y, as in the
text of the chapter. Nobody types a strength or a pattern: each one comes from value() and from _f7_groups.py.
"""

import math

import numpy as np
from _f7 import colour
from _f7_10 import DARK, EDGE, FILL, INK, MIRROR, PAPER, RIGHT, TURN, WRONG, M, act, atom, bond, boxes, clover, cross, d_zz, fall, hook, hull, lobe, mark, p_cloud, page, paint, polar
from _f7_10 import row, s_cloud, shelf, small, small_row, spot3, square, tie, tint

SIX = ((0, 0, 1), (0, 0, -1), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0))
SIX_NAMES = ("z", "-z", "x", "-x", "y", "-y")
FOUR = tuple(tuple(q / math.sqrt(3) for q in p) for p in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)))
EIGHT = tuple(tuple(q / math.sqrt(3) for q in (a, b, d)) for a in (1, -1) for b in (1, -1) for d in (1, -1))
FLAT4 = SIX[2:]
FIVE = ("xy", "xz", "yz", "x2", "z2")
NAME = {"xy": "xy", "xz": "xz", "yz": "yz", "x2": "x^2-y^2", "z2": "z^2"}
LEAF = {"xy": ((1, 1, 0), (1, -1, 0)), "xz": ((1, 0, 1), (1, 0, -1)), "yz": ((0, 1, 1), (0, 1, -1)), "x2": ((1, 0, 0), (0, 1, 0)),
        "y2-z2": ((0, 1, 0), (0, 0, 1)), "z2-x2": ((0, 0, 1), (1, 0, 0)), "z2-y2": ((0, 0, 1), (0, 1, 0))}
GREEN = "#15803D"
VIOLET = "#7C3AED"
WARM, WARM_EDGE = "#F3C97A", "#A16207"
AXIS = {"x": MIRROR, "y": GREEN, "z": TURN}
VIEW = (24, 20)


def value(name, n):
    """The d orbital in the direction n, with 1 at the end of a long lobe of z^2."""
    x, y, z = np.asarray(n, float) / np.linalg.norm(n)
    w = math.sqrt(3)
    return {"xy": w * x * y, "xz": w * x * z, "yz": w * y * z, "x2": w / 2 * (x * x - y * y), "z2": (2 * z * z - x * x - y * y) / 2}[name]


def strength(name, places):
    return sum(value(name, n) ** 2 for n in places)


def side(name, places):
    """The strength for clouds from the side: the slope across the bond, in two directions, with 1 for xz and a ligand on z."""
    out, d = 0.0, 1e-5
    for n in places:
        n = np.asarray(n, float) / np.linalg.norm(n)
        a = np.cross(n, (0.31, 0.52, 0.79))
        a = a / np.linalg.norm(a)
        for t in (a, np.cross(n, a)):
            out += ((value(name, n + d * t) - value(name, n - d * t)) / (2 * d)) ** 2 / 3
    return out


def pattern(name):
    """The values of an orbital of the metal at the six places, as small whole numbers."""
    f = {"s": lambda n: 1, "px": lambda n: n[0], "py": lambda n: n[1], "pz": lambda n: n[2]}.get(name, lambda n: value(name, n))
    x = [f(n) for n in SIX]
    return small([round(q, 9) for q in x])


def ball(c, v, place, r=0.17, fill=WARM, edge=WARM_EDGE, word="", size="small", ring=None, opacity=1.0, lift=0.0, color="ink"):
    p, z = spot3(place, v)

    def draw():
        if ring:
            c.circle(p, r * v[2] + 0.1, fill=None, color=ring, width=1.6)
        c.circle(p, r * v[2], fill=fill, color=edge, width=0.9, opacity=opacity)
        if word:
            c.label(p, word, pos="center", size=size, color=color)
    return [(z + lift, draw)]


def balls(c, v, places=SIX, r=0.17, far=1.0, **more):
    return [q for p in places for q in ball(c, v, tuple(far * x for x in p), r, **more)]


def sticks(c, v, places=SIX, far=1.0, color="#94A3B8", width=1.6, metal=True):
    out = [q for p in places for q in bond(c, v, (0, 0, 0), tuple(far * x for x in p), color=color, width=width, lift=-0.35)]
    return out + (atom(c, v, (0, 0, 0), r=0.06, lift=6) if metal else [])


def signs(c, v, values, r=0.3, far=1.0, top=2, places=SIX, size="", empty=True, opacity=0.95):
    """A pattern on the ligands: the area follows the number and the shade follows the sign."""
    out = []
    for p, x in zip(places, values, strict=True):
        q = tuple(far * a for a in p)
        if abs(x) > 1e-9:
            out += s_cloud(c, v, q, r * math.sqrt(abs(x) / top), 1 if x > 0 else -1, size, opacity, up=0)
        elif empty:
            out += ball(c, v, q, 0.07, fill="white", edge="#94A3B8")
    return out


def d_cloud(c, v, name, length, sign=1, size="small", opacity=0.88, base=(0, 0, 0)):
    if name == "z2":
        return d_zz(c, v, base, length, sign, size=size, opacity=opacity)
    a, b = LEAF[name]
    return clover(c, v, base, a, b, length, sign, size, opacity)


def axes(c, v, far=1.0, words=True, size="small", off=0.2, color="muted", names="xyz"):
    """The three axes as thin lines, with their letters at the positive ends. Lies behind everything."""
    out = []
    for k, n in enumerate("xyz"):
        e = tuple(far * float(j == k) for j in range(3))
        a, b = spot3(tuple(-q for q in e), v)[0], spot3(e, v)[0]
        out.append((-90, lambda a=a, b=b: c.segment(a, b, color=color, width=0.8)))
        if words and n in names:
            d = math.dist(a, b) or 1
            more = off * (1.7 if n == "x" else 1.0)
            q = (b[0] + more * (b[0] - a[0]) / d, b[1] + more * (b[1] - a[1]) / d)
            out.append((90, lambda q=q, n=n: c.label(q, n, pos="center", size=size, color="mutedtext")))
    return out


def edges(c, v, far=1.0, color="#CBD5E1", width=0.9):
    """The twelve edges of the octahedron, behind the clouds."""
    out = []
    for i, p in enumerate(SIX):
        for q in SIX[i + 1:]:
            if sum(a * b for a, b in zip(p, q, strict=True)) == 0:
                a, b = (spot3(tuple(far * x for x in e), v)[0] for e in (p, q))
                out.append((-95, lambda a=a, b=b: c.segment(a, b, color=color, width=width)))
    return out


def cube(c, v, half=1.0, color="#94A3B8", width=1.0):
    """The twelve edges of a cube; the three that lie behind are dashed."""
    out = []
    corners = [(a, b, d) for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)]
    back = min(corners, key=lambda p: spot3(p, v)[1])
    for i, p in enumerate(corners):
        for q in corners[i + 1:]:
            if sum(a != b for a, b in zip(p, q, strict=True)) == 1:
                (a, y), (b, z) = (spot3(tuple(half * x for x in e), v) for e in (p, q))
                hidden = back in (p, q)
                out.append((-80 if hidden else (y + z) / 2, lambda a=a, b=b, hidden=hidden: c.segment(a, b, color=color, width=width, dash="dashed" if hidden else "solid")))
    return out


def arrow3(c, v, base, way, color, width=1.6, lift=0.0):
    a, y = spot3(base, v)
    b, z = spot3(tuple(p + q for p, q in zip(base, way, strict=True)), v)
    return [((y + z) / 2 + lift, lambda: c.arrow(a, b, color=color, width=width))]


def arc3(c, v, axis, start, by, r, lift=0.0, color=TURN, width=1.6, high=0.0):
    """An arrow that goes round an axis against the clock, from the direction start by so many degrees, high along the axis."""
    n, u = (np.asarray(q, float) / np.linalg.norm(q) for q in (axis, start))
    w = np.cross(n, u)
    pts = [spot3(high * n + r * (math.cos(t) * u + math.sin(t) * w), v)[0] for t in np.radians(np.linspace(0, by, 32))]
    return [(80 + lift, lambda: (c.path(pts[:-1], color=color, width=width), c.arrow(pts[-3], pts[-1], color=color, width=width)))]


def fraction(x):
    """A strength for a label: 4/3 stays a fraction and 3.0 becomes 3."""
    for b in (1, 2, 3, 4, 8, 9):
        if abs(x * b - round(x * b)) < 1e-6:
            a = round(x * b)
            return str(a) if b == 1 else rf"\tfrac{{{a}}}{{{b}}}"
    return f"{x:.2f}"


def check():
    def near(a, b):
        assert all(abs(p - q) < 1e-6 for p, q in zip(a, b, strict=True)), (a, b)
    near([strength(n, SIX) for n in FIVE], (0, 0, 0, 3, 3))
    near([side(n, SIX) for n in FIVE], (4, 4, 4, 0, 0))
    near([strength(n, FOUR) for n in FIVE], (4 / 3, 4 / 3, 4 / 3, 0, 0))
    near([side(n, FOUR) for n in FIVE], (8 / 9, 8 / 9, 8 / 9, 8 / 3, 8 / 3))
    near([strength(n, FLAT4) for n in FIVE], (0, 0, 0, 3, 1))
    near([side(n, FLAT4) for n in FIVE], (4, 2, 2, 0, 0))
    near([strength(n, EIGHT) for n in FIVE], (8 / 3, 8 / 3, 8 / 3, 0, 0))
    for n in (*SIX, *FOUR, (0.2, -0.7, 0.4)):
        near([sum(value(k, n) ** 2 for k in FIVE)], [1])
    assert pattern("z2") == (2, 2, -1, -1, -1, -1) and pattern("x2") == (0, 0, 1, 1, -1, -1) and pattern("pz") == (1, -1, 0, 0, 0, 0)

    def stay(places):
        return lambda m: sum(math.dist(act(m, p), p) < 0.01 for p in places)
    assert fall("Oh", stay(SIX)) == {"A1g": 1, "Eg": 1, "T1u": 1}
    assert fall("Oh", stay(EIGHT)) == {"A1g": 1, "T2g": 1, "A2u": 1, "T1u": 1}
    assert fall("Td", stay(FOUR)) == {"A1": 1, "T2": 1}
    print("the strengths and patterns of Chapter 11: checked")


__all__ = [
    "AXIS", "DARK", "EDGE", "EIGHT", "FILL", "FIVE", "FLAT4", "FOUR", "GREEN", "INK", "LEAF", "MIRROR", "NAME", "PAPER", "RIGHT", "SIX", "SIX_NAMES", "TURN", "VIEW", "VIOLET", "WARM",
    "WARM_EDGE", "WRONG", "M", "arc3", "arrow3", "atom", "axes", "ball", "balls", "bond", "boxes", "colour", "cross", "cube", "d_cloud", "edges", "fraction", "hook", "hull", "lobe", "mark", "p_cloud",
    "page", "paint", "pattern", "polar", "row", "s_cloud", "shelf", "side", "signs", "small_row", "spot3", "square", "sticks", "strength", "tie", "tint", "value"]

if __name__ == "__main__":
    check()
