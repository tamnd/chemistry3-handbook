"""Shared by the figures of B1, Chapter 3: the twenty amino acids on paper, in space and as numbers, wedge drawings of one carbon atom, and a
graph in centimetres.

    amino(c, "Lys", 3.0, 2.0)                # the common part in ink, the side chain in the colour of its group
    amino(c, "Leu", 3.0, 2.0, common=False)  # only the side chain, on a dark dot for the α carbon
    star(c, 3.0, 2.0, [(90, "COO-", 0), (0, "R", 0), (180, "NH3+", 0), (270, "H", 1)])      # 1: towards you, -1: away from you
    g = graph(c, 1.5, 1.0, 9.0, 5.0, (0, 14), (-2, 3), range(0, 15, 2), range(-2, 4), "pH", "charge")
    c.path([g(x, y) for ...])

A side chain on paper is a list of (parent, angle, letters, order). Parent 0 is the α carbon, and each row is the next atom.
"""

import math

import numpy as np
from _b1 import GROUPS, STRUT, tint
from _b1_03_space import ROWS, solid
from _b1_numbers import GROUP
from chb.figlib import elements

ORDER = list(ROWS)                                         # the order of the table in the text
WORDS = {"Ala": "alanine", "Arg": "arginine", "Asn": "asparagine", "Asp": "aspartate", "Cys": "cysteine", "Gln": "glutamine",
         "Glu": "glutamate", "Gly": "glycine", "His": "histidine", "Ile": "isoleucine", "Leu": "leucine", "Lys": "lysine",
         "Met": "methionine", "Phe": "phenylalanine", "Pro": "proline", "Ser": "serine", "Thr": "threonine", "Trp": "tryptophan",
         "Tyr": "tyrosine", "Val": "valine"}
# The volume of the part in a chain, Å³ (table "Proteinogenic amino acid" of Wikipedia), and the scale of Kyte and Doolittle (table
# "Amino acid")
VOLUME = {"Ala": 67, "Cys": 86, "Asp": 91, "Glu": 109, "Phe": 135, "Gly": 48, "His": 118, "Ile": 124, "Lys": 135, "Leu": 124, "Met": 124,
          "Asn": 96, "Pro": 90, "Gln": 114, "Arg": 148, "Ser": 73, "Thr": 93, "Val": 105, "Trp": 163, "Tyr": 141}
SCALE = {"Ala": 1.8, "Arg": -4.5, "Asn": -3.5, "Asp": -3.5, "Cys": 2.5, "Gln": -3.5, "Glu": -3.5, "Gly": -0.4, "His": -3.2, "Ile": 4.5,
         "Leu": 3.8, "Lys": -3.9, "Met": 1.9, "Phe": 2.8, "Pro": -1.6, "Ser": -0.8, "Thr": -0.7, "Trp": -0.9, "Tyr": -1.3, "Val": 4.2}

# letters: (the letter that stands at the place of the atom, the text to the right, the text to the left)
TEXT = {"H": ("H", "H", "H"), "C": ("C", "C", "C"), "N": ("N", "N", "N"), "O": ("O", "O", "O"), "S": ("S", "S", "S"),
        "CH3": ("C", "CH_3", "H_3C"), "CH2": ("C", "CH_2", "H_2C"), "OH": ("O", "OH", "HO"), "SH": ("S", "SH", "HS"),
        "NH": ("N", "NH", "HN"), "NH2": ("N", "NH_2", "H_2N"), "O-": ("O", "O^-", "^-O"), "NH3+": ("N", "NH_3^+", "^+H_3N"),
        "NH2+": ("N", "NH_2^+", "^+H_2N"), "COO-": ("C", "COO^-", "^-OOC"), "COOH": ("C", "COOH", "HOOC"),
        "CH2OH": ("C", "CH_2OH", "HOH_2C"), "CH2SH": ("C", "CH_2SH", "HSH_2C"), "VAL": ("C", "CH(CH_3)_2", "(H_3C)_2HC"),
        "R": ("R", "R", "R")}
WIDTH = {"H": 0.23, "C": 0.205, "N": 0.222, "O": 0.223, "S": 0.154, "R": 0.187}         # cm, at 9 points
CUT = 0.17                                                 # how far a bond stays from the middle of a letter, in cm
B = 0.6                                                    # the length of a bond in a side chain, in cm

