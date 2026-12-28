"""Shared by the figures of I3, Chapter 4: two molecules from crystals, rings and chains in space with the atoms that hold, and flat skeletons.

    draw(c, (3, 3), held(5, 3), 20, 15, 0.6)               # a ring of five that holds with three atoms
    skeleton(c, corners(5, 2.0, 2.0, 0.7), True, hold=(0, 1, 4))

The places come from records of the Crystallography Open Database, in angstroms with the metal at zero. The other half of the chromium
complex is worked out with the mirror plane of the record. Run the file to check it.
"""

import math

from _i3 import CARBON, CHLORINE, DISC, EDGE, GIFT, HYDROGEN, OXYGEN
from _i3_complex import Mol

from chb.figlib import tint

# COD record 4065391: 0 Pt, 1 to 3 Cl, 4 5 the triple bond, 6 the group on 4, 7 the group on 5 with 8 to 10
_ALKYNE = (("Pt", 3.844, 3.171, 1.556), ("Cl", 1.584, 3.379, 1.100), ("Cl", 3.426, 3.603, 3.777), ("Cl", 4.292, 2.756, -0.677),
           ("C", 5.876, 3.636, 1.845), ("C", 5.771, 2.430, 2.093), ("C", 6.411, 5.001, 1.601), ("C", 6.107, 1.049, 2.481),
           ("C", 5.875, 0.841, 3.943), ("C", 5.336, 0.078, 1.606), ("C", 7.598, 0.903, 2.217))

# COD record 4103814: Cr, then the half of the ring, two carbonyls and three hydrogen atoms; the mirror plane is y = 2.735
_CHROMIUM = (1.988, 2.735, 0.136)
_HALF_RING = ((1.482, 3.437, -1.932), (2.620, 4.149, -1.472), (3.748, 3.446, -1.018))
_HALF_H = ((0.609, 3.979, -2.286), (2.619, 5.236, -1.469), (4.622, 3.989, -0.666))
_ON_PLANE = ((3.045, 2.735, 1.648), (3.740, 2.735, 2.572))
_BESIDE = ((0.904, 3.998, 0.929), (0.208, 4.768, 1.448))

TURNS = (140.4, 141.9, 140.5, 142.3, 140.5, 141.9)                      # pm, the bonds of the held ring, one after the other
FREE_BENZENE = 139.7                                                    # pm, the table of NIST
FREE_ETHENE, CYCLOPROPANE, ETHANE = 133.9, 150.1, 153.6                 # pm, the tables of the CCCBDB
ON_PLATINUM, ON_NICKEL = (139.3, 1.7), (141.4, 2.0)                     # pm, means of records 2216761 and 2217499 with their errors
ENDS = (225.7, 226.1, 227.4)                                            # pm, record 2216761, chlorine at the end
ACROSS_CHLORIDE, ACROSS_ETHENE = (232.4, 232.5, 232.8), (236.3, 236.6, 237.6)


def _from(o, p):
    return tuple(round(a - b, 3) for a, b in zip(p, o, strict=True))


def alkyne_platinum():
    o = _ALKYNE[0][1:]
    return ([(k, _from(o, p)) for k, *p in _ALKYNE], [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (4, 5), (4, 6), (5, 7), (7, 8), (7, 9), (7, 10)])


def chromium_benzene():
    """0 Cr, 1 to 6 the ring in turn, 7 to 12 its hydrogen atoms, then C and O three times."""
    other = lambda p: (p[0], 5.470 - p[1], p[2])
    ring = [*_HALF_RING, *(other(p) for p in reversed(_HALF_RING))]
    hyd = [*_HALF_H, *(other(p) for p in reversed(_HALF_H))]
    co = [*_ON_PLANE, *_BESIDE, *(other(p) for p in _BESIDE)]
    atoms = [("Cr", _CHROMIUM), *(("C", p) for p in ring), *(("H", p) for p in hyd), *(("CO"[k % 2], p) for k, p in enumerate(co))]
    bonds = [(k, k % 6 + 1) for k in range(1, 7)] + [(k, k + 6) for k in range(1, 7)] + [(0, k) for k in range(1, 7)]
    bonds += [(0, 13), (13, 14), (0, 15), (15, 16), (0, 17), (17, 18)]
    return [(k, _from(_CHROMIUM, p)) for k, p in atoms], bonds


