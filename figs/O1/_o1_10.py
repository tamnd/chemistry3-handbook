"""Shared by the figures of O1, Chapter 10 "Alkenes": molecules from their records, the cloud of a double bond, and the numbers.

    m = step("propene-and-hydrogen-bromide")      # a mechanism of mechanisms/
    d = skel(c, "propene", 1.0, 2.0)              # a skeletal formula with its left side at x and its middle at y
    xyz = flat(mol("propene"), 2, 3)              # the double bond along x, the sheet level, the cloud above and below

The heat of hydrogenation is computed here from the two heats of formation, and each figure takes it from here.
"""

import math

import numpy as np

from _o1 import CENTRE, IN, OUT, POOR, RICH, RIGHT, STRUT, WRONG, bent, cross, hook, page, put, state, tint
from _o1_04 import bubble, middle, ring, step, table, under, way, words
from _o1_ideas import GREY, box, link

from chb import molecule as mo
from chb.figlib import models, molecules

LOW, HIGH = "#1D4ED8", "#B45309"              # the lower and the higher of two ways, as in Chapter 7
ORANGE = "#F59E0B"                            # bromine in water

# gas: (heat of formation, heat of the alkane, alkyl groups on the double bond); the NIST WebBook, read in data/O1/heats-o1
ALKENES = {"ethene": (52.4, -84.0, 0), "propene": (20.4, -104.7, 1), "but-1-ene": (-0.6, -125.6, 1), "(Z)-but-2-ene": (-7.7, -125.6, 2),
           "(E)-but-2-ene": (-10.8, -125.6, 2), "2-methylpropene": (-17.9, -134.2, 2), "3-methylbut-1-ene": (-25.5, -153.7, 1),
           "2-methylbut-1-ene": (-35.1, -153.7, 2), "2-methylbut-2-ene": (-41.5, -153.7, 3), "2,3-dimethylbut-2-ene": (-70.3, -177.8, 4)}
HEAT = {k: round(b - a, 1) for k, (a, b, _) in ALKENES.items()}
assert [HEAT[k] for k in list(ALKENES)[:6]] == [-136.4, -125.1, -125.0, -117.9, -114.8, -116.3]


def mol(name):
    return molecules.structure(f"structures/{name}.yaml")


def skel(c, name, x, y, bond=0.72, **kw):
    """The skeletal formula of a record with its left side at x and its middle at the height y."""
    return put(c, lambda cc, p: molecules.skeletal(cc, mol(name) if isinstance(name, str) else name, p, bond, **kw), x, y)


def mid(c, name, x, y, bond=0.72, **kw):
    """The same with its middle at (x, y)."""
    from chb.figlib.tikz import Canvas
    b = molecules.skeletal(Canvas(), mol(name) if isinstance(name, str) else name, (0.0, 0.0), bond, **kw).box
    return skel(c, name, x - (b[2] - b[0]) / 2, y, bond, **kw)


def flat(m, a, b, xyz=None):
    """Places with the middle of the bond from atom a to atom b at the origin, the bond along x, and the sheet of the double bond level."""
    full, places = mo.solid(m)
    p = np.asarray(places if xyz is None else xyz, float)
    a, b = a - 1, b - 1
    p = p - (p[a] + p[b]) / 2
    x = (p[b] - p[a]) / np.linalg.norm(p[b] - p[a])
    near = [j for bd in full.bonds for i, j in ((bd.a, bd.b), (bd.b, bd.a)) if i == a and j != b]
    v = p[near[0]] - p[a]
    z = v - (v @ x) * x
    z = z / np.linalg.norm(z)
    y = np.cross(z, x)
    return p @ np.stack([x, y, z], axis=1)


def built(smiles, xyz):
    """A molecule or an ion with places that are built by hand and not taken from a record: heavy atoms first, then their hydrogens."""
    m = mo.read(smiles)
    m.record = {"space": {"xyz": [list(map(float, p)) for p in xyz]}}
    assert len(m.with_hydrogens().atoms) == len(xyz)
    return m


def bridge(coming=None):
    """The bridged ion of ethene and bromine from round lengths: C to C 1.5, C to Br 2.1 and C to H 1.09 angstroms. The two carbon atoms
    are on x and bromine is above. coming is a place for the bromide ion, a separate piece. Gives a list of molecules."""
    high = math.sqrt(2.1 ** 2 - 0.75 ** 2)
    hs = [(s * (0.75 + 0.47), -0.22, t * 0.96) for s in (-1, 1) for t in (-1, 1)]
    out = [built("[CH2]1[CH2][Br+]1", [(-0.75, 0, 0), (0.75, 0, 0), (0, high, 0), *hs])]
    assert all(abs(math.dist((0.75 * (1 if k > 1 else -1), 0, 0), h) - 1.09) < 0.01 for k, h in enumerate(hs))
    if coming is not None:
        out.append(built("[Br-]", [coming]))
    return out


def together(c, parts, turn, tilt, scale, at, more=()):
    """Several molecules in one picture, mixed in depth."""
    rest = [q for m in parts[1:] for q in models.pieces(c, m, turn, tilt, scale, at)]
    models.molecule(c, parts[0], turn, tilt, scale, at, more=[*rest, *more])


