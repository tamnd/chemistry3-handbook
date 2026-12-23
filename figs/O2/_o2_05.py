"""Shared by the figures of O2, Chapter 5 "Substitution at the Acyl Group": words, frames, and drawings with letters for a
general group. A record in structures/ or mechanisms/ holds one real molecule. Many pictures here speak of a class, with R for any chain, or of
a chain with open ends. Such a drawing starts from a SMILES string with atom maps, in which a CH3 stands for each R:

    d, at = general(c, "[CH3:1][C:2](=[O:3])[O:4][CH3:5]", FLAT, 1.0, 2.0, names={1: "R", 5: "R"})
"""

import math

import numpy as np
from _o2 import CENTRE, IN, OUT, POOR, RICH, RIGHT, STRUT, TRAFFIC, WRONG, bent, both, corner, cross, hook, move, page, put, state, tint, word
from _o2_numbers import HYDROLYSIS, PKA, YEAR, half_life, share

from chb import mechanism as mech
from chb import molecule as mole
from chb.figlib import molecules
from chb.figlib.tikz import FILL, MARK, PT, Canvas

R3 = math.sqrt(3) / 2
FLAT = {1: (-R3, -0.5), 2: (0, 0), 3: (0, 1), 4: (R3, -0.5), 5: (2 * R3, 0)}          # R, the carbon of C=O, its oxygen, the neighbour, its group
CROSS = {1: (-1, 0), 2: (0, 0), 3: (0, 1), 4: (1, 0), 5: (1.5, 0.866), 6: (0, -1), 7: (0.866, -1.5)}     # the middle: the partner stands below
HEAVY = "#111827"                                                                      # the dot of heavy oxygen


def step(name):
    return molecules.mechanism(f"mechanisms/{name}.yaml")


def record(name):
    return molecules.structure(f"structures/{name}.yaml")


def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def lines(c, x, y, rows, colour="ink", pos="center", leading=0.42):
    """Words on more than one line, with their middle at the height y."""
    for k, t in enumerate(rows):
        words(c, x, y + leading * ((len(rows) - 1) / 2 - k), t, colour, pos)


def panel(c, x0, y0, x1, y1, colour="muted", k=0.94, width=0.8, r=0.12, dash="solid"):
    c.rounded_rect(x0, y0, x1, y1, r, fill=tint(colour, k), color=colour, width=width, layer=FILL, dash=dash)


def way(c, x, y, length=0.9, colour="ink", above="", below="", sign="->"):
    """The arrow of a reaction with its left end at x, and words over and under it."""
    if sign == "->":
        c.path([(x, y), (x + length, y)], color=colour, width=0.9, arrow="->")
    else:
        both(c, (x, y), length, colour=colour)
    if above:
        words(c, x + length / 2, y + 0.32, above, colour)
    if below:
        words(c, x + length / 2, y - 0.32, below, colour)
    return x + length


def mark(c, p, colour, r=0.27, k=0.8):
    """A light spot behind an atom, in the colour of its part."""
    c.circle(p, r, n=48, fill=tint(colour, k), color=None, layer=FILL)


def ring(c, p, colour="accent", r=0.27, width=1.1, dash="solid"):
    c.circle(p, r, color=colour, width=width, dash=dash, n=60)


def heavy(c, p, side=(0.27, 0.13), r=0.075):
    """The filled dot of heavy oxygen, beside the letter of its atom."""
    c.circle((p[0] + side[0], p[1] + side[1]), r, n=24, fill=HEAVY, color=None, layer=MARK)


def shape(c, name, x, y, **kw):
    """The skeletal formula of a record with its middle at (x, y)."""
    mol = record(name)
    b = molecules.skeletal(Canvas(), mol, **kw).box
    return molecules.skeletal(c, mol, at=(x - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2), **kw)


def _general(c, smiles, xy, at, names, colours, pairs, arrows, bond, letters, h, ink):
    mol = mole.read(smiles)
    index = {a.map: i for i, a in enumerate(mol.atoms)}
    mol.xy = [xy[a.map] for a in mol.atoms]
    c.fixed = 1.0
    d = molecules.Drawn(mol, [np.asarray(at, float) + bond * np.asarray(p, float) for p in mol.xy])
    dotted = {index[n] for n in pairs}
    toward = {}
    for s, e in arrows:
        if len(s) == 1:
            i, goal = index[s[0]], index[next(n for n in e if n != s[0])]
            v = np.subtract(mol.xy[goal], mol.xy[i])
            if mol._bond(i, goal):
                used = [molecules._angle(np.subtract(mol.xy[j], mol.xy[i])) for j in mol._near(i)]
                v = molecules._turn(max((molecules._angle(v) + 75, molecules._angle(v) - 75),
                                        key=lambda t: (min(molecules._apart(t, u) for u in used), t)))
            toward[i] = molecules._angle(v)
    for i, a in enumerate(mol.atoms):
        n = a.map
        if n in names:                              # R, Z, or a group such as OR
            if names[n]:
                t, w = molecules._symbol(names[n])
                first = names[n][:2] if names[n][:2] == "Cl" else names[n][-1:] if xy[n][0] < -0.1 else names[n][:1]
                shift = (w - molecules._symbol(first)[1]) / 2 * (-1 if xy[n][0] < -0.1 else 1)          # the bond goes to the letter beside it
                d.boxes[i] = [molecules._write(c, d.at[i] + (shift, 0), t, w, colours.get(n, "ink"))]
        elif a.symbol != "C" or n in letters or a.charge:
            side = h.get(n) or molecules._side(mol, i, i in dotted)
            d.boxes[i] = molecules._letters(c, d.at[i], a.symbol, a.h, side, colours.get(n, ink))
    molecules._bonds(c, d, bond, set(), "lines")
    molecules._electrons(c, d, dotted, toward, ink)
    drawn = []
    for s, e in arrows:
        molecules.push(c, d, mech.Arrow(tuple(s), tuple(e)), index, others=drawn)
    return d, index