# --- rings in space that hold with some of their atoms

RADIUS = 1.41 / (2 * math.sin(math.pi / 5))


def held(eta, metal="M", places=(), lean=None):
    """A ring of five above a metal at zero. It holds with five, three or one of its atoms; places are ways with carbon monoxide.
    The ring atoms are 1 to 5, and 1 looks to the reader."""
    m = Mol().atom(metal, (0, 0, 0))
    ring = [(RADIUS * math.cos(math.radians(72 * k)), RADIUS * math.sin(math.radians(72 * k))) for k in range(5)]
    if eta == 5:
        pts, hold = [(x, y, 1.75) for x, y in ring], range(5)
    elif eta == 3:                                                      # the two far atoms fold away from the metal
        edge, s = ring[1][0], math.radians(25)
        pts = [(x - 0.65, y, 1.78) if x > edge - 0.1 else (edge - 0.65 + (x - edge) * math.cos(s), y, 1.78 + (edge - x) * math.sin(s)) for x, y in ring]
        hold = (0, 1, 4)
    else:                                                               # the ring stands on one corner and leans back
        s = math.radians(52 if lean is None else lean)
        pts = [((x - RADIUS) * math.cos(s), y, 2.1 + (RADIUS - x) * math.sin(s)) for x, y in ring]
        hold = (0,)
    for p in pts:
        m.atom("C", p)
    m.bonds += [(1 + k, 1 + (k + 1) % 5) for k in range(5)] + [(0, 1 + k) for k in hold]
    for w in places:
        m.carbonyl(0, w, 1.8)
    return m


def legs(n=3, down=32, start=80):
    """Ways for n carbon monoxide below a ring, evenly spread."""
    a = math.radians(down)
    return [(math.cos(a) * math.cos(math.radians(start + 360 * k / n)), math.cos(a) * math.sin(math.radians(start + 360 * k / n)), -math.sin(a)) for k in range(n)]


def upright(flat=False, chlorides=3, hydrogen=True):
    """An idealised ion with platinum, three chlorides and ethene, with typical distances. The square lies in the plane z = 0, the ethene is on y."""
    m = Mol().atom("Pt", (0, 0, 0))
    for p in ((0, -2.3, 0), (2.3, 0, 0), (-2.3, 0, 0))[:chlorides]:
        m.atom("Cl", p, 0)
    turn = (lambda x, z: (z, x)) if flat else (lambda x, z: (x, z))
    for s in (1, -1):
        x, z = turn(0, 0.69 * s)
        m.atom("C", (x, 2.05, z), 0)
    m.bonds.append((chlorides + 1, chlorides + 2))
    if hydrogen:
        for k, s in enumerate((1, -1)):
            for t in (0.92, -0.92):
                x, z = turn(t, 1.24 * s)
                m.atom("H", (x, 2.2, z), chlorides + 1 + k)
    return m


# --- flat skeletons, seen from above

def corners(n, x, y, r, start=90.0):
    return [(x + r * math.cos(math.radians(start - 360 * k / n)), y + r * math.sin(math.radians(start - 360 * k / n))) for k in range(n)]


def chain(n, x, y, s):
    if n == 3:
        return [(x - 0.87 * s, y - 0.25 * s), (x, y + 0.25 * s), (x + 0.87 * s, y - 0.25 * s)]
    return [(x - s, y - 0.43 * s), (x - 0.5 * s, y + 0.43 * s), (x + 0.5 * s, y + 0.43 * s), (x + s, y - 0.43 * s)]


