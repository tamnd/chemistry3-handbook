"""Shared by the figures of B1, Chapter 4: the backbone of ubiquitin (data/B1/ubiquitin-backbone), the map of the two free angles from the
smallest distances between atoms, a chain of residues on paper, atoms and ribbons in space.

    at = ramachandran(c, 1.4, 1.2, 6.0, "side")          # the map in a square of 6 cm; at(phi, psi) is a place on the page
    p = paper(c, ["His", "Glu", "Lys"], 1.0, 3.0)        # a chain on paper; p[2, "O"] is the oxygen of the second residue
    ribbon(c, ca, o, 4.0, 3.0, 20, 10, 0.5)              # a flat band through the α carbons, from back to front

Angles are in degrees with the sign of the IUPAC rule, lengths in Å.
"""

import csv
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from _b1 import STRUT, tint
from _b1_03 import CUT, _go, amino, bond, write

RED = "#B91C1C"                                            # the letter O and its bonds
HELIX, STRAND = "#7C3AED", "#0F766E"                       # no colours of groups
OPEN = "#0F6868"
USUAL, OUTER = tint(OPEN, 0.55), tint(OPEN, 0.84)           # areas of the map
DATA = Path(__file__).resolve().parents[2] / "data/B1/ubiquitin-backbone/extract"


@lru_cache
def backbone():
    """{residue: {atom: place in Å}} and {residue: name with three letters}, from 1UBQ."""
    at, name = {}, {}
    with open(DATA / "backbone.csv", encoding="utf-8") as h:
        for r in csv.DictReader(h):
            i = int(r["residue"])
            at.setdefault(i, {})[r["atom"]] = np.array([float(r[k]) for k in ("x_A", "y_A", "z_A")])
            name[i] = r["name"].title()
    return at, name


@lru_cache
def angles():
    """{residue: (φ, ψ)} for residues 2 to 75, computed here from the places."""
    a, _ = backbone()
    return {i: (dihedral(a[i - 1]["C"], a[i]["N"], a[i]["CA"], a[i]["C"]), dihedral(a[i]["N"], a[i]["CA"], a[i]["C"], a[i + 1]["N"]))
            for i in range(2, 76)}


def dihedral(p, q, r, s):
    """The angle of twist of four points in degrees: look along q to r, and clockwise is plus."""
    u, v, w = q - p, r - q, s - r
    m, n = np.cross(u, v), np.cross(v, w)
    return math.degrees(math.atan2(np.linalg.norm(v) * (u @ n), m @ n))


# ---------------------------------------------------------------------------------------------------------------- the map of the angles
LIMITS = {"CC": (3.2, 3.0), "CO": (2.8, 2.7), "CN": (2.9, 2.8), "CH": (2.4, 2.2), "OO": (2.8, 2.7), "NO": (2.7, 2.6), "HO": (2.4, 2.2),
          "NN": (2.7, 2.6), "HN": (2.4, 2.2), "HH": (2.0, 1.9)}                                                   # Å: usual, outer
BONDS = (("N", "A"), ("A", "C"), ("C0", "N"), ("A0", "C0"), ("O0", "C0"), ("HN", "N"), ("O", "C"), ("N2", "C"), ("A2", "N2"), ("H2", "N2"),
         ("B", "A"), ("HA", "A"), ("HB", "A"))
STEP = 2


def place(a, b, c, r, angle, twist):
    """The atom at the distance r from c with the angle at c and the twist about b-c. twist may be an array."""
    t, w = math.radians(angle), np.radians(np.asarray(twist, float))[..., None]
    u = (c - b) / np.linalg.norm(c - b, axis=-1, keepdims=True)
    n = np.cross(b - a, u)
    n = n / np.linalg.norm(n, axis=-1, keepdims=True)
    return c + r * (-math.cos(t) * u + math.sin(t) * np.cos(w) * np.cross(n, u) + math.sin(t) * np.sin(w) * n)


