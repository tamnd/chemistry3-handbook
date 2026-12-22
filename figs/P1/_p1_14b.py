"""The numbers of Section 14.5 and of the last pages of P1, Chapter 14, and what their figures share."""

import math

import numpy as np
from _p1_14 import DEBYE, UNIT, dipoles, pull

from chb.figlib import elements

NA = 6.02214076e23
GREY = "#C9CED4"                                       # the groups CH3 and CH2, as in the figure of ethanol and the ether

# Surface tension in mJ/m2 at 298.15 K, and what one molecule of water pays for its place at the surface (WebBook).
TENSION = {"hexane": 17.88, "methanol": 22.15, "water": 71.97}
_share = 18.069e-6 / NA                                # m3 for one molecule at 25 degrees Celsius
_face = _share ** (2 / 3)
assert (round(_share * 1e29, 2), round(_share ** (1 / 3) * 1e9, 3), round(_face * 1e20, 2)) == (3.0, 0.311, 9.66)
SURFACE = TENSION["water"] * 1e-3 * _face * NA / 1000  # kJ/mol
assert round(SURFACE, 1) == 4.2 and round(45.8760 - 1.88847, 1) == 44.0 and round(SURFACE / 43.99, 3) == 0.095

BALL = (36 * math.pi) ** (1 / 3)                       # the surface of a ball with the volume 1; a cube has 6
assert round(BALL, 2) == 4.84 and round(100 * (1 - BALL / 6)) == 19


def ion_dipole(mu, r):
    """The energy in kJ/mol of one whole charge and a dipole of mu debye that points at it, at r pm."""
    return -UNIT * (mu / DEBYE) / (r / 100) ** 2


ION = ion_dipole(1.85, 300)
assert round(ION) == -59 and round(ION / (-2 * dipoles(1.85, 300)), 1) == 3.9
_d = 20.0                                              # pm: the same with two real charges at the ends of the dipole
_q = 1.85 / DEBYE * 100 / _d
assert abs(UNIT * _q * 100 * (1 / (300 + _d / 2) - 1 / (300 - _d / 2)) / ION - 1) < 0.002
assert round(6.031 * 4.184, 1) == 25.2                 # solid carbon dioxide to gas (Circular 500, p. 585)


def fill(box, apart, seed, fixed=(), extra=1.0):
    """Places that fill a box as a liquid does, around fixed balls (x, y, r)."""
    rng, (x0, y0, x1, y1) = np.random.default_rng(seed), box
    area = (x1 - x0) * (y1 - y0) - sum(math.pi * r * r for _, _, r in fixed)
    n = round(extra * area / (0.866 * apart ** 2))
    p = rng.uniform((x0, y0), (x1, y1), (n, 2))
    for _ in range(900):
        d = p[:, None] - p[None]
        r = np.hypot(d[..., 0], d[..., 1]) + np.eye(n) * 9e9
        p += (d / r[..., None] * np.clip(apart - r, 0, None)[..., None]).sum(1) * 0.35
        for x, y, s in fixed:
            e = p - (x, y)
            t = np.hypot(*e.T) + 1e-9
            p += e / t[:, None] * np.clip(s - t, 0, None)[:, None]
        p = np.clip(p, (x0, y0), (x1, y1))
    return [tuple(q) for q in p]


def at(p, angle, r):
    a = math.radians(angle)
    return p[0] + r * math.cos(a), p[1] + r * math.sin(a)


def water(c, p, turn, r=0.36):
    """A molecule of water, flat on the paper. Its two hydrogens stand on both sides of the direction `turn`."""
    for s in (-52, 52):
        elements.atom(c, at(p, turn + s, 0.95 * r), "H", r=0.6 * r, show="none")
    elements.atom(c, p, "O", r=r, show="none")


def ethanol(c, p, turn, r=0.36):
    """A molecule of ethanol. Its hydrogen points in the direction `turn`, and the two grey groups away from it."""
    group = [at(p, turn + 125, 1.45 * r), at(at(p, turn + 125, 1.45 * r), turn + 180, 1.7 * r)]
    for q in reversed(group):
        c.circle(q, 1.15 * r, fill=GREY, width=0.8)
    elements.atom(c, at(p, turn, 0.95 * r), "H", r=0.6 * r, show="none")
    elements.atom(c, p, "O", r=r, show="none")
    return group


def bond(c, p, q, a, b):
    """The hydrogen bond on the line from p to q, from a behind p to b before q."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    pull(c, (p[0] + a * u[0], p[1] + a * u[1]), (q[0] - b * u[0], q[1] - b * u[1]), width=1.6)


# A flat cut through a net of sixes, as for ice and for quartz.
S = 6.6                                                  # each cut is a square with this edge
AWAY = {0: (90, 210, 330), 1: (270, 30, 150)}            # the directions of the three neighbours in a net of sixes


def sixes(a):
    """The places of a flat net of sixes with the distance a, each with its kind, 0 or 1."""
    w, h = a * 3 ** 0.5, 1.5 * a
    return [(x + (w / 2 if row % 2 else 0), y + dy, kind) for row in range(-1, 5) for x in [k * w + 0.68 for k in range(-1, 6)]
            for y in [row * h - 0.35] for kind, dy in ((0, 0.0), (1, a))]


def inside(p, m):
    return m <= p[0] <= S - m and m <= p[1] <= S - m


def step(p, angle, r):
    return p[0] + r * math.cos(math.radians(angle)), p[1] + r * math.sin(math.radians(angle))


def ice_cut(c, a=1.42):
    """Molecules of water in rings of six. The second hydrogen of every other molecule points out of the paper."""
    for x, y, kind in [q for q in sixes(a) if inside(q, 0.4)]:
        p = (x, y)
        ends = AWAY[kind]
        gives = (ends[0], ends[1]) if kind == 0 else (ends[2],)      # one hydrogen on each line; the rest points at you
        for e in gives:
            q = step(p, e, a)
            if inside(q, 0.4):
                bond(c, p, q, 0.72, 0.4)
        for e in gives:
            elements.atom(c, step(p, e, 0.42), "H", r=0.22, show="none")
        elements.atom(c, p, "O", r=0.34, show="none")
        if kind:
            elements.atom(c, step(p, 90, 0.22), "H", r=0.2, show="none")
    return len([q for q in sixes(a) if inside(q, 0.4)])

def quartz_cut(c, b=1.5):
    """Quartz: silicon atoms in a net of sixes, each joined to the next through an oxygen atom."""
    knots = [q for q in sixes(b) if inside(q, 0.3)]
    for x, y, kind in knots:
        for e in AWAY[kind]:
            c.segment((x, y), step((x, y), e, b / 2 if inside(step((x, y), e, b / 2), 0.1) else 0.55), color="muted", width=2.0)
    for x, y, kind in knots:
        for e in AWAY[kind]:
            q = step((x, y), e, b / 2)
            if inside(q, 0.1) and (kind == 0 or not inside(step((x, y), e, b), 0.3)):
                elements.atom(c, q, "O", r=0.25, show="none")
    for x, y, _ in knots:
        elements.atom(c, (x, y), "Si", r=0.34, show="none")
