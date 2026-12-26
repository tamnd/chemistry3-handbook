"""Shared by the figures of O2, Chapter 14 "Peptides and Acyl Transfer in Life": a chain of units, the pocket of an enzyme, frames of a mechanism with
letters for general groups, balls and sticks from true places, and small things from the table of the first page.

    d, at = chain(c, "RGA", 1.0, 2.0)                        # three units; at(23) is the carbon atom of the C=O of the second one
    d, at = frame(c, M, 2, 3.0, 2.0, names={1: "R"})         # state 2 of a record of mechanisms/, with its arrows

All places are in centimetres. The numbers in a chain: 10 k + 1 is the nitrogen atom of unit k (from 1), + 2 the carbon atom with the side chain, + 3 the carbon
atom of the C=O, + 4 its oxygen atom, + 5 the first atom of the side chain. The colours: the acyl carbon atom is teal, the partner that comes is blue, and the
group that goes is brown.
"""

import csv
import math
import os

import numpy as np
from _o2 import CENTRE, IN, OUT, RICH, RIGHT, STRUT, TRAFFIC, WRONG, bent, cross, hook, move, page, tint, word

from chb import mechanism as mech
from chb import molecule as mole
from chb.figlib import models, molecules
from chb.figlib.tikz import FILL, MARK, Canvas

R3 = math.sqrt(3) / 2
ENZYME, NOTE, WALL = "#7C3AED", "#A16207", "#4D7C0F"               # the body of an enzyme, the marks of a reader, the wall of a bacterium
BALL = {"C": "#4B5563", "N": "#1D4ED8", "O": "#B91C1C", "H": "#9CA3AF", "S": "#A16207"}


def table(folder, name):
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "O2", folder, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------------------- words and frames
def words(c, x, y, text, colour="ink", pos="center", **kw):
    text = text.replace(" %", r"\,\%")
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def lines(c, x, y, rows, colour="ink", pos="center", leading=0.42):
    """Words on more than one line, with their middle at the height y."""
    for k, t in enumerate(rows):
        words(c, x, y + leading * ((len(rows) - 1) / 2 - k), t, colour, pos)


def panel(c, x0, y0, x1, y1, colour="muted", k=0.94, width=0.8, r=0.12, dash="solid"):
    c.rounded_rect(x0, y0, x1, y1, r, fill=tint(colour, k), color=colour, width=width, layer=FILL, dash=dash)


def tag(c, x, y, letter, colour="ink", r=0.24):
    """A letter or a number in a small circle, for the parts of a question."""
    c.circle((x, y), r, color=colour, fill="white", width=0.9)
    c.text((x, y), r"\textbf{" + letter + "}", color=colour)


def way(c, x, y, length=0.9, colour="ink", above="", below="", width=0.9, dash="solid"):
    """The arrow of a reaction with its left end at x, and words over and under it."""
    c.path([(x, y), (x + length, y)], color=colour, width=width, arrow="->", dash=dash)
    if above:
        words(c, x + length / 2, y + 0.32, above, colour)
    if below:
        words(c, x + length / 2, y - 0.32, below, colour)


def goes(c, p, q, colour="ink", width=1.0, dash="solid"):
    """A straight arrow from p to q."""
    c.path([tuple(p), tuple(q)], color=colour, width=width, arrow="->", dash=dash)


def mark(c, p, colour, r=0.27, k=0.8):
    """A light spot behind an atom, in the colour of its part."""
    c.circle(p, r, n=48, fill=tint(colour, k), color=None, layer=FILL)


def ring(c, p, colour="accent", r=0.27, width=1.1, dash="solid"):
    c.circle(p, r, color=colour, width=width, dash=dash, n=60)


def more(c, p, side, n=3, gap=0.12):
    """The dots that say "the chain goes on", from p to the left (-1) or to the right (1)."""
    for k in range(n):
        c.circle((p[0] + side * gap * (k + 1.2), p[1]), 0.032, n=12, fill="ink", color=None, layer=MARK)