SIDE = {
    "Gly": [(0, 90, "H", 1)],
    "Ala": [(0, 90, "CH3", 1)],
    "Val": [(0, 90, "", 1), (1, 150, "CH3", 1), (1, 30, "CH3", 1)],
    "Leu": [(0, 90, "", 1), (1, 30, "", 1), (2, 90, "CH3", 1), (2, -30, "CH3", 1)],
    "Ile": [(0, 90, "", 1), (1, 150, "CH3", 1), (1, 30, "", 1), (3, 90, "CH3", 1)],
    "Met": [(0, 90, "", 1), (1, 30, "", 1), (2, 90, "S", 1), (3, 30, "CH3", 1)],
    "Ser": [(0, 90, "", 1), (1, 30, "OH", 1)],
    "Thr": [(0, 90, "", 1), (1, 150, "CH3", 1), (1, 30, "OH", 1)],
    "Asn": [(0, 90, "", 1), (1, 30, "", 1), (2, 90, "O", 2), (2, -30, "NH2", 1)],
    "Gln": [(0, 90, "", 1), (1, 30, "", 1), (2, 90, "", 1), (3, 150, "O", 2), (3, 30, "NH2", 1)],
    "Hle": [(0, 90, "", 1), (1, 30, "", 1), (2, 90, "", 1), (3, 150, "CH3", 1), (3, 30, "CH3", 1)],       # in no protein
    "Cys": [(0, 90, "", 1), (1, 30, "SH", 1)],
    "Asp": [(0, 90, "", 1), (1, 30, "", 1), (2, 90, "O", 2), (2, -30, "O-", 1)],
    "Glu": [(0, 90, "", 1), (1, 30, "", 1), (2, 90, "", 1), (3, 150, "O", 2), (3, 30, "O-", 1)],
    "Lys": [(0, 90, "", 1), (1, 30, "", 1), (2, 90, "", 1), (3, 30, "", 1), (4, 90, "NH3+", 1)],
    "Arg": [(0, 90, "", 1), (1, 30, "", 1), (2, 90, "", 1), (3, 30, "NH", 1), (4, 90, "", 1), (5, 150, "NH2", 1), (5, 30, "NH2+", 2)],
}


def _go(p, angle, d):
    return p[0] + d * math.cos(math.radians(angle)), p[1] + d * math.sin(math.radians(angle))


def _polygon(first, angle, n, b):
    """The corners of a ring with n sides of length b. The first corner is given, and the middle lies from it in the direction of angle."""
    r = b / (2 * math.sin(math.pi / n))
    m = _go(first, angle, r)
    return [_go(m, angle + 180 + 360 * k / n, r) for k in range(n)], m


def side_chain(name, x=0.0, y=0.0, b=B, turn=0.0, flip=False, pro=0.75):
    """The places on paper: [(x, y, letters)] with the α carbon first, and [(a, b, order, middle of the ring or None)]. turn turns the drawing
    and flip takes its mirror image from left to right before that."""
    at, letters, bonds = [(0.0, 0.0)], [""], []
    if name in SIDE:
        for parent, angle, word, order in SIDE[name]:
            at.append(_go(at[parent], angle, b))
            letters.append(word)
            bonds.append((parent, len(at) - 1, order, None))
    elif name == "Pro":                                    # the ring goes back to the nitrogen, which is atom 4 here
        r = pro / (2 * math.sin(math.pi / 5))
        m = (-pro / 2, r * math.cos(math.pi / 5))
        at += [_go(m, -54 + 72 * k, r) for k in (1, 2, 3)] + [(-pro, 0.0)]
        letters += ["", "", "", "NH2+"]
        bonds += [(0, 1, 1, None), (1, 2, 1, None), (2, 3, 1, None), (3, 4, 1, None)]
    else:
        at.append(_go(at[0], 90, b))
        letters.append("")
        first = _go(at[1], 30, b)
        n = 6 if name in ("Phe", "Tyr") else 5
        ring, m = _polygon(first, 30, n, b)
        at += ring
        letters += {"Phe": [""] * 6, "Tyr": [""] * 6, "His": ["", "N", "", "NH", ""], "Trp": ["", "", "NH", "", ""]}[name]
        double = {"Phe": (0, 2, 4), "Tyr": (0, 2, 4), "His": (1, 4), "Trp": (0,)}[name]
        bonds += [(0, 1, 1, None), (1, 2, 1, None)] + [(2 + k, 2 + (k + 1) % n, 2 if k in double else 1, m) for k in range(n)]
        if name == "Tyr":
            at.append(_go(at[5], 30, b))
            letters.append("OH")
            bonds.append((5, 8, 1, None))
        if name == "Trp":                                  # the ring of six on the side between corners 3 and 4 of the ring of five
            p, q = np.array(at[5]), np.array(at[6])
            out = (p + q) / 2 - np.array(m)
            mid = (p + q) / 2 + out / np.linalg.norm(out) * b * math.sqrt(3) / 2
            a0 = math.degrees(math.atan2(*(p - mid)[::-1]))
            a1 = math.degrees(math.atan2(*(q - mid)[::-1]))
            s = -60 if (a1 - a0) % 360 < 180 else 60
            at += [_go(mid, a0 + s * k, b) for k in (1, 2, 3, 4)]
            letters += [""] * 4
            bonds += [(5, 7, 1, mid), (7, 8, 2, mid), (8, 9, 1, mid), (9, 10, 2, mid), (10, 6, 1, mid)]
            bonds = [(i, j, 2 if (i, j) == (5, 6) else o, mm) for i, j, o, mm in bonds]
    t = math.radians(turn)
    s = -1 if flip else 1

    def move(p):
        return x + s * p[0] * math.cos(t) - p[1] * math.sin(t), y + s * p[0] * math.sin(t) + p[1] * math.cos(t)
    return [(*move(p), w) for p, w in zip(at, letters)], [(i, j, o, None if m is None else move(m)) for i, j, o, m in bonds]