def two_links(phi, psi, glycine=False):
    """The atoms of a residue between two flat links. The names: A0, C0, O0 of the residue before, N, HN, A, HA, B, C, O of the residue, and N2, H2,
    A2 of the residue after. phi and psi may be arrays of the same form."""
    phi, psi = np.asarray(phi, float), np.asarray(psi, float)
    n, a, t = np.zeros(3), np.array([1.4734, 0, 0]), math.radians(110.0)
    c = a + 1.5216 * np.array([-math.cos(t), math.sin(t), 0])
    x = {"N": n, "A": a, "C": c}
    x["C0"] = place(c, a, n, 1.3192, 121.4, phi)
    x["A0"] = place(a, n, x["C0"], 1.5216, 116.8, 180)
    x["O0"] = place(a, n, x["C0"], 1.245, 123.5, 0)
    x["HN"] = place(c, a, n, 1.01, 119.3, phi + 180)
    x["O"] = place(n, a, c, 1.245, 119.7, psi + 180)
    x["N2"] = place(n, a, c, 1.3192, 116.8, psi)
    x["A2"] = place(a, c, x["N2"], 1.4734, 121.4, 180)
    x["H2"] = place(a, c, x["N2"], 1.01, 119.3, 0)
    p, q = (n - a) / np.linalg.norm(n - a), (c - a) / np.linalg.norm(c - a)
    b, s, h = -(p + q) / np.linalg.norm(p + q), np.cross(p, q) / np.linalg.norm(np.cross(p, q)), math.radians(54.75)
    side, back = b * math.cos(h) + s * math.sin(h), b * math.cos(h) - s * math.sin(h)                              # an L amino acid
    x["HB" if glycine else "B"] = a + (1.09 if glycine else 1.53) * side
    x["HA"] = a + 1.09 * back
    return x


def element(atom):
    return {"A": "C", "B": "C"}.get(atom[0], atom[0]) if atom != "HB" else "H"


@lru_cache
def _far():
    """The pairs of atoms with four or more bonds between them."""
    names = sorted({a for b in BONDS for a in b})
    d = {(a, b): 0 if a == b else 1 if (a, b) in BONDS or (b, a) in BONDS else 99 for a in names for b in names}
    for k in names:
        for a in names:
            for b in names:
                d[a, b] = min(d[a, b], d[a, k] + d[k, b])
    return [(a, b) for a in names for b in names if a < b and d[a, b] >= 4]


def bumps(phi, psi, glycine=False, which=1):
    """The pairs of atoms that are closer than the usual (0) or the outer (1) limit: (atom, atom, distance)."""
    x, out = two_links(phi, psi, glycine), []
    for a, b in _far():
        if a in x and b in x:
            r = float(np.linalg.norm(x[a] - x[b]))
            if r < LIMITS["".join(sorted(element(a) + element(b)))][which] - 1e-9:
                out.append((a, b, r))
    return out


@lru_cache
def allowed(glycine=False):
    """Two tables of true and false, [ψ][φ], in steps of 2°: does the pair fit with the usual limits, and with the outer ones?"""
    v = np.arange(-180 + STEP / 2, 180, STEP)
    phi, psi = np.meshgrid(v, v)
    x = two_links(phi, psi, glycine)
    ok = [np.ones(phi.shape, bool), np.ones(phi.shape, bool)]
    for a, b in _far():
        if a in x and b in x:
            r = np.linalg.norm(x[a] - x[b], axis=-1)
            for k in (0, 1):
                ok[k] &= r >= LIMITS["".join(sorted(element(a) + element(b)))][k] - 1e-9
    share = [round(100 * t.mean()) for t in ok]
    assert share == ([29, 56] if glycine else [12, 31]), share
    return ok


def loops(mask):
    """The borders of the true areas: closed lines through the corners of the cells, in degrees. Around an area they run counterclockwise, around a
    hole clockwise."""
    n = len(mask)
    full = np.zeros((n + 2, n + 2), bool)
    full[1:-1, 1:-1] = mask
    go = {}
    for r, k in zip(*np.nonzero(full)):
        for p, q, near in (((k, r), (k + 1, r), full[r - 1, k]), ((k + 1, r), (k + 1, r + 1), full[r, k + 1]),
                           ((k + 1, r + 1), (k, r + 1), full[r + 1, k]), ((k, r + 1), (k, r), full[r, k - 1])):
            if not near:
                go.setdefault(p, []).append(q)
    out = []
    while go:
        start = p = next(iter(go))
        line = [p]
        while True:
            q = go[p].pop()
            if not go[p]:
                del go[p]
            line.append(q)
            p = q
            if p == start:
                break
        corners = [line[i] for i in range(len(line) - 1)
                   if (line[i][0] - line[i - 1 if i else -2][0], line[i][1] - line[i - 1 if i else -2][1]) != (line[i + 1][0] - line[i][0], line[i + 1][1] - line[i][1])]
        out.append([(-180 + STEP * (a - 1), -180 + STEP * (b - 1)) for a, b in corners])
    return out


def area(line):
    return sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(line, line[1:] + line[:1])) / 2