def skeleton(c, pts, closed, hold=(), dots=0.09, hue=GIFT, thin=1.5, thick=4.0, every=0.0, double=()):
    """The lines of a chain or ring. hold are the atoms with a dot, and the sides between them are thick. every draws small dots at all
    corners. double are sides with a second line, by the number of their first corner."""
    n = len(pts)
    mid = (sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n)
    for k in range(n if closed else n - 1):
        p, q = pts[k], pts[(k + 1) % n]
        if k in hold and (k + 1) % n in hold:
            c.segment(p, q, color=tint(hue, 0.45), width=thick)
        c.segment(p, q, color=CARBON, width=thin)
        if k in double:
            d = math.dist(p, q)
            u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
            w = (-u[1], u[0])
            if (mid[0] - p[0]) * w[0] + (mid[1] - p[1]) * w[1] < 0:
                w = (u[1], -u[0])
            c.segment(*((a[0] + 0.1 * w[0] + s * 0.14 * d * u[0], a[1] + 0.1 * w[1] + s * 0.14 * d * u[1]) for a, s in ((p, 1), (q, -1))),
                      color=CARBON, width=thin)
    for k, p in enumerate(pts):
        if k in hold:
            c.circle(p, dots, fill=hue, color=hue, width=0.8)
        elif every:
            c.circle(p, every, fill="white", color=CARBON, width=1.1)


# --- atoms on the page

FACE = {"C": (0.62, CARBON), "O": (0.62, OXYGEN), "H": (0.7, HYDROGEN), "Cl": (0.72, CHLORINE)}


def ball(c, x, y, word, r=0.3, own=None, size="footnotesize"):
    """An atom with its sign. own is another colour for it."""
    light, hue = FACE.get(word, (0, EDGE))
    c.circle((x, y), r, fill=tint(own, 0.55) if own else tint(hue, light) if light else DISC, color=own or hue, width=1.1)
    c.label((x, y), rf"\mathrm{{{word}}}", pos="center", gap=0, size=size)


def bond(c, p, q, n=1, colour=CARBON, width=1.7, dash="solid", gap=0.1):
    """n lines between two places. Draw the atoms afterwards."""
    d = math.dist(p, q)
    w = (-(q[1] - p[1]) / d, (q[0] - p[0]) / d)
    for k in range(n):
        s = gap * (k - (n - 1) / 2)
        c.segment((p[0] + s * w[0], p[1] + s * w[1]), (q[0] + s * w[0], q[1] + s * w[1]), color=colour, width=width, dash=dash)


def square(c, x, y, r=0.24, hue="#0E7490"):
    """An empty place."""
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill="white", color=hue, width=1.4, dash="dashed")


def check():
    pm = lambda mol, i, j: 100 * math.dist(mol[0][i][1], mol[0][j][1])

    def angle(mol, i, j, k):
        a, b, d = (mol[0][n][1] for n in (i, j, k))
        u, v = _from(b, a), _from(b, d)
        return math.degrees(math.acos(sum(s * t for s, t in zip(u, v, strict=True)) / math.hypot(*u) / math.hypot(*v)))
    m = alkyne_platinum()
    assert abs(pm(m, 4, 5) - 123.6) < 0.2, pm(m, 4, 5)
    assert sorted(round(a, 1) for a in (angle(m, 6, 4, 5), angle(m, 4, 5, 7))) in ([161.5, 163.7], [161.4, 163.7], [161.5, 163.8], [161.6, 163.7]), (
        angle(m, 6, 4, 5), angle(m, 4, 5, 7))
    m = chromium_benzene()
    ring = [pm(m, k, k % 6 + 1) for k in (6, 1, 2, 3, 4, 5)]
    assert all(abs(a - b) < 0.2 for a, b in zip(ring, TURNS, strict=True)), ring
    mid = [sum(m[0][k][1][i] for k in range(1, 7)) / 6 for i in range(3)]
    assert abs(100 * math.hypot(*mid) - 173) < 1 and all(221.5 < pm(m, 0, k) < 224.5 for k in range(1, 7))
    assert abs(sum(TURNS) / 6 - FREE_BENZENE - 1.5) < 0.06
    for eta in (1, 3, 5):
        far = [100 * math.dist(p, (0, 0, 0)) for _, p in held(eta).atoms[1:6]]
        assert sum(d < 225 for d in far) == eta, (eta, far)
    print("the held molecules of I3: checked", angle(alkyne_platinum(), 6, 4, 5))


if __name__ == "__main__":
    check()