def write(c, p, word, left=False, color="ink"):
    """Letters with the first (or for left the last) heavy letter at p."""
    letter, right, other = TEXT[word]
    w = WIDTH[letter] / 2
    x = p[0] + w if left else p[0] - w
    # "HO" ends with the letter of the bond, "OH" begins with it
    c.label((x, p[1]), rf"\mathrm{{{other if left else right}}}", pos="left" if left else "right", color=color, gap=0)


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


def amino(c, name, x, y, b=B, arm=0.75, common=True, turn=0.0, flip=False, plain=False, colour=None, letter=True, width=1.1, cloud=()):
    """An amino acid at pH 7 on paper, with its α carbon at (x, y): NH3+ to the left, COO- to the right, H below, the side chain upwards. turn
    and flip as in side_chain. plain draws all in ink. common=False leaves the common part out. cloud are numbers of atoms of the side chain
    with a coloured cloud under them. Gives the places of the side chain."""
    ink = "ink" if plain else colour or GROUPS[GROUP[name]]
    at, bonds = side_chain(name, x, y, b, turn, flip, arm)
    for k in cloud:
        c.circle(at[k][:2], 0.36, n=40, fill=tint(ink, 0.72), color=None)
    if cloud:
        for i in cloud:
            for j in cloud:
                if i < j and math.dist(at[i][:2], at[j][:2]) < 1.2 * b:
                    p, q = np.array(at[i][:2]), np.array(at[j][:2])
                    u = (q - p) / np.linalg.norm(q - p)
                    n = 0.36 * np.array([-u[1], u[0]])
                    c.polygon([p + n, q + n, q - n, p - n], fill=tint(ink, 0.72), color=None)
    first = CUT if common and letter else 0.0
    for i, j, order, middle in bonds:
        if name == "Pro" and not common and j == 4:
            pass
        bond(c, at[i][:2], at[j][:2], order, (first if i == 0 else CUT if at[i][2] else 0.0, CUT if at[j][2] else 0.0), ink, width, middle)
    for k, (px, py, word) in enumerate(at):
        if word and not (name == "Pro" and k == 4):
            write(c, (px, py), word, _leans(at, bonds, k), ink)
    if not common:
        if name == "Pro":
            write(c, at[4][:2], "N", False, "ink")
            bond(c, at[0][:2], at[4][:2], 1, (0, CUT), "ink", width)
        c.circle((x, y), 0.075, n=24, fill="ink", color=None)
        return at
    if letter:
        c.label((x, y), r"\mathrm{C}", pos="center", color="ink")
    s = -1 if flip else 1
    for angle, word in ((180, "NH2+" if name == "Pro" else "NH3+"), (0, "COO-"), (270, "H")):
        d = angle if s == 1 else 180 - angle
        q = _go((x, y), d + turn, arm)
        bond(c, (x, y), q, 1, (CUT if letter else 0.0, CUT + 0.01), "ink", width)
        write(c, q, word, math.cos(math.radians(d + turn)) < -0.3, "ink")
    return at


def _leans(at, bonds, k):
    """Letters go to the left when the bond of the atom comes from the right."""
    near = [j if i == k else i for i, j, _, _ in bonds if k in (i, j)]
    if len(near) > 1:
        return False
    return at[near[0]][0] > at[k][0] + 0.1