# ------------------------------------------------------------------------------- molecules
def step(name):
    return molecules.mechanism(f"mechanisms/{name}.yaml")


def shape(c, name, x, y, **kw):
    """The skeletal formula of a record with its middle at (x, y)."""
    mol = molecules.structure(f"structures/{name}.yaml")
    b = molecules.skeletal(Canvas(), mol, **kw).box
    return molecules.skeletal(c, mol, at=(x - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2), **kw)


def _general(c, mol, index, xy, at, names, colours, pairs, arrows, bond, letters, h, ink, own=None):
    c.fixed = 1.0
    mol.xy = [xy[a.map] for a in mol.atoms]
    d = molecules.Drawn(mol, [np.asarray(at, float) + bond * np.asarray(p, float) for p in mol.xy])
    dotted = {index[n] for n in pairs if n in index}
    toward = {}
    for s, e in arrows:
        if len(s) == 1:
            i, goal = index[s[0]], index[next(n for n in e if n != s[0])]
            v = np.subtract(mol.xy[goal], mol.xy[i])
            if mol._bond(i, goal):
                used = [molecules._angle(np.subtract(mol.xy[j], mol.xy[i])) for j in mol._near(i)]
                v = molecules._turn(max((molecules._angle(v) + 75, molecules._angle(v) - 75), key=lambda t: (min(molecules._apart(t, u) for u in used), t)))
            toward[i] = molecules._angle(v)
    for i, a in enumerate(mol.atoms):
        n = a.map
        if n in names:                              # R, X, or a group such as OR
            if names[n]:
                t, w = molecules._symbol(names[n].rstrip("'"))
                t += "'" * names[n].count("'")
                left = n in h and h[n] == "left" or n not in h and xy[n][0] < -0.1
                first = names[n].rstrip("'")[-1:] if left else names[n][:1]
                shift = (w - molecules._symbol(first)[1]) / 2 * (-1 if left else 1)          # the bond goes to the letter beside it
                d.boxes[i] = [molecules._write(c, d.at[i] + (shift, 0), t, w, colours.get(n, "ink"))]
        elif a.symbol != "C" or n in letters or a.charge:
            side = h.get(n) or molecules._side(mol, i, i in dotted)
            d.boxes[i] = molecules._letters(c, d.at[i], a.symbol, a.h, side, colours.get(n, ink))
    molecules._bonds(c, d, bond, set(), "lines")
    molecules._electrons(c, d, dotted, toward, ink)
    drawn = []
    for s, e in arrows:
        if own and (tuple(s), tuple(e)) in own:                # the four points of a curve, for an arrow with its own way
            pts = molecules._bezier(*(np.asarray(p, float) for p in own[tuple(s), tuple(e)](lambda n: d.at[index[n]])))
            molecules._tipped(c, pts, "accent")
            drawn.append(pts)
            continue
        molecules.push(c, d, mech.Arrow(tuple(s), tuple(e)), index, others=drawn)
    return d


def general(c, smiles, xy, x, y, names=None, colours=None, pairs=(), arrows=(), bond=0.75, letters=(), h=None, ink=None, anchor=None):
    """A drawing from a SMILES string with atom maps, with its left side at x and its middle at y; with anchor, the atom of that number has its place at (x, y).
    names are the letters that stand in the place of an atom ({1: "R"}; "" is an open end). Gives the drawing and the function at(n)."""
    mol = mole.read(smiles)
    index = {a.map: i for i, a in enumerate(mol.atoms)}
    say = (names or {}, colours or {}, pairs, arrows, bond, letters, h or {}, ink)
    if anchor is None:
        b = _general(Canvas(), mol, index, xy, (0, 0), *say).box
        p = (x - b[0], y - (b[1] + b[3]) / 2)
    else:
        p = (x - bond * xy[anchor][0], y - bond * xy[anchor][1])
    d = _general(c, mol, index, xy, p, *say)
    return d, lambda n: d.at[index[n]]


