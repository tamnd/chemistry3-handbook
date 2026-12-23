"""Shared by the figures of O1 Chapter 5 on rings: the chair with its groups, the price of a chair, rings in space on their
way through a flip, and the strain of the rings from three to eight carbon atoms.

The chair is the one of F4 Chapter 6: the corners run with the clock as seen from above, and "up" and "down" are two words apart
from upright and outward. Energies are in kJ/mol, lengths in ångströms, and the page is in centimetres.
"""

import math

import numpy as np
from _o1 import CENTRE, PT, page, tint
from _o1_05 import B, CHEAP, COLD, DEAR, GAUCHE, H_LENGTH, RT, SHAPE, TETRA, ph, ratio, words
from _o1_numbers import FORMATION, R

from chb.figlib import models, molecules
from chb.molecule import Atom, Bond, Molecule

COLOURS = "real"
LINE, SMALL, WIDTH = molecules.LINE, molecules.SMALL, molecules.WIDTH
CAP, GAP = molecules.CAP * SMALL * PT, 1.7 * PT
UPRIGHT, OUTWARD = DEAR, CENTRE

# ------------------------------------------------------------------------------------------------ the cost of the upright place
KCAL = {"F": 0.15, "CN": 0.17, "Br": 0.38, "Cl": 0.43, "OCH3": 0.6, "OH": 0.87, "COOH": 1.35, "NH2": 1.6, "CH3": 1.7, "C2H5": 1.75,
        "C(CH3)3": 4.9}                                   # the table of Wikipedia, page A value
COST = {g: 4.184 * v for g, v in KCAL.items()}
COST["CH(CH3)2"] = 4.184 * 2.2                            # the table of the course CHEM 330 in Vancouver
METHYL = SHAPE["methylcyclohexane axial"]                 # 7.3: the measured value of the paper of 1976


def outward_share(cost, celsius=25.0):
    k = ratio(cost, celsius)
    return k / (1 + k)


# ------------------------------------------------------------------------------------------------ strain
STEP = FORMATION["propane"] - FORMATION["ethane"]         # one more CH2 group in an open chain
RINGS = {3: FORMATION["cyclopropane"], 4: 26.6, 5: FORMATION["cyclopentane"], 6: FORMATION["cyclohexane"], 7: -117.9, 8: -126.1}
STRAIN = {n: h - n * STEP for n, h in RINGS.items()}
assert [round(STRAIN[n], 1) for n in RINGS] == [115.4, 109.4, 27.1, 1.1, 27.0, 39.5]

# ------------------------------------------------------------------------------------------------ letters
GROUPS = {"H": ["H"], "CH3": ["C", "H3"], "NH2": ["N", "H2"], "OH": ["O", "H"], "Cl": ["Cl"], "Br": ["Br"], "F": ["F"], "CN": ["C", "N"],
          "OCH3": ["O", "C", "H3"], "COOH": ["C", "O", "O", "H"],
          "C2H5": ["C2", "H5"], "CH(CH3)2": ["C", "H", "(", "C", "H3", ")2"], "C(CH3)3": ["C", "(", "C", "H3", ")3"], "R": ["R"]}


def unit(v):
    v = np.asarray(v, float)
    return v / (np.linalg.norm(v) or 1.0)


def _part(s):
    if s.startswith(")"):
        return ")_{" + s[1:] + "}", 0.32 * SMALL + 0.465 * 6 + 0.5
    letters, digits = s.rstrip("0123456789"), s[len(s.rstrip("0123456789")):]
    w = sum(WIDTH.get(ch, 0.32) for ch in letters) * SMALL
    if digits:
        return rf"\mathrm{{{letters}}}_{{{digits}}}", w + 0.465 * len(digits) * 6 + 0.5
    return rf"\mathrm{{{letters}}}" if letters != "(" else "(", w


def group(c, p, name, side="right", color=None):
    """The letters of a group. The atom that holds the bond has its middle at p. Gives the box of that atom."""
    parts = list(GROUPS[name])
    color = color or ("ink")
    own = _part(GROUPS[name][0])[1] * PT
    if side == "left":
        parts = parts[::-1] if "(" not in parts else [*parts[parts.index("("):], "CH" if "H" in parts else "C"]
        own = own if parts[-1] != "CH" else _part("CH")[1] * PT
    done = [_part(s) for s in parts]
    total = sum(w for _, w in done) * PT
    x = p[0] + (total - own) / 2 * (1 if side == "right" else -1)
    c.label((x, p[1]), rf"\smash{{{''.join(t for t, _ in done)}}}\vphantom{{\mathrm{{H}}}}", pos="center", color=color,
            box=(total, CAP))
    return (p[0] - own / 2, p[1] - CAP / 2, p[0] + own / 2, p[1] + CAP / 2)