def general(c, smiles, xy, x, y, names=None, colours=None, pairs=(), arrows=(), bond=0.8, letters=(), h=None, ink=None, anchor=None):
    """A drawing from a SMILES string with atom maps, with its left side at x and its middle at y; with anchor, the atom of that number has its
    place at (x, y). names are the letters that stand in the place of an atom ({1: "R"}; "" is an open end). arrows are pairs such as
    ((6,), (6, 2)): from the lone pair of 6 to a new bond of 6 and 2. Gives the drawing and the function at(n)."""
    say = (names or {}, colours or {}, pairs, arrows, bond, letters, h or {}, ink)
    if anchor is None:
        b = _general(Canvas(), smiles, xy, (0, 0), *say)[0].box
        p = (x - b[0], y - (b[1] + b[3]) / 2)
    else:
        p = (x - bond * xy[anchor][0], y - bond * xy[anchor][1])
    d, index = _general(c, smiles, xy, p, *say)
    return d, lambda n: d.at[index[n]]


# the neighbours at the C=O, as SMILES of the piece behind the carbon atom, their places and their names
TAIL = {
    "acid chloride": "[Cl:4]", "anhydride": "[O:4][C:5](=[O:8])[CH3:9]", "thioester": "[S:4][CH3:5]", "ester": "[O:4][CH3:5]", "acid": "[OH:4]",
    "amide": "[NH2:4]", "carboxylate": "[O-:4]"}
PLACES = FLAT | {8: (2 * R3, 1), 9: (3 * R3, -0.5)}


def acyl(c, kind, x, y, colour=None, **kw):
    """R-C(=O)-Z of a class, with its left side at x and its middle at y (or with anchor). colour is the one of the neighbour."""
    names = {1: "R", 9: "R"} | ({5: "R"} if kind != "anhydride" else {})
    colours = kw.pop("colours", {}) | ({4: colour} if colour else {})
    return general(c, "[CH3:1][C:2](=[O:3])" + TAIL[kind], PLACES, x, y, names=names, colours=colours, **kw)


SHORT = {"acid chloride": "Cl", "anhydride": "OCOR", "thioester": "SR", "ester": "OR"}


def short(c, kind, x, y, colour=None, **kw):
    """R-C(=O)-Z of a class with the neighbour as one group of letters, such as OCOR."""
    names, colours = {1: "R"}, kw.pop("colours", {}) | ({4: colour} if colour else {})
    if kind in SHORT:
        names[4] = SHORT[kind]
        return general(c, "[CH3:1][C:2](=[O:3])[CH3:4]", PLACES, x, y, names=names, colours=colours, **kw)
    return general(c, "[CH3:1][C:2](=[O:3])" + TAIL[kind], PLACES, x, y, names=names, colours=colours, **kw)


def zig(tokens, up=True):
    """The SMILES with atom maps and the places of an open zigzag chain. The tokens are C, O, N (with its H), CO (with =O), CM (with a CH3 branch)
    and P (a benzene ring that is joined at 1 and 4). Gives (smiles, xy, first and last number, list of the numbers of each token)."""
    smiles, xy, groups, n = "", {}, [], 0
    x, y = 0.0, 0.0
    low = not up
    for k, t in enumerate(tokens):
        n += 1
        out = 1 if low is False else -1
        if t == "P":
            r = [n + j for j in range(6)]
            a = -30 if low else 30           # the axis of the ring goes on in the direction of the last bond
            u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
            v = np.array([-u[1], u[0]])
            p = np.array([x, y])
            place = [p, p + 0.5 * u + R3 * v, p + 1.5 * u + R3 * v, p + 2 * u, p + 1.5 * u - R3 * v, p + 0.5 * u - R3 * v]
            for m, q in zip(r, place, strict=True):
                xy[m] = tuple(q)
            smiles += f"[C:{r[0]}]1=[CH:{r[1]}][CH:{r[2]}]=[C:{r[3]}]([CH:{r[4]}]=[CH:{r[5]}]1)"
            groups.append(r)
            n += 5
            x, y = place[3] + u
            continue
        xy[n] = (x, y)
        own = [n]
        end = k in (0, len(tokens) - 1)
        if t == "C":
            smiles += f"[CH3:{n}]" if end else f"[CH2:{n}]"
        elif t == "O":
            smiles += f"[O:{n}]"
        elif t == "N":
            smiles += f"[NH:{n}]"
        elif t in ("CO", "CM"):
            xy[n + 1] = (x, y + out)
            smiles += f"[C:{n}](=[O:{n + 1}])" if t == "CO" else f"[CH:{n}]([CH3:{n + 1}])"
            own.append(n + 1)
            n += 1
        else:
            raise ValueError(t)
        groups.append(own)
        x, y = x + R3, y + (0.5 if low else -0.5)
        low = not low
    return smiles, xy, groups


