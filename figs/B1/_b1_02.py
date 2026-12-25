"""Shared by the figures of B1, Chapter 2: a graph in centimetres, molecules of water with real sizes, balls and sticks from a list of atoms,
line drawings, and the surface that water can reach.

    at = graph(c, 1.5, 1.0, 9.0, 5.0, (0, 14), (0, 1), range(0, 15, 2), (0, 0.5, 1), "pH", "share")
    c.path([at(x, y) for ...])
    h1, h2 = water(c, 3.0, 2.0, 9.0, turn=30)       # 9 cm for 1 nm; turn is the direction of the middle between the two H
"""

import math

import numpy as np
from _b1 import STRUT, tint
from chb.figlib import elements

BOND, ANGLE = 0.096, 104.5                      # nm and degrees: O-H in water
RADIUS = {"H": 0.120, "C": 0.170, "N": 0.155, "O": 0.152, "S": 0.180, "Ar": 0.188}       # nm, Bondi 1964
PROBE = 0.14                                    # nm: the ball of water that rolls over a surface
TEXT = {"H": ("H", "H", "H"), "C": ("C", "C", "C"), "N": ("N", "N", "N"), "O": ("O", "O", "O"),
        "CH3": ("C", "CH_3", "H_3C"), "CH2": ("C", "CH_2", "H_2C"), "OH": ("O", "OH", "HO"), "NH": ("N", "NH", "HN"),
        "NH+": ("N", "NH^+", "^+HN"), "NH2": ("N", "NH_2", "H_2N"), "O-": ("O", "O^-", "^-O"), "NH3+": ("N", "NH_3^+", "^+H_3N"),
        "COO-": ("C", "COO^-", "^-OOC"), "COOH": ("C", "COOH", "HOOC"), "CH2OH": ("C", "CH_2OH", "HOH_2C")}
WIDTH = {"H": 0.23, "C": 0.205, "N": 0.222, "O": 0.223}      # cm, at 9 points
CUT = 0.17                                      # how far a bond stays from the middle of a letter, in cm


def share(ph, pka):
    """The part of a group that has given its proton away."""
    return 1 / (1 + 10 ** (pka - ph))


def curve(f, a, b, n=160):
    """n points (x, f(x)) from a to b."""
    return [(x, f(x)) for x in np.linspace(a, b, n)]


def graph(c, x, y, w, h, xr, yr, xt, yt, xlabel, ylabel="", grid=True, fx=str, fy=str, zero=False):
    """Axes in centimetres with the corner at (x, y). Gives the map from numbers to the page. zero draws a dark line at y = 0."""
    def at(a, b):
        return x + w * (a - xr[0]) / (xr[1] - xr[0]), y + h * (b - yr[0]) / (yr[1] - yr[0])
    for t in xt:
        p = at(t, yr[0])
        if grid and t != xr[0]:
            c.segment(p, (p[0], y + h), color="light", width=0.6)
        c.text(p, fx(t), pos="below", gap=4)
    for t in yt:
        p = at(xr[0], t)
        if grid and t != yr[0]:
            c.segment(p, (x + w, p[1]), color="light", width=0.6)
        c.text(p, fy(t), pos="left", gap=4)
    c.path([(x, y + h), (x, y), (x + w, y)], color="ink", width=1.0)
    if zero:
        c.segment(at(xr[0], 0), at(xr[1], 0), color="ink", width=1.0)
    if xlabel:
        c.text((x + w / 2, y - 0.75), STRUT + xlabel, color="mutedtext")
    if ylabel:
        c.text((x, y + h + 0.3), STRUT + ylabel, pos="right", color="mutedtext", gap=0)
    return at