def frame(c, record, k, x, y, anchor=6, arrows=True, **kw):
    """The state k of a mechanism, drawn with letters for general groups. The atom anchor has its place at (x, y). own is a map from the two ends of an arrow to
    a function that gives the four points of its curve."""
    s = record.states[k - 1]
    xy = {n: s.mol.xy[i] for n, i in s.index.items()}
    p = (x - kw["bond"] * xy[anchor][0], y - kw["bond"] * xy[anchor][1])
    say = [kw.get("names") or {}, kw.get("colours") or {}, kw.get("pairs") or (), [(a.start, a.end) for a in s.arrows] if arrows else (), kw["bond"],
           kw.get("letters") or (), kw.get("h") or {}, kw.get("ink"), kw.get("own")]
    d = _general(c, s.mol, s.index, xy, p, *say)
    return d, lambda n: d.at[s.index[n]]


# the side chains: SMILES of the branch, and its places as steps from the first atom (outwards is +y). {a}, {b} ... are the numbers of the atoms
SIDE = {"G": ("", []), "R": ("([CH3:{a}])", [(0, 1)]), "A": ("([CH3:{a}])", [(0, 1)]), "S": ("([CH2:{a}][OH:{b}])", [(0, 1), (R3, 1.5)]),
        "K": ("([CH3:{a}])", [(0, 1)])}


def chain(c, units, x, y, bond=0.75, left="open", right="open", high=True, names=None, colours=None, anchor=None, **kw):
    """A stretched chain. units is a row of letters of SIDE: G, A and S are units, and R is any side chain. left and right are the ends: "open" (dots),
    "tie" (a free bond, for a coat or a bead), "NH3" or "NH2" on the left, "O-", "OH" or "X" on the right. high is the height of the first nitrogen atom. Gives the drawing and at(n)."""
    names, colours = dict(names or {}), dict(colours or {})
    n = 3 * len(units)
    up = [(k % 2 == 0) == high for k in range(-1, n + 1)]           # the atom k of the row stands high

    def spot(k):
        return k * R3, 0.0 if up[k + 1] else -0.5

    smiles, xy = "", {}
    if left in ("open", "tie"):
        smiles, xy[1], names[1] = "[CH3:1]", spot(-1), ""
    for k, t in enumerate(units):
        m = 10 * (k + 1)
        smiles += f"[NH:{m + 1}]" if k or left in ("open", "tie") else {"NH3": f"[NH3+:{m + 1}]", "NH2": f"[NH2:{m + 1}]"}[left]
        branch, places = SIDE[t]
        smiles += f"[CH{2 if t == 'G' else ''}:{m + 2}]" + branch.format(a=m + 5, b=m + 6)
        smiles += f"[C:{m + 3}](=[O:{m + 4}])"
        for j in range(3):
            xy[m + 1 + j] = spot(3 * k + j)
        s = 1 if up[3 * k + 2] else -1
        for j, (dx, dy) in enumerate(places):
            xy[m + 5 + j] = (spot(3 * k + 1)[0] + dx, spot(3 * k + 1)[1] + s * dy)
        if t in "RK":
            names.setdefault(m + 5, "R")
        s = 1 if up[3 * k + 3] else -1
        xy[m + 4] = (spot(3 * k + 2)[0], spot(3 * k + 2)[1] + s)
    end = 10 * (len(units) + 1) + 1
    smiles += {"O-": f"[O-:{end}]", "OH": f"[OH:{end}]"}.get(right, f"[CH3:{end}]")
    xy[end] = spot(n)
    if right in ("open", "tie"):
        names[end] = ""
    if right == "X":
        names[end] = "X"
    d, at = general(c, smiles, xy, x, y, names=names, colours=colours, bond=bond, anchor=anchor, **kw)
    if left == "open":
        more(c, at(1), -1)
    if right == "open":
        more(c, at(end), 1)
    return d, at