def dots(c, p, side, n=3, gap=0.13):
    """The dots that say "the chain goes on", from p to the left (-1) or to the right (1)."""
    for k in range(n):
        c.circle((p[0] + side * gap * (k + 1.2), p[1]), 0.032, n=12, fill="ink", color=None, layer=MARK)


def bottle(c, x, y, high, colour="ink"):
    """A drink bottle with the middle of its base at (x, y)."""
    h, w = high, 0.15 * high
    half = [(0, 0), (0.85 * w, 0), (w, 0.03 * h), (w, 0.3 * h), (0.9 * w, 0.34 * h), (0.9 * w, 0.44 * h), (w, 0.48 * h), (w, 0.62 * h), (0.75 * w, 0.76 * h), (0.36 * w, 0.87 * h),
            (0.36 * w, 0.93 * h)]
    c.polygon([(x + u, y + v) for u, v in half] + [(x - u, y + v) for u, v in reversed(half)], fill=tint("#1D4ED8", 0.9), color=colour, width=1.1, layer=FILL)
    c.polygon([(x + s * 0.44 * w, y + v * h) for s, v in ((-1, 0.93), (1, 0.93), (1, 1.0), (-1, 1.0))], fill="#1D4ED8", color=colour, width=0.8, layer=FILL)
    for v in (0.34, 0.39, 0.44):
        c.segment((x - 0.9 * w, y + v * h), (x + 0.9 * w, y + v * h), color="muted", width=0.5)


def tablets(c, x, y, w=1.5, h=2.1):
    """An open bottle with tablets and its cap beside it."""
    r = 0.42 * w
    side = [(-w / 2, 0), (-w / 2, 0.68 * h), (-r, 0.8 * h), (-r, h), (r, h), (r, 0.8 * h), (w / 2, 0.68 * h), (w / 2, 0)]
    c.polygon([(x + a, y + b) for a, b in side], fill=tint("#B45309", 0.72), color="ink", width=1.0)
    c.rounded_rect(x - w / 2 + 0.06, y + 0.5, x + w / 2 - 0.06, y + 1.2, 0.05, fill="white", color="ink", width=0.7)
    words(c, x, y + 0.85, "tablets")
    for a, b in ((-0.5, 0.13), (-0.17, 0.13), (0.17, 0.13), (0.5, 0.13), (-0.34, 0.34), (0.0, 0.34), (0.34, 0.34)):
        c.rounded_rect(x + a - 0.15, y + b - 0.075, x + a + 0.15, y + b + 0.075, 0.07, fill="white", color="ink", width=0.6)
    c.rounded_rect(x + 0.95, y, x + 1.95, y + 0.42, 0.06, fill=tint("ink", 0.8), color="ink", width=0.8)


def seconds(name):
    return half_life(name)


def scale(c, x0, x1, y, lo, hi, ticks=(), colour="ink", marks=True):
    """A line of powers of ten from 10**lo to 10**hi. ticks are (exponent or value in log10, words). Gives the function from log10 to x."""
    def at(e):
        return x0 + (x1 - x0) * (e - lo) / (hi - lo)
    c.path([(x0, y), (x1, y)], color=colour, width=0.8, arrow="")
    for e in range(math.ceil(lo), math.floor(hi) + 1) if marks else ():
        c.segment((at(e), y - 0.07), (at(e), y + 0.07), color=colour, width=0.6)
    for e, t in ticks:
        c.segment((at(e), y - 0.12), (at(e), y + 0.12), color=colour, width=0.9)
        words(c, at(e), y - 0.36, t)
    return at


__all__ = ["CENTRE", "CROSS", "Canvas", "FILL", "FLAT", "HEAVY", "HYDROLYSIS", "IN", "MARK", "OUT", "PKA", "PLACES", "POOR", "PT", "R3", "RICH", "RIGHT", "STRUT",
           "TAIL", "TRAFFIC", "WRONG", "YEAR", "acyl", "bent", "both", "bottle", "corner", "cross", "dots", "general", "half_life", "heavy", "hook", "lines",
           "mark", "molecules", "move", "np", "page", "panel", "put", "record", "ring", "scale", "seconds", "shape", "share", "short", "state", "step", "tablets", "tint", "way", "word",
           "words", "zig"]