def bar(c, x, y, w, h, color="ink", fill=None, width=0.7):
    """A rectangle with its lower left corner at (x, y)."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=fill, color=color, width=width)


def write(c, p, word, left=False, color="ink"):
    """Letters with the first (or for left the last) heavy letter at p."""
    letter, right, other = TEXT[word]
    w = WIDTH[letter] / 2
    x = p[0] + w if left else p[0] - w
    # "HO" ends with the letter of the bond, "OH" begins with it
    c.label((x, p[1]), rf"\mathrm{{{other if left else right}}}", pos="left" if left else "right", color=color, gap=0)


def water(c, x, y, scale, turn=0.0, k=0.62, width=0.5, letters=False, fade=0.0):
    """One molecule of water with the O at (x, y). turn is the direction of the middle between the two hydrogens. k makes the balls smaller
    than the real ones. fade makes it pale. Gives the places of the two hydrogens."""
    out = []
    for a in (turn - ANGLE / 2, turn + ANGLE / 2):
        q = (x + BOND * scale * math.cos(math.radians(a)), y + BOND * scale * math.sin(math.radians(a)))
        out.append(q)
        disc(c, q, "H", k * 0.11 * scale, width, fade)
    disc(c, (x, y), "O", k * RADIUS["O"] * scale, width, fade)
    return out


def disc(c, p, letter, r, width=0.6, fade=0.0, show="none"):
    """An atom as a ball. With fade from 0 to 1 it goes over to white."""
    if fade:
        fill, edge = ("#D9534F", "#8E1B1B") if letter == "O" else ("#F4F4F5", "#6B7280")
        c.circle(p, r, n=36, fill=tint(fill, fade), color=tint(edge, fade), width=width)
    else:
        elements.atom(c, p, letter, r=r, show=show, width=width)


def dots(c, p, q, color="ink", width=1.4, cut=(0.0, 0.0)):
    """A pull: a row of dashes from p to q. cut takes a piece off at each end."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    c.segment(p + cut[0] * u, q - cut[1] * u, color=color, width=width, dash="dashed")


def sticks(c, atoms, bonds, x, y, scale, turn=0.0, tilt=0.0, k=0.42, width=1.4, letters=False):
    """Balls and sticks. atoms are (letter, (x, y, z)) in nm, bonds are pairs of numbers. The far atoms are drawn first. Gives the places."""
    a, b = math.radians(turn), math.radians(tilt)
    p = np.array([q for _, q in atoms], float)
    u, w = p[:, 0] * math.cos(a) + p[:, 2] * math.sin(a), p[:, 2] * math.cos(a) - p[:, 0] * math.sin(a)
    v, z = p[:, 1] * math.cos(b) - w * math.sin(b), p[:, 1] * math.sin(b) + w * math.cos(b)
    at = np.stack([x + scale * u, y + scale * v], axis=1)
    size = [k * scale * RADIUS[s] for s, _ in atoms]
    parts = [(z[i] + 1e-6, 1, i) for i in range(len(atoms))] + [((z[i] + z[j]) / 2, 0, (i, j)) for i, j in bonds]
    for _, kind, what in sorted(parts, key=lambda t: (t[0], t[1])):
        if kind:
            elements.atom(c, at[what], atoms[what][0], r=size[what], show="symbol" if letters and atoms[what][0] != "H" else "none", width=0.5)
        else:
            c.segment(at[what[0]], at[what[1]], color="ink", width=width)
    return at


def fine_sphere(n=4000):
    """n points spread evenly over a ball of radius 1."""
    i = np.arange(n) + 0.5
    ph, th = np.arccos(1 - 2 * i / n), math.pi * (1 + math.sqrt(5)) * i
    return np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], axis=1)


def reached(atoms, n=4000):
    """The surface in nm² that a ball of water can reach, by the way of Shrake and Rupley: atoms are (letter, (x, y, z)) in nm."""
    s, total = fine_sphere(n), 0.0
    p, r = np.array([q for _, q in atoms], float), np.array([RADIUS[a] + PROBE for a, _ in atoms])
    for i in range(len(p)):
        points, free = p[i] + r[i] * s, np.ones(n, bool)
        for j in range(len(p)):
            if j != i and np.linalg.norm(p[j] - p[i]) < r[i] + r[j]:
                free &= ((points - p[j]) ** 2).sum(axis=1) > r[j] ** 2
        total += free.mean() * 4 * math.pi * r[i] ** 2
    return total