def coat(c, p, side, letter, colour=NOTE, wide=1.2, high=0.5):
    """A coat on an end of a chain: a box with its name, from the point p to the left (-1) or to the right (1)."""
    x0 = p[0] if side > 0 else p[0] - wide
    c.rounded_rect(x0, p[1] - high / 2, x0 + wide, p[1] + high / 2, 0.16, fill=tint(colour, 0.75), color=colour, width=1.0)
    words(c, x0 + wide / 2, p[1], "coat " + letter)


def link(c, at, k, colour="accent", r=0.3, tone=0.8):
    """A band behind the bond between the C=O of unit k and the nitrogen atom of the next one."""
    p, q = at(10 * k + 3), at(10 * k + 11)
    u = (q - p) / np.linalg.norm(q - p)
    v = np.array([-u[1], u[0]]) * r
    t = np.linspace(-math.pi / 2, math.pi / 2, 14)
    c.polygon([q + math.cos(a) * r * u + math.sin(a) * v for a in t] + [p - math.cos(a) * r * u - math.sin(a) * v for a in t], fill=tint(colour, tone), color=None, layer=FILL)


# ------------------------------------------------------------------------------- the enzyme
def smooth(p, n=10):
    """A smooth curve through the points p (Catmull and Rom)."""
    p = np.asarray(p, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    t = np.linspace(0, 1, n, endpoint=False)[:, None]
    out = [0.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t ** 2 + (3 * b - a - 3 * d + e) * t ** 3) for a, b, d, e in zip(p, p[1:], p[2:], p[3:], strict=False)]
    return np.vstack([*out, p[-2:-1]])


def body(c, points, colour=ENZYME, k=0.86, width=1.1):
    """The body of an enzyme: a smooth closed form through the points."""
    p = [np.asarray(q, float) for q in points]
    q = smooth([p[-1], *p, p[0], p[1]], 12)[12:-12]
    c.polygon(q, fill=tint(colour, k), color=colour, width=width, layer=FILL)


def floor(c, x0, x1, y, deep=0.75, colour=ENZYME, k=0.86, name="", wave=0.07):
    """The bottom of a pocket: a strip with a soft upper edge from x0 to x1 at the height y."""
    x = np.linspace(x0, x1, 60)
    top = np.stack([x, y + wave * np.sin(2 * math.pi * (x - x0) / (x1 - x0) * 1.5)], axis=1)
    c.polygon([*top, (x1, y - deep), (x0, y - deep)], fill=tint(colour, k), color=None, layer=FILL)
    c.path(top, color=colour, width=1.2)
    if name:
        words(c, (x0 + x1) / 2, y - deep / 2 - 0.05, name, colour)


SERINE = {6: (0, 0), 7: (-R3, -0.5), 8: (R3, -0.5)}
HOLD = {2: (0, 1), 3: (R3, 1.5), 1: (-R3, 1.5)}                       # the acyl group on the oxygen atom of the serine


def serine(c, x, y, bond=0.75, acyl=None, colours=None, names=None, foot=True):
    """The side chain of a serine with its oxygen atom at (x, y), and with foot a line down into the enzyme. acyl is None for a free OH group, or the letters of
    the group behind the C=O (R, CH3)."""
    if acyl is None:
        d, at = general(c, "[CH3:7][OH:6]", SERINE, x, y, names={7: ""} | (names or {}), bond=bond, anchor=6, colours=colours or {}, h={6: "right"})
    else:
        d, at = general(c, "[CH3:7][O:6][C:2](=[O:3])[CH3:1]", SERINE | HOLD, x, y, names={7: "", 1: acyl} | (names or {}), bond=bond, anchor=6,
                        colours=colours or {}, h={1: "left"})
    if foot:
        c.path([at(7), at(7) + (0, -0.55 * bond)], color="ink", width=1.1)
    return d, at