def lobe(half, side, turn, tilt, scale, at, iso=0.3, zeta=3.07, n=28):
    """The outline on the page of one half of the pi cloud, for two carbon atoms at -half and +half on x: the surface on which the sum
    of the two 2p orbitals (Slater, 1.625 for carbon) has the share iso of its largest value. Gives the outline and the depth."""
    def psi(p):
        r = [math.dist(p, (s * half, 0, 0)) for s in (-1, 1)]
        return abs(p[1]) * (math.exp(-zeta * r[0]) + math.exp(-zeta * r[1]))
    top = max(psi((x, y, 0)) for x in np.linspace(0, half, 12) for y in np.linspace(0.1, 1.2, 60))
    pts = []
    for t in np.linspace(0.02, math.pi - 0.02, n):
        for f in np.linspace(0, 2 * math.pi, 2 * n, endpoint=False):
            u = np.array([math.sin(t) * math.cos(f), math.cos(t), math.sin(t) * math.sin(f)])
            lo, hi = 0.0, 3.0
            for _ in range(24):
                m = (lo + hi) / 2
                p = np.array([0, 0.62, 0]) + m * u
                lo, hi = (m, hi) if p[1] > 0 and psi(p) > iso * top else (lo, m)
            p = np.array([0, 0.62, 0]) + lo * u
            q, *_ = models._place(np.array([p[0], side * p[1], p[2]]), turn, tilt, at, scale)
            pts.append(tuple(q))
    depth = models.view((0, side * 0.62, 0), turn, tilt)[2]
    return _hull(pts), float(depth)


def _hull(pts):
    pts = sorted(set(pts))
    out = []
    for run in (pts, pts[::-1]):
        part = []
        for p in run:
            while len(part) > 1 and (part[-1][0] - part[-2][0]) * (p[1] - part[-2][1]) - (part[-1][1] - part[-2][1]) * (p[0] - part[-2][0]) <= 0:
                part.pop()
            part.append(p)
        out += part[:-1]
    return out


def clouded(c, m, a, b, turn, tilt, scale, at, colour=RICH, opacity=0.55, sheet=0.0, xyz=None):
    """A molecule with the cloud of its double bond a=b. sheet is the half length in angstroms of a level sheet, or 0."""
    p = flat(m, a, b, xyz)
    half = np.linalg.norm(p[a - 1] - p[b - 1]) / 2
    more = []
    for side in (1, -1):
        out, z = lobe(half, side, turn, tilt, scale, at)
        # a lobe is in front of the atoms or behind them as its side of the sheet is
        z = z * 100
        more.append((z, lambda out=out: c.path(out, color=colour, width=0.5, closed=True, fill=tint(colour, 0.55), opacity=opacity)))
    if sheet:
        w = 0.72 * sheet
        corners = [models._place(np.array(q, float), turn, tilt, at, scale)[0] for q in
                   ((-sheet, 0, -w), (sheet, 0, -w), (sheet, 0, w), (-sheet, 0, w))]
        more.append((-99 if tilt >= 0 else 99, lambda: c.path(corners, color="muted", width=0.4, closed=True, fill=tint(GREY, 0.88), opacity=0.8)))
    models.molecule(c, m, turn, tilt, scale, at, xyz=p, more=more)
    return p


def bones(c, x, y, pts, bonds, unit=0.72, plus=None, marks=(), colour="ink"):
    """A small skeleton for an ion that has no record: corners in bonds from (x, y), bonds as pairs of corners or (a, b, 2), and a plus
    sign with a ring at the corner `plus`. marks are (corner, text, dx, dy). Gives the places of the corners."""
    at = [np.array([x + unit * u, y + unit * v]) for u, v in pts]
    for a, b, *n in bonds:
        c.segment(at[a], at[b], color=colour, width=0.9)
        if n:
            u = (at[b] - at[a]) / np.linalg.norm(at[b] - at[a])
            w = np.array([-u[1], u[0]]) * 0.11 * (1 if n[0] == 2 else -1)
            c.segment(at[a] + 0.12 * u + w, at[b] - 0.12 * u + w, color=colour, width=0.9)
    if plus is not None:
        ring(c, at[plus], 0.17, POOR, 1.1)
        ways = sorted(math.atan2(*(at[b if a == plus else a] - at[plus])[::-1]) for a, b, *_ in bonds if plus in (a, b))
        gap, start = max((v - u, u) for u, v in zip(ways, [*ways[1:], ways[0] + 2 * math.pi], strict=True))
        c.text(at[plus] + 0.38 * np.array([math.cos(start + gap / 2), math.sin(start + gap / 2)]), "$+$", color=POOR, gap=0)
    for k, text, dx, dy in marks:
        words(c, at[k][0] + dx, at[k][1] + dy, text)
    return at


def letters(c, atoms, bonds, at=(0.0, 0.0), unit=0.95, colour="ink", trim=0.23):
    """A small formula with letters: atoms {key: (x, y, text)} in bonds from `at`, bonds as pairs of keys, or (a, b, 2)."""
    spot = {k: (at[0] + unit * x, at[1] + unit * y) for k, (x, y, _) in atoms.items()}
    for a, b, *n in bonds:
        p, q = np.array(spot[a]), np.array(spot[b])
        u = (q - p) / np.linalg.norm(q - p)
        w = np.array([-u[1], u[0]]) * 0.05
        for s in ((-1, 1) if n and n[0] == 2 else (0,)):
            c.segment(p + trim * u + s * w, q - trim * u + s * w, color=colour, width=0.9)
    for k, (_, _, t) in atoms.items():
        c.text(spot[k], t, color=colour, gap=0)
    return spot


__all__ = ["ALKENES", "CENTRE", "GREY", "HEAT", "HIGH", "IN", "LOW", "ORANGE", "OUT", "POOR", "RICH", "RIGHT", "STRUT", "WRONG", "bent", "bones",
           "box", "bridge", "bubble", "built", "clouded", "cross", "flat", "hook", "letters", "link", "lobe", "mid", "middle", "mol", "page", "put", "ring", "skel",
           "state", "step", "table", "tint", "together", "under", "way", "words"]