def formula(name):
    """The letters of a group as one word, for a label."""
    return "$" + "".join(_part(s)[0] for s in GROUPS[name]) + "$"


def clear(p, q, box):
    """How far a line from p to q goes before it is out of the box round p."""
    d = unit(np.asarray(q, float) - p)
    out = math.inf
    for k, lo, hi in ((0, box[0] - GAP, box[2] + GAP), (1, box[1] - GAP, box[3] + GAP)):
        if abs(d[k]) > 1e-9:
            out = min(out, max((lo - p[k]) / d[k], (hi - p[k]) / d[k]))
    return out


# ------------------------------------------------------------------------------------------------ the chair
def chair(turn=-13.0, tilt=14.0, high=0, b=B):
    """The ideal chair on the page: the six corners, and for each the end of its upright (axial) and of its outward
    (equatorial) bond, all for a bond of length 1. The corners run with the clock as seen from above, corner 0 at the back
    right. The corners high, high + 2, high + 4 stand above the others."""
    r, z = math.sqrt(8 / 9), 1 / 6
    t = math.radians(tilt)

    def flat(p):
        return np.array([p[0], p[2] * math.cos(t) + p[1] * math.sin(t)])

    out = []
    for k in range(6):
        a = math.radians(60 - 60 * k + turn)
        s = 1 if (k - high) % 2 == 0 else -1
        u = np.array([math.cos(a), math.sin(a), 0])
        p = r * u + (0, 0, s * z)
        out.append((flat(p), flat(p + (0, 0, s)), flat(p + math.sqrt(8 / 9) * u - (0, 0, s / 3)), s, float(p[1])))
    return out


def draw_chair(c, o, groups, size=1.0, high=0, turn=None, tilt=14.0, letters=(), color=None, numbers=(), reach=0.85, line=1.0, bold=False,
               colors=None, stress=()):
    """A chair. groups = {corner: {"up": name, "down": name}}. The function finds which of the two is upright. letters are
    the corners with an atom of their own, as {0: "O"}. numbers are texts for the corners. colors = (upright, outward)."""
    o = np.asarray(o, float)
    turn = (-13.0 if high == 0 else 13.0) if turn is None else turn
    corners, letters = chair(turn, tilt, high), dict(letters)
    p = [o + size * q[0] for q in corners]
    boxes = {}
    for k in stress:
        c.circle(p[k], 0.24, n=32, color=None, fill=tint("accent", 0.78))
    for k, name in letters.items():
        boxes[k] = group(c, p[k], name)
    for k in range(6):
        a, b2, j = p[k], p[(k + 1) % 6], (k + 1) % 6
        d = unit(b2 - a)
        a2 = a + clear(a, b2, boxes[k]) * d if k in boxes else a
        b3 = b2 - clear(b2, a, boxes[j]) * d if j in boxes else b2
        c.segment(a2, b3, color="ink", width=2.4 if bold and k in (1, 2, 3) else line)
    for k, two in groups.items():
        _, axial, out, s, _ = corners[k]
        for way, name in two.items():
            upright = (way == "up") == (s > 0)
            q = p[k] + reach * size * ((axial if upright else out) - corners[k][0])
            col = color if colors is None else colors[0 if upright else 1]
            box = group(c, q, name, "left" if q[0] < p[k][0] - 0.2 else "right", color=col)
            c.segment(p[k], q - clear(q, p[k], box) * unit(q - p[k]), color=col or "ink", width=line)
    for k, words in dict(numbers).items():
        s, back = corners[k][3], k in (5, 0)
        dx = 0.13 * np.sign(p[k][0] - o[0]) if k in (1, 4) else 0.0 if (s > 0) == back else 0.13 * np.sign(o[0] - p[k][0])
        m = p[k] + (dx, -0.27 * s)          # on the side away from the upright bond
        c.text(m, words, color="mutedtext")
    return p


# ------------------------------------------------------------------------------------------------ a ring in space
def ring(theta, phi=30.0):
    """The six carbon atoms of a ring on its way from one chair (theta 0) over the half-chair (51), the twist (90) and the second
    half-chair (129) to the other chair (180), after Cremer and Pople. All bonds have 1.53 Å, and the angles are as near to
    109.5° as the heights allow."""
    t, p = math.radians(theta), math.radians(phi)
    q = 0.625 + 0.12 * math.sin(t) ** 2 - 0.12 * math.sin(2 * t) ** 2
    k = np.arange(6)
    z = math.sqrt(1 / 3) * q * math.sin(t) * np.cos(p + 2 * math.pi * k / 3) + math.sqrt(1 / 6) * q * math.cos(t) * (-1.0) ** k
    xy = 1.45 * np.array([[math.cos(-a), math.sin(-a)] for a in 2 * math.pi * k / 6]).ravel()
    far = 2 * B * math.sin(TETRA / 2)

    def miss(v):
        r = np.column_stack([v.reshape(6, 2), z])
        one = np.linalg.norm(r - np.roll(r, -1, 0), axis=1) - B
        two = np.linalg.norm(r - np.roll(r, -2, 0), axis=1) - far
        return np.concatenate([20 * one, two, [0.01 * v[1::2].sum(), 0.01 * v[::2].sum(), 0.01 * v[1]]])

    for _ in range(40):
        m = miss(xy)
        jac = np.array([(miss(xy + 1e-6 * e) - m) / 1e-6 for e in np.eye(12)]).T
        xy = xy - np.linalg.lstsq(jac, m, rcond=None)[0]
    r = np.column_stack([xy.reshape(6, 2), z])
    assert np.abs(np.linalg.norm(r - np.roll(r, -1, 0), axis=1) - B).max() < 0.01
    return r