def atom(a, b, c, r, angle, turn):
    """The atom behind a, b and c, with its distance to c, the angle at c and the turn round the bond from b to c."""
    angle, turn = math.radians(angle), math.radians(turn)
    u = (c - b) / np.linalg.norm(c - b)
    n = np.cross(b - a, u)
    n /= np.linalg.norm(n)
    return c + r * (-math.cos(angle) * u + math.sin(angle) * (math.cos(turn) * np.cross(n, u) + math.sin(turn) * n))


def plates(phi, psi):
    """The places in units of 100 pm. The lengths and angles are the means of the insulin file (data/O2/serines-at-work); those of the H atoms and of the side
    chain are common values."""
    h, g = math.radians(111.4 / 2), math.radians(109.5 / 2)
    p = {"CA": np.zeros(3), "N": 1.458 * np.array([-math.sin(h), -math.cos(h), 0]), "C": 1.524 * np.array([math.sin(h), -math.cos(h), 0]),
         "CB": 1.53 * np.array([0, math.cos(g), math.sin(g)])}
    p["C0"] = atom(p["C"], p["CA"], p["N"], 1.328, 121.1, phi)
    p["O0"] = atom(p["CA"], p["N"], p["C0"], 1.231, 122.8, 0)
    p["CA0"] = atom(p["CA"], p["N"], p["C0"], 1.524, 116.5, 180)
    p["H"] = atom(p["C"], p["CA"], p["N"], 1.01, 119.4, phi + 180)
    p["N2"] = atom(p["N"], p["CA"], p["C"], 1.328, 116.5, psi)
    p["O"] = atom(p["N"], p["CA"], p["C"], 1.231, 120.8, psi + 180)
    p["CA2"] = atom(p["CA"], p["C"], p["N2"], 1.458, 121.1, 180)
    p["H2"] = atom(p["CA"], p["C"], p["N2"], 1.01, 119.4, 0)
    return p

# ------------------------------------------------------------------------------- penicillin
PENAM = {1: (1.951, 1.309), 2: (1, 1), 3: (0, 1), 4: (0, 0), 5: (-0.707, -0.707), 6: (1, 0), 7: (1.951, -0.309), 8: (2.539, 0.5), 9: (3.348, 1.088), 10: (3.348, -0.088),
         11: (2.26, -1.26), 14: (-0.707, 1.707), 15: (-1.673, 1.448), 16: (-1.932, 0.482), 17: (-2.38, 2.155)}
OPEN = PENAM | {3: (0.05, 1.309), 4: (-0.42, 0.427), 5: (-1.38, 0.2), 14: (-0.75, 1.9), 20: (-0.2, -0.55), 21: (-1.07, -1.05)}


def penicillin(c, x, y, bond=0.6, end="RCONH", opened="", colours=None, names=None, anchor=4, acid="COOH"):
    """The core of penicillin with the carbon atom of its bent amide (the atom 4) at (x, y). end is the group on the left, or "" for the amide drawn in full with
    R. opened is "" for the ring of four, "serine" for the acyl group on a serine, and "water" for the ring opened by water. The amine half is the atom 6."""
    long = "[NH:14][C:15](=[O:16])[CH3:17]" if not end else "[CH3:14]"
    say = {17: "R"} if not end else {14: end}
    xy = PENAM
    if opened:
        xy = OPEN | ({} if end else {15: (-1.7, 1.6), 16: (-1.95, 0.65), 17: (-2.4, 2.3)})
        smiles = f"[CH3:9][C:8]1([CH3:10])[S:1][CH:2]([CH:3]({long})[C:4](=[O:5])[{'O' if opened == 'serine' else 'OH'}:20]" + ("[CH3:21]" if opened == "serine" else "")
        smiles += ")[NH:6][CH:7]1[CH3:11]"
        say |= {21: ""}
    else:
        smiles = f"[CH3:9][C:8]1([CH3:10])[S:1][CH:2]2[CH:3]({long})[C:4](=[O:5])[N:6]2[CH:7]1[CH3:11]"
    return general(c, smiles, xy, x, y, names=say | {11: acid} | (names or {}), colours={6: OUT} | (colours or {}), bond=bond, anchor=anchor)