def hydrogens(carbons, bonds, length=0.109):
    """A molecule of C and H: the carbons in nm, for each the numbers of its neighbours, and the hydrogens that are missing are added."""
    atoms, sticks_ = [("C", tuple(p)) for p in carbons], []
    p = [np.asarray(q, float) for q in carbons]
    for i, near in enumerate(bonds):
        sticks_ += [(i, j) for j in near if i < j]
        v = [(p[j] - p[i]) / np.linalg.norm(p[j] - p[i]) for j in near]
        new = []
        if len(v) == 0:
            new = [np.array(q) / math.sqrt(3) for q in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
        elif len(v) == 1:
            other = [m for m in bonds[near[0]] if m != i]
            ref = p[other[0]] - p[near[0]] if other else np.array([0.3, 0.8, 0.1])
            a = ref - ref @ v[0] * v[0]
            a /= np.linalg.norm(a)
            b, tip = np.cross(v[0], a), math.radians(111)
            for t in (180, 60, -60):
                t = math.radians(t)
                new.append(v[0] * math.cos(tip) + math.sin(tip) * (a * math.cos(t) + b * math.sin(t)))
        elif len(v) == 2:
            b, n = -(v[0] + v[1]), np.cross(v[0], v[1])
            b, n, h = b / np.linalg.norm(b), n / np.linalg.norm(n), math.radians(53.5)
            new = [b * math.cos(h) + s * n * math.sin(h) for s in (1, -1)]
        elif len(v) == 3:
            b = -sum(v)
            new = [b / np.linalg.norm(b)]
        for q in new:
            sticks_.append((i, len(atoms)))
            atoms.append(("H", tuple(p[i] + length * q)))
    return atoms, sticks_


def alkane(n):
    """A stretched chain of n carbon atoms with its hydrogens."""
    h = math.radians(56)
    carbons = [np.array([i * 0.153 * math.sin(h), (i % 2) * 0.153 * math.cos(h), 0.0]) for i in range(n)]
    return hydrogens(carbons, [[j for j in (i - 1, i + 1) if 0 <= j < n] for i in range(n)])


def phenyl(n):
    """Benzene with a stretched chain of n carbon atoms in a plane across the ring."""
    ring = [np.array([0, 0.139 * math.cos(math.radians(60 * k)), 0.139 * math.sin(math.radians(60 * k))]) for k in range(6)]
    atoms = [("C", tuple(q)) for q in ring] + [("H", tuple(q * 0.247 / 0.139)) for k, q in enumerate(ring) if k or not n]
    if n:
        chain, up, s = [ring[0], ring[0] + np.array([0, 0.151, 0])], None, 1
        for _ in range(n - 1):
            up = (chain[-2] - chain[-1]) / np.linalg.norm(chain[-2] - chain[-1])
            t = s * math.radians(112)
            turn = np.array([up[0] * math.cos(t) - up[1] * math.sin(t), up[0] * math.sin(t) + up[1] * math.cos(t), 0])
            chain.append(chain[-1] + 0.153 * turn)
            s = -s
        full, _ = hydrogens(chain, [[1]] + [[j for j in (i - 1, i + 1) if 0 <= j <= n] for i in range(1, n + 1)])
        atoms += [("C", tuple(q)) for q in chain[1:]] + [a for a in full if a[0] == "H"][3:]
    return atoms


def bond(c, p, q, order=1, cut=(0.0, 0.0), color="ink", width=1.0, middle=None):
    """A bond from p to q. cut takes a piece off at each end. A second line of a double bond lies on the side of `middle`, or both lines lie
    beside the axis."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]])
    a, b = p + cut[0] * u, q - cut[1] * u
    if order == 1:
        c.segment(a, b, color=color, width=width)
        return
    if middle is None:
        for s in (-0.045, 0.045):
            c.segment(a + s * n, b + s * n, color=color, width=width)
        return
    s = 0.09 * (1 if np.dot(np.asarray(middle) - p, n) > 0 else -1)
    c.segment(a, b, color=color, width=width)
    c.segment(a + s * n + (0.09 * u if not cut[0] else 0), b + s * n - (0.09 * u if not cut[1] else 0), color=color, width=width)


def rotated(atoms, angle):
    """The atoms after a turn in the plane of the page."""
    a, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    return [(e, (a * x - s * y, s * x + a * y, z)) for e, (x, y, z) in atoms]


def zigzag(x, y, n, b=0.42, up=True, slope=30):
    """n corners of a line drawing of a chain, from left to right."""
    s = 1 if up else -1
    dx, dy = b * math.cos(math.radians(slope)), b * math.sin(math.radians(slope))
    return [(x + i * dx, y + (i % 2) * s * dy) for i in range(n)]


def ring(x, y, n=6, b=0.42, turn=90):
    """The corners of a ring with n sides of length b and its middle at (x, y). The first corner lies in the direction of turn."""
    r = b / (2 * math.sin(math.pi / n))
    return [(x + r * math.cos(math.radians(turn + 360 * k / n)), y + r * math.sin(math.radians(turn + 360 * k / n))) for k in range(n)]


def double(c, p, q, side=1, color="ink", width=1.1, off=0.09, short=0.08):
    """The second line of a double bond, on the left of the way from p to q for side=1."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = side * off * np.array([-u[1], u[0]])
    c.segment(p + n + short * u, q + n - short * u, color=color, width=width)


def arrow(c, p, q, color="ink", width=1.4):
    c.arrow(p, q, color=color, width=width)


__all__ = ["ANGLE", "BOND", "CUT", "PROBE", "RADIUS", "STRUT", "alkane", "arrow", "bar", "bond", "curve", "disc", "dots", "double", "fine_sphere", "graph", "hydrogens", "phenyl", "reached", "ring", "rotated", "share", "sticks", "tint", "water", "write", "zigzag"]