def ramachandran(c, x, y, s, areas="side", ticks=90, border=None, words=True):
    """The plot of φ and ψ in a square with the side s and its lower left corner at (x, y). areas: "side", "glycine" or None. border: the outer line
    of the other map. Gives the map from angles to the page."""
    def at(phi, psi):
        return x + s * (phi + 180) / 360, y + s * (psi + 180) / 360
    if areas:
        usual, outer = allowed(areas == "glycine")
        for mask, fill, under in ((outer, OUTER, "white"), (usual, USUAL, OUTER)):
            for line in sorted(loops(mask), key=area, reverse=True):
                c.polygon([at(*p) for p in line], fill=fill if area(line) > 0 else under, color=None)
    if border:
        for line in loops(allowed(border == "glycine")[1]):
            c.path([at(*p) for p in line], color="muted", width=0.8, closed=True)
    for t in range(-180 + ticks, 180, ticks):
        c.segment(at(t, -180), at(t, 180), color="muted" if t == 0 else "light", width=0.6)
        c.segment(at(-180, t), at(180, t), color="muted" if t == 0 else "light", width=0.6)
    c.polygon([at(-180, -180), at(180, -180), at(180, 180), at(-180, 180)], color="ink", width=1.0)
    for t in range(-180, 181, ticks if s > 3 else 180):
        c.label(at(t, -180), f"{t}", pos="below", gap=4)
        c.label(at(-180, t), f"{t}", pos="left", gap=4)
    if words:
        c.text((x + s / 2, y - 0.8), STRUT + "φ, degrees", color="mutedtext")
        c.text((x, y + s + 0.3), STRUT + "ψ, degrees", pos="right", color="mutedtext", gap=0)
    return at


def star5(c, p, r=0.13, color="ink", width=1.5):
    """A cross that lies, for a residue on the plot."""
    c.segment((p[0] - r, p[1] - r), (p[0] + r, p[1] + r), color=color, width=width)
    c.segment((p[0] - r, p[1] + r), (p[0] + r, p[1] - r), color=color, width=width)