# ------------------------------------------------------------------------------- balls and sticks
def balls(c, places, bonds, x, y, s, turn, tilt, letters=(), near=(), colours=None, size=0.17, stick=1.5, double=()):
    """Balls and sticks from places in space (a map of name to (element, xyz) in units of 100 pm). s is the length of 100 pm in centimetres. The middle of the
    atoms near (or of all) stands at (x, y). Gives the places on the page and the depth of each atom."""
    mid = np.mean([places[k][1] for k in (near or places)], axis=0)
    seen = {k: models.view(p - mid, turn, tilt) for k, (_, p) in places.items()}
    at = {k: np.array([x, y]) + s * v[:2] for k, v in seen.items()}
    parts = []
    for a, b in bonds:
        def draw(a=a, b=b):
            u = (at[b] - at[a]) / max(np.linalg.norm(at[b] - at[a]), 1e-9)
            v = np.array([-u[1], u[0]]) * 0.05
            p, q = at[a] + 0.8 * size * u, at[b] - 0.8 * size * u                  # a stick ends at the ball, so that a letter in it stays free
            if (q - p) @ u <= 0:
                return
            for side in ((-1, 1) if (a, b) in double else (0,)):
                c.path([p + side * v, q + side * v], color="ink", width=stick if side == 0 else 1.1, layer=MARK)
        parts.append(((seen[a][2] + seen[b][2]) / 2, draw))
    for k, (e, _) in places.items():
        def ball(k=k, e=e):
            ink = (colours or {}).get(k, BALL[e])
            r = size * (0.62 if e == "H" else 1.0)
            c.circle(at[k], r, n=48, fill=tint(ink, 0.35 if e != "H" else 0.75), color=ink, width=0.8, layer=MARK)
            if k in letters:
                c.circle(at[k], r, n=48, fill=tint(ink, 0.8), color=ink, width=0.9, layer=MARK)
        parts.append((seen[k][2] + 0.01, ball))
    for _, draw in sorted(parts, key=lambda q: q[0]):
        draw()
    return at, {k: v[2] for k, v in seen.items()}


# ------------------------------------------------------------------------------- things
def tablet(c, x, y, r=0.7, colour="#64748B"):
    """A round tablet with a line across, seen a little from above."""
    t = np.linspace(0, 2 * math.pi, 70)
    top = np.stack([x + r * np.cos(t), y + 0.55 * r * np.sin(t)], axis=1)
    c.polygon(top - (0, 0.28 * r), fill=tint(colour, 0.7), color=colour, width=1.0)
    c.polygon(top, fill="white", color=colour, width=1.0)
    c.path([(x - 0.66 * r, y - 0.38 * r), (x + 0.66 * r, y + 0.38 * r)], color=colour, width=1.0)


def mould(c, x, y, r=0.85, colour="#4D7C0F"):
    """A dish from above: a mould on one side, spots of bacteria on the other side, and a clear ring between them."""
    c.circle((x, y), r, color="muted", width=1.2, fill=tint("#A16207", 0.88), n=90)
    c.circle((x, y), 0.93 * r, color="muted", width=0.5, n=90)
    q = np.array([x - 0.38 * r, y + 0.12 * r])
    t = np.linspace(0, 2 * math.pi, 90)
    rr = 0.27 * r * (1 + 0.1 * np.sin(9 * t))
    c.polygon(np.stack([q[0] + rr * np.cos(t), q[1] + rr * np.sin(t)], axis=1), color=colour, width=0.9, fill=tint(colour, 0.45))
    c.circle(q, 0.13 * r, color=None, fill=tint(colour, 0.15))
    for i in range(-6, 7):
        for j in range(-6, 7):
            p = np.array([x + 0.17 * r * (i + 0.5 * (j % 2)), y + 0.15 * r * j])
            if np.linalg.norm(p - (x, y)) < 0.84 * r and np.linalg.norm(p - q) > 0.62 * r:
                c.circle(p, 0.045 * r, n=16, color=None, fill="#A16207")


