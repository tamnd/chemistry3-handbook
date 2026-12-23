"""Shared by the figures of I1, Chapter 9: the numbers of the data set group-15, cages in space, and flat formulas.

Every heat comes from data/I1/group-15. `say` (from _i1_08) stops the drawing when a printed number is not the computed one.
"""

import math

import numpy as np
from _i1_08 import (
    DOWN,
    MARK,
    STICK,
    UP,
    WRONG,
    _load,
    box,
    ce,
    cross,
    near,
    page,
    rect,
    say,
    seen,
    step,
)
from _i1_08 import HEAT as FOURTEEN
from chb.figlib import elements as el
from chb.figlib import tint

DATA = _load("group-15")
HEAT, NUMBER, ROCK = DATA.heats(), DATA.numbers(), DATA.rock()
N, P, O, H = (el.colour(s) for s in "NPOH")
PINK, WATER, PAPER = "#C2410C", "#D8ECF7", "#FBF7EC"
FINE = "footnotesize"

__all__ = ["DATA", "DOWN", "FINE", "FOURTEEN", "HEAT", "MARK", "NUMBER", "PAPER", "PINK", "ROCK", "STICK", "UP", "WATER", "WRONG",
           "H", "N", "O", "P", "ball_cage", "bar", "box", "cage", "ce", "cross", "dots", "flat", "leaf", "model", "near", "page",
           "pair", "panel", "phosphate", "rect", "say", "sheet", "side_by_side", "step", "tint"]

FOUR = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]                # the corners of a tetrahedron in a cube


def cage(kind="P4"):
    """The atoms [(place in pm, symbol)] and the sticks of P4, P4O6 or P4O10, from the lengths of the bonds."""
    s = {"P4": 219.9, "P4O6": 295.0, "P4O10": 279.0}[kind] / (2 * math.sqrt(2))
    atoms = [(np.array(v, float) * s, "P") for v in FOUR]
    if kind == "P4":
        return atoms, near([p for p, _ in atoms], 221)
    arm = {"P4O6": 164.0, "P4O10": 160.4}[kind]
    t = s + math.sqrt(arm ** 2 - 2 * s ** 2)                             # over the middle of each edge
    for axis in range(3):
        for sign in (1, -1):
            v = np.zeros(3)
            v[axis] = sign * t
            atoms.append((v, "O"))
    if kind == "P4O10":
        atoms += [(np.array(v, float) * (s + 143.0 / math.sqrt(3)), "O") for v in FOUR]
    bonds = [(i, j) for i, j in near([p for p, _ in atoms], 170) if atoms[i][1] != atoms[j][1]]
    assert len(bonds) == {"P4O6": 12, "P4O10": 16}[kind]
    return atoms, bonds


def model(c, at, k, atoms, bonds=(), turn=24, tilt=17, stick=1.8, show="none", colours=None):
    """As the model of Chapter 8, but each stick ends at the skin of its balls, so that no stick is drawn over a ball that it
    only touches."""
    at = np.array(at, float)
    q = [k * seen(p, turn, tilt) for p, _, _ in atoms]
    parts = [(v[2], 1, i, None) for i, v in enumerate(q)]
    for i, j in bonds:
        u = (q[j] - q[i]) / np.linalg.norm(q[j] - q[i])
        a, b = q[i] + 0.96 * atoms[i][2] * u, q[j] - 0.96 * atoms[j][2] * u
        parts.append(((a[2] + b[2]) / 2, 0, (i, j), (a, b)))
    for _, what, d, ends in sorted(parts, key=lambda t: t[:2]):
        if what == 0:
            c.segment(at + ends[0][:2], at + ends[1][:2], color=STICK, width=stick)
        else:
            _, s, r = atoms[d]
            if colours and d in colours or show == "none":
                c.circle(at + q[d][:2], r, fill=(colours or {}).get(d, el.colour(s)), color="ink", width=0.5)
            else:
                el.atom(c, at + q[d][:2], s, r=r, show=show, size="scriptsize")
    return [v / k for v in q]


def ball_cage(c, at, k, kind="P4", rp=0.3, ro=0.2, turn=24, tilt=17, stick=2.0, show="none", ghost=0.0):
    atoms, bonds = cage(kind)
    balls = [(p, s, rp if s == "P" else ro) for p, s in atoms]
    colours = {i: tint(el.colour(s), ghost) for i, (_, s) in enumerate(atoms)} if ghost else None
    return model(c, at, k, balls, bonds, turn=turn, tilt=tilt, stick=stick, show=show, colours=colours)


def pair(c, at, symbol, r=0.3, d=0.75, turn=0.0, bonds=3, gap=0.09, show="none"):
    """A molecule of two equal atoms with one, two or three sticks."""
    a = math.radians(turn)
    u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    at = np.array(at, float)
    for i in range(bonds):
        w = (i - (bonds - 1) / 2) * gap
        c.segment(at - d / 2 * u + w * v, at + d / 2 * u + w * v, color=STICK, width=1.4)
    for q in (-1, 1):
        el.atom(c, at + q * d / 2 * u, symbol, r=r, show=show)