def two_places(r, k):
    """The directions of the upper and of the lower group at the corner k. A flip never exchanges the two."""
    n = len(r)
    u, v = unit(r[k] - r[k - 1]), unit(r[k] - r[(k + 1) % n])
    half, side = unit(u + v), unit(np.cross(u, v))
    if side[2] < 0:
        side = -side
    return [half / math.sqrt(3) + s * math.sqrt(2 / 3) * side for s in (1, -1)]


def twist(r, k):
    """The turn angle of the bond from corner k to corner k + 1, in degrees."""
    n = len(r)
    a, b2, d, e = (r[(k + j) % n] for j in (-1, 0, 1, 2))
    x, y, w = b2 - a, d - b2, e - d
    p, q = np.cross(x, y), np.cross(y, w)
    return math.degrees(math.atan2(np.dot(np.cross(p, q), unit(y)), np.dot(p, q)))


assert np.allclose([abs(twist(ring(0), k)) for k in range(6)], 60, atol=1.0)


def standing(p):
    """The places with the axis of the ring upright on the page, for `models.view` and `models.molecule`."""
    p = np.asarray(p, float)
    return np.stack([p[..., 0], p[..., 2], -p[..., 1]], axis=-1)


def flat(p, turn=0.0, tilt=14.0, scale=1.0, at=(0.0, 0.0)):
    """The points of the page for places in space, with no perspective."""
    return [np.asarray(at, float) + scale * models.view(q, turn, tilt)[:2] for q in standing(p)]


def methyl_ring(theta, k=0):
    """Methylcyclohexane with the methyl group on the upper place of corner k: the places of the ring, then the methyl carbon, the
    other hydrogen of that corner, the ten hydrogens of the ring, the three of the methyl group; and the symbols and bonds."""
    r = ring(theta)
    at, symbols, bonds = [*r], ["C"] * 6, [(j, (j + 1) % 6) for j in range(6)]

    def add(p, s, j):
        at.append(p), symbols.append(s), bonds.append((j, len(at) - 1))
        return len(at) - 1

    m = None
    for j in range(6):
        up, down = two_places(r, j)
        if j == k:
            m = add(r[j] + B * up, "C", j)
            add(r[j] + H_LENGTH * down, "H", j)
        else:
            add(r[j] + H_LENGTH * up, "H", j), add(r[j] + H_LENGTH * down, "H", j)
    u = unit(at[m] - r[k])
    w = unit(r[k - 1] - r[k])
    x = unit(w - np.dot(w, u) * u)
    y = np.cross(u, x)
    for a in np.radians((60, 180, 300)):
        add(at[m] + H_LENGTH * (-math.cos(TETRA) * u + math.sin(TETRA) * (math.cos(a) * x + math.sin(a) * y)), "H", m)
    return np.array(at), symbols, bonds, m


def space_model(c, xyz, symbols, bonds, turn, tilt, scale, at, ring=None, color=DEAR):
    """A model of balls and sticks from places in space, with the axis of the ring upright. ring marks one atom."""
    p = standing(xyz)
    p = p - p[:6].mean(0)
    mol = Molecule("", [Atom(s) for s in symbols], [Bond(*b) for b in bonds], record={"space": {"xyz": p.tolist()}})
    models.molecule(c, mol, turn, tilt, scale, at)
    if ring is not None:
        c.circle(models._place(p[ring], turn, tilt, at, scale)[0], 0.62 * scale, n=48, color=color, width=1.6)
    return [models._place(q, turn, tilt, at, scale)[0] for q in p]


__all__ = ["B", "CENTRE", "CHEAP", "COLD", "COST", "DEAR", "GAUCHE", "LINE", "METHYL", "OUTWARD", "PT", "R", "RINGS", "RT", "SHAPE", "STEP", "STRAIN", "UPRIGHT", "chair", "clear", "draw_chair", "flat", "formula", "group", "methyl_ring", "outward_share", "page", "ph", "ratio", "ring", "space_model", "standing", "tint", "twist", "two_places", "unit", "words"]