def dinner(c, x, y, r=1.0):
    """A plate with beans and rice, a little from above."""
    t = np.linspace(0, 2 * math.pi, 70)
    for k, f in ((1.0, tint("muted", 0.86)), (0.76, "white")):
        c.polygon(np.stack([x + k * r * np.cos(t), y + 0.45 * k * r * np.sin(t)], axis=1), color="muted", width=1.0, fill=f)
    for i, (a, b) in enumerate(((-0.52, 0.02), (-0.3, 0.16), (-0.28, -0.08), (-0.08, 0.04), (-0.42, -0.14), (-0.1, 0.22), (-0.12, -0.2))):
        w = math.radians(25 * (-1) ** i + 14 * i)
        u, v = np.array([math.cos(w), math.sin(w)]), np.array([-math.sin(w), math.cos(w)])
        s = np.linspace(0, 2 * math.pi, 30)
        p = np.array([x + a * r, y + b * r]) + 0.13 * r * np.cos(s)[:, None] * u + (0.075 * r * np.sin(s) - 0.03 * r * np.cos(s) ** 2)[:, None] * v
        c.polygon(p, color="#7F1D1D", width=0.8, fill=tint("#7F1D1D", 0.35))
    for i in range(16):
        a, b = 0.12 + 0.13 * (i % 4) + 0.05 * (i // 4 % 2), 0.2 - 0.12 * (i // 4)
        w = math.radians(35 * i)
        u = 0.05 * r * np.array([math.cos(w), 0.7 * math.sin(w)])
        p = np.array([x + a * r, y + b * r])
        c.path([p - u, p + u], color="#A16207", width=2.0)
        c.path([p - u, p + u], color="white", width=1.2)


def sheet(c, x, y, w=1.6, h=2.0, colour="ink"):
    """A sheet of paper with its lower left corner at (x, y)."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h - 0.3), (x + w - 0.3, y + h), (x, y + h)], fill="white", color=colour, width=0.9)
    c.path([(x + w - 0.3, y + h), (x + w - 0.3, y + h - 0.3), (x + w, y + h - 0.3)], color=colour, width=0.7)


def drop(c, x, y, s=0.3, colour=IN, k=0.6):
    """A drop of water with its round part at (x, y)."""
    t = np.linspace(math.radians(-215), math.radians(35), 40)
    c.polygon(np.vstack([np.stack([x + s * np.cos(t), y + s * np.sin(t)], axis=1), [(x, y + 2.0 * s)]]), color=colour, width=1.0, fill=tint(colour, k))


def unit(c, x, y, letter, colour="muted", r=0.2, k=0.86, width=0.8):
    """One unit of a chain as a circle with its letter."""
    c.circle((x, y), r, n=48, color=colour, fill=tint(colour, k), width=width)
    words(c, x, y, letter)


def axes(c, x0, y0, x1, y1):
    c.path([(x0, y0), (x1, y0)], color="ink", width=1.0, arrow="->")
    c.path([(x0, y0), (x0, y1)], color="ink", width=1.0, arrow="->")


__all__ = ["BALL", "CENTRE", "ENZYME", "FILL", "HOLD", "IN", "MARK", "NOTE", "OUT", "R3", "RICH", "RIGHT", "SERINE", "TRAFFIC", "WALL", "WRONG", "axes", "balls",
           "bent", "body", "chain", "coat", "cross", "dinner", "drop", "floor", "frame", "general", "goes", "hook", "link", "lines", "mark", "math", "models", "molecules",
           "more", "mould", "move", "np", "page", "panel", "penicillin", "plates", "ring", "serine", "shape", "sheet", "smooth", "step", "table", "tablet", "tag", "tint", "unit", "way", "word", "words"]