def bar(c, x0, y0, x1, y1, fill, color="ink", width=0.6):
    rect(c, min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1), fill=fill, color=color, width=width)


def panel(c, x0, y0, x1, y1, fill=PAPER):
    box(c, x0, y0, x1, y1, fill=fill)


def dots(c, at, angle, n=2, far=0.3, gap=0.075, r=0.045, color="ink"):
    """A lone pair (n = 2) or an odd electron (n = 1) beside an atom, `angle` in degrees from its middle."""
    a = math.radians(angle)
    m = np.array(at, float) + far * np.array([math.cos(a), math.sin(a)])
    w = np.array([-math.sin(a), math.cos(a)])
    for q in ((-1, 1) if n == 2 else (0,)):
        c.circle(m + q * gap * w, r, fill=color, color=None)


def flat(c, atoms, bonds, lone=(), size="", back=0.22, colours=None):
    """A formula in the plane. atoms: {name: (x, y, TeX)}, bonds: [(name, name, order)], lone: [(name, angle, dots)]."""
    for a, b, order in bonds:
        p, q = np.array(atoms[a][:2], float), np.array(atoms[b][:2], float)
        u = (q - p) / np.linalg.norm(q - p)
        w = np.array([-u[1], u[0]])
        for i in range(order):
            d = (i - (order - 1) / 2) * 0.11
            c.segment(p + back * u + d * w, q - back * u + d * w, width=1.1)
    for name, (x, y, words) in atoms.items():
        c.label((x, y), words, pos="center", gap=0, size=size, color=(colours or {}).get(name, "ink"))
    for name, angle, n in lone:
        dots(c, atoms[name][:2], angle, n)


def phosphate(c, at, s=0.8, up=1, r=0.24, terminal=True):
    """One unit as a triangle with a P in its middle, as the triangles of the silicates. up = 1 or -1."""
    h = s * math.sqrt(3) / 2
    x, y = at
    pts = [(x - s / 2, y - up * h / 3), (x + s / 2, y - up * h / 3), (x, y + up * 2 * h / 3)]
    c.polygon(pts, fill=tint(P, 0.55), width=0.8)
    return pts


def leaf(c, x, y, h, color="#4D7C0F", n=3):
    """A small plant that stands at (x, y)."""
    c.path([(x, y), (x + 0.03 * h, y + 0.5 * h), (x, y + h)], color=color, width=1.6, smooth=True)
    for i in range(n):
        yy = y + h * (0.35 + 0.6 * i / max(n, 1))
        for q in (-1, 1):
            c.path([(x, yy), (x + q * 0.18 * h, yy + 0.16 * h), (x + q * 0.38 * h, yy + 0.12 * h), (x + q * 0.2 * h, yy + 0.02 * h)],
                   closed=True, fill=tint(color, 0.35), color=color, width=0.6, smooth=True)


def side_by_side(n1, z1, n2, z2, pm):
    """The overlap of two Slater clouds that stand side by side, with the quantum numbers n, the exponents z, a distance in pm."""
    r = pm / 52.917721
    x, w = np.polynomial.legendre.leggauss(80)
    t, wt = np.polynomial.laguerre.laggauss(50)
    a = (z1 + z2) * r / 2
    m, v = np.meshgrid(1 + t / a, x, indexing="ij")
    weight = np.outer(wt * np.exp(t) / a, w)
    ra, rb = r / 2 * (m + v), r / 2 * (m - v)
    ca, cb = (1 + m * v) / (m + v), (1 - m * v) / (m - v)
    norm = (2 * z1) ** (n1 + 0.5) / math.sqrt(math.factorial(2 * n1)) * (2 * z2) ** (n2 + 0.5) / math.sqrt(math.factorial(2 * n2))
    f = norm * ra ** (n1 - 1) * rb ** (n2 - 1) * np.exp(-z1 * ra - z2 * rb)
    across = 0.75 * np.sqrt(np.clip(1 - ca ** 2, 0, None)) * np.sqrt(np.clip(1 - cb ** 2, 0, None))
    return float((f * across * (r / 2) ** 3 * (m ** 2 - v ** 2) * weight).sum())


def sheet(n, m, a=331.4, b=437.6, d=106.0):
    """A piece of one sheet of black phosphorus: n by m cells with four atoms, from its cell of 331 by 438 pm. The places
    are proved by what they give, three neighbours near 223 pm."""
    v = 0.0805
    out = []
    for i in range(n):
        for j in range(m):
            for x, z, y in ((0, v, d), (0.5, 0.5 - v, d), (0.5, 0.5 + v, -d), (0, 1 - v, -d)):
                out.append(np.array([(i + x) * a, y, (j + z) * b]))
    pairs = near(out, 235)
    count = [sum(k in p for p in pairs) for k in range(len(out))]
    assert max(count) == 3 and all(215 < np.linalg.norm(out[i] - out[j]) < 232 for i, j in pairs)
    return out, pairs