def hand(groups):
    """L or D, from [(angle, letters, depth)]: the depth is 1 towards the reader, -1 away, 0 in the plane. With the H towards the eye L reads
    CO, R, N clockwise."""
    v = {}
    for angle, word, depth in groups:
        kind = {"COO-": "CO", "NH3+": "N", "H": "H"}.get(word, "R")
        v[kind] = np.array([math.cos(math.radians(angle)), math.sin(math.radians(angle)), 0.9 * depth])
    s = np.dot(v["H"], np.cross(v["CO"], v["R"]) + np.cross(v["R"], v["N"]) + np.cross(v["N"], v["CO"]))
    if abs(s) < 0.2:
        raise ValueError("the drawing does not show a hand")
    return "L" if s < 0 else "D"


def star(c, x, y, groups, arm=0.85, colours=None, width=1.1, letter="C"):
    """A carbon atom with its neighbours: [(angle, letters, depth)]. A wedge comes towards the reader, dashes go away."""
    for angle, word, depth in groups:
        ink = (colours or {}).get(word, "ink")
        p, q = _go((x, y), angle, CUT if letter else 0.0), _go((x, y), angle, arm - CUT - 0.02)
        n = np.array([-math.sin(math.radians(angle)), math.cos(math.radians(angle))])
        p, q = np.array(p), np.array(q)
        if depth == 0:
            c.segment(p, q, color=ink, width=width)
        elif depth > 0:
            c.polygon([p, q + 0.085 * n, q - 0.085 * n], fill=ink, color=ink, width=0.3)
        else:
            for k in range(1, 8):
                a = p + (q - p) * k / 7
                w = 0.012 + 0.08 * k / 7
                c.segment(a + w * n, a - w * n, color=ink, width=0.9)
        if word:
            write(c, _go((x, y), angle, arm), word, math.cos(math.radians(angle)) < -0.3, ink)
    if letter:
        c.label((x, y), rf"\mathrm{{{letter}}}", pos="center", color="ink")


def balls(c, atoms, bonds, x, y, turn=0.0, tilt=0.0, scale=0.55, letters=True, radius=None, shade=None):
    """Balls and sticks in the order from back to front. shade gives a colour for the ring round an atom, by its number."""
    a, b = math.radians(turn), math.radians(tilt)
    p = np.array([q[1:] for q in atoms], float)
    u = p[:, 0] * math.cos(a) + p[:, 2] * math.sin(a)
    w = p[:, 2] * math.cos(a) - p[:, 0] * math.sin(a)
    v, z = p[:, 1] * math.cos(b) - w * math.sin(b), p[:, 1] * math.sin(b) + w * math.cos(b)
    f = 14.0 / (14.0 - z)
    at = np.stack([x + scale * f * u, y + scale * f * v], axis=1)
    size = [scale * f[i] * (radius or (0.25 if q[0] == "H" else 0.37)) for i, q in enumerate(atoms)]
    parts = [(z[i], "atom", i) for i in range(len(atoms))]
    for i, j, order in bonds:
        parts.append(((z[i] + z[j]) / 2, "bond", (i, j, order)))
    for _, kind, what in sorted(parts, key=lambda t: t[0]):
        if kind == "bond":
            i, j, order = what
            m = np.stack([u, v, z], axis=1)                # the bond stops at the surface of each ball
            far = np.linalg.norm(m[j] - m[i])
            ends = [m[i] + (m[j] - m[i]) * size[i] / scale / f[i] / far, m[j] - (m[j] - m[i]) * size[j] / scale / f[j] / far]
            p1, p2 = (np.array([x + scale * 14.0 / (14.0 - e[2]) * e[0], y + scale * 14.0 / (14.0 - e[2]) * e[1]]) for e in ends)
            d = p2 - p1
            length = np.linalg.norm(d) or 1.0
            n = np.array([-d[1], d[0]]) / length * 0.08 * scale
            for k in range(order):
                s = (2 * k - order + 1) * n
                c.segment(p1 + s, p2 + s, color="ink", width=1.2)
        else:
            i = what
            if shade and i in shade:
                c.circle(at[i], size[i] + 0.07, n=48, fill=shade[i], color=None)
            hidden = any(z[k] > z[i] and np.linalg.norm(at[k] - at[i]) < size[k] + 0.3 * size[i] for k in range(len(atoms)) if k != i)
            elements.atom(c, at[i], atoms[i][0], size[i], "symbol" if letters and size[i] > 0.16 and not hidden else "none")
    return at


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


def signed(z, digits=0):
    """A charge with its sign, as math: +3, 0, -1.00."""
    if round(z, digits) == 0:
        return f"${0:.{digits}f}$"
    return f"${z:+.{digits}f}$"


__all__ = [
    "GROUP",
    "ORDER",
    "SCALE",
    "SIDE",
    "VOLUME",
    "WORDS",
    "B",
    "amino",
    "balls",
    "bar",
    "bond",
    "graph",
    "hand",
    "side_chain",
    "signed",
    "solid",
    "star",
    "write",
]