# ---------------------------------------------------------------------------------------------------------------- a chain on paper
def paper(c, names, x, y, b=0.8, up=True, left=False, side=0.58, ends=True, thick=1.8, flips=(), dots=True, colour=None, show=True):
    """A stretched chain at pH 7.4 with the N of the first residue at (x, y). left lets it run from the right to the left. The side chains have the colours
    of their groups. flips are numbers of residues whose side chain is mirrored. A name "" leaves a residue without a side chain. Gives the places,
    with the keys (residue, "N", "A", "C", "O", "H")."""
    s, dx, dy = -1 if left else 1, b * math.cos(math.radians(30)), b / 2
    at, n = {}, len(names)
    for k in range(3 * n):
        high = (k % 2 == 0) == up
        at[k // 3 + 1, "NAC"[k % 3]] = (x + s * k * dx, y + (dy if high else 0))
    out = {k: 1 if ((3 * (k[0] - 1) + "NAC".index(k[1])) % 2 == 0) == up else -1 for k in at}                      # up or down
    for i in range(1, n + 1):
        at[i, "O"] = (at[i, "C"][0], at[i, "C"][1] + 0.78 * b * out[i, "C"])
        at[i, "H"] = (at[i, "N"][0], at[i, "N"][1] + 0.7 * b * out[i, "N"])
    if not show:
        return at
    line = [at[i, a] for i in range(1, n + 1) for a in "NAC"]
    for k, (p, q) in enumerate(zip(line, line[1:])):
        bond(c, p, q, 1, (CUT if k % 3 == 0 else 0, CUT if k % 3 == 2 else 0), "ink", thick)
    for i, name in enumerate(names, 1):
        bond(c, at[i, "C"], at[i, "O"], 2, (0, CUT), "ink", 1.0)
        write(c, at[i, "O"], "O")
        if i == 1 and ends:
            write(c, at[i, "N"], "NH3+", not left)
        else:
            write(c, at[i, "N"], "N")
            bond(c, at[i, "N"], at[i, "H"], 1, (CUT, CUT), "ink", 1.0)
            write(c, at[i, "H"], "H")
        if name:
            amino(c, name, *at[i, "A"], b=side, turn=0 if out[i, "A"] > 0 else 180, flip=i in flips, common=False, colour=colour)
        elif dots:
            c.circle(at[i, "A"], 0.075, n=24, fill="ink", color=None)
    if ends:
        q = (at[n, "C"][0] + s * dx, at[n, "C"][1] - out[n, "C"] * dy)
        bond(c, at[n, "C"], q, 1, (0, CUT), "ink", 1.0)
        write(c, q, "O-", left)
        at[n, "OXT"] = q
    return at


def build(pairs):
    """The atoms of a chain of flat links with ideal lengths and angles, one residue for each pair (φ, ψ): {residue: {atom: place}}, with N, CA, C, O, H, CB.
    The H of the first residue is missing."""
    t = math.radians(110.0)
    at = {1: {"N": np.zeros(3), "CA": np.array([1.4734, 0, 0])}}
    at[1]["C"] = at[1]["CA"] + 1.5216 * np.array([-math.cos(t), math.sin(t), 0])
    for i, (_, psi) in enumerate(pairs, 1):
        a = at[i]
        nxt = place(a["N"], a["CA"], a["C"], 1.3192, 116.8, psi)
        a["O"] = place(a["N"], a["CA"], a["C"], 1.245, 119.7, psi + 180)
        p, q = a["N"] - a["CA"], a["C"] - a["CA"]
        p, q = p / np.linalg.norm(p), q / np.linalg.norm(q)
        b, s = -(p + q) / np.linalg.norm(p + q), np.cross(p, q) / np.linalg.norm(np.cross(p, q))
        a["CB"] = a["CA"] + 1.53 * (b * math.cos(math.radians(54.75)) + s * math.sin(math.radians(54.75)))
        if i < len(pairs):
            ca = place(a["CA"], a["C"], nxt, 1.4734, 121.4, 180)
            at[i + 1] = {"N": nxt, "CA": ca, "H": place(a["CA"], a["C"], nxt, 1.01, 119.3, 0), "C": place(a["C"], nxt, ca, 1.5216, 110.0, pairs[i][0])}
    return at


def dots(c, p, q, colour="ink", r=0.035, step=0.13, start=0.0):
    """A hydrogen bond: a row of round dots from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = np.linalg.norm(q - p)
    n = max(2, round((d - 2 * start) / step))
    for k in range(n + 1):
        c.circle(p + (q - p) * (start + (d - 2 * start) * k / n) / d, r, n=12, fill=colour, color=None)


def arc(p, q, high, n=40):
    """The points of half an ellipse from p to q, high above (or, when negative, below) the line."""
    return [((p[0] + q[0]) / 2 - (q[0] - p[0]) / 2 * math.cos(math.pi * k / n), p[1] + high * math.sin(math.pi * k / n)) for k in range(n + 1)]


def dotted(c, points, colour="ink", r=0.035, step=0.13):
    """A row of round dots along a line of points."""
    p = np.asarray(points, float)
    far = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
    for s in np.linspace(0, far[-1], max(2, round(far[-1] / step)) + 1):
        c.circle((np.interp(s, far, p[:, 0]), np.interp(s, far, p[:, 1])), r, n=12, fill=colour, color=None)


def ladder(c, n, x, y, step=1.05, bonds=(), sides=False, open_ends=False, r=0.27, high=1.5, letters=True):
    """A helix laid out flat: n residues on a line, each with its N-H (left) and its C=O (right) upwards and, for sides, a side chain R downwards. bonds are
    pairs (residue of the O, residue of the N-H). Gives the places (residue, "H" or "O" or "R")."""
    at, d = {}, 0.24 * step
    c.segment((x - 0.45 * step, y), (x + (n - 0.55) * step, y), color="ink", width=1.8)
    for i in range(1, n + 1):
        u = x + (i - 1) * step
        at[i, "H"], at[i, "O"], at[i, "R"] = (u - d, y + 0.72), (u + d, y + 0.72), (u, y - 0.85)
        for a in "HO":
            c.segment((at[i, a][0], y), (at[i, a][0], y + 0.6), color="ink", width=1.0)
            if a == "O":
                c.segment((at[i, a][0] + 0.07, y + 0.1), (at[i, a][0] + 0.07, y + 0.6), color="ink", width=1.0)
        if sides:
            c.segment((u, y), at[i, "R"], color="muted", width=1.0)
    for o, h in bonds:
        dotted(c, [(a, b) for a, b in arc((at[o, "O"][0], y + 0.95), (at[h, "H"][0], y + 0.95), high)])
    held = {(o, "O") for o, _ in bonds} | {(h, "H") for _, h in bonds}
    for (i, a), p in at.items():
        if a == "R":
            if sides:
                c.circle(p, 0.19, n=36, fill="#E5E7EB", color="muted", width=0.8)
                c.label(p, r"\mathrm{R}", pos="center", size="footnotesize")
            continue
        if open_ends and (i, a) not in held:
            c.circle(p, 0.24, n=36, fill="#FEF08A", color=None)
        c.label(p, rf"\mathrm{{{a}}}", pos="center", color=RED if a == "O" else "ink")
    for i in range(1, n + 1):
        u = x + (i - 1) * step
        c.circle((u, y), r, n=48, fill=tint(HELIX, 0.82), color=HELIX, width=1.0)
        c.text((u, y), str(i))
    return at


# ---------------------------------------------------------------------------------------------------------------- in space
def turned(points, turn=0.0, tilt=0.0):
    """Places seen by the reader: x to the right, y up, z towards the eye."""
    a, b, p = math.radians(turn), math.radians(tilt), np.asarray(points, float)
    u = p[..., 0] * math.cos(a) + p[..., 2] * math.sin(a)
    w = p[..., 2] * math.cos(a) - p[..., 0] * math.sin(a)
    return np.stack([u, p[..., 1] * math.cos(b) - w * math.sin(b), p[..., 1] * math.sin(b) + w * math.cos(b)], axis=-1)


def upright(points, axis, front=None):
    """Turns and moves places so that the axis points up and the middle is at zero. front is a direction that comes to the eye."""
    p = np.asarray(points, float)
    y = np.asarray(axis, float) / np.linalg.norm(axis)
    f = np.array([0.0, 0.0, 1.0]) if front is None else np.asarray(front, float)
    z = f - (f @ y) * y
    z /= np.linalg.norm(z)
    return p @ np.stack([np.cross(y, z), y, z], axis=1)


def spline(points, n=8):
    """A smooth line through the points (Catmull and Rom), n steps for each part."""
    p = np.asarray(points, float)
    q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for k in range(1, len(q) - 2):
        for t in np.arange(n) / n:
            out.append(0.5 * (2 * q[k] + (q[k + 1] - q[k - 1]) * t + (2 * q[k - 1] - 5 * q[k] + 4 * q[k + 1] - q[k + 2]) * t ** 2
                              + (3 * q[k] - q[k - 1] - 3 * q[k + 1] + q[k + 2]) * t ** 3))
    return np.array([*out, p[-1]])


def ribbon(c, ca, o, x, y, turn=0.0, tilt=0.0, scale=0.5, wide=1.6, colour=HELIX, n=8, draw=True):
    """A flat band through the α carbons ca. Its flat side follows the C=O (o are the oxygens). Gives the pieces as (depth, points, shade) when draw is
    False, so that atoms can be drawn between them."""
    ca, o = np.asarray(ca, float), np.asarray(o, float)
    d = [o[k] - ca[k] for k in range(len(ca))]
    for k in range(1, len(d)):
        if d[k] @ d[k - 1] < 0:
            d[k] = -d[k]
    line, side = spline(ca, n), spline(np.array(d), n)
    go = np.gradient(line, axis=0)
    side = side - np.sum(side * go, axis=1, keepdims=True) / np.sum(go * go, axis=1, keepdims=True) * go
    side /= np.linalg.norm(side, axis=1, keepdims=True)
    p, q = turned(line - wide / 2 * side, turn, tilt), turned(line + wide / 2 * side, turn, tilt)
    pieces = []
    for k in range(len(p) - 1):
        four = np.array([p[k], p[k + 1], q[k + 1], q[k]])
        m = np.cross(four[1] - four[0], four[3] - four[0])
        light = abs(m[2]) / (np.linalg.norm(m) or 1)
        pieces.append((four[:, 2].mean(), [(x + scale * a, y + scale * b) for a, b, _ in four], 0.62 - 0.45 * (1 - light) if m[2] > 0 else 0.8 - 0.35 * (1 - light)))
    if draw:
        for _, four, k in sorted(pieces, key=lambda t: t[0]):
            c.polygon(four, fill=tint(colour, k), color=tint(colour, k), width=0.3)
            c.segment(four[0], four[1], color=colour, width=0.7)
            c.segment(four[2], four[3], color=colour, width=0.7)
    return pieces


__all__ = ["BONDS", "HELIX", "LIMITS", "OPEN", "OUTER", "RED", "STRAND", "USUAL", "_go", "allowed", "angles", "arc", "area", "backbone", "build", "bumps", "dihedral", "dots", "dotted", "element", "ladder", "loops",
           "paper", "place", "ramachandran", "ribbon", "spline", "star5", "turned", "two_links", "upright"]
