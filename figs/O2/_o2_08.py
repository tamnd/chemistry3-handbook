"""Shared by the figures of Chapter 8 of O2, "Conjugate Addition": the two poor carbon atoms of an enone with their marks, the thiolate of the
records, the four constants of the chapter and the two dozen reactions as small drawings for the big sheet (_o2_sheet.py).

    door(c, at(4), "near")                       # a ring round the C=O carbon, in the colour of the near door
    door(c, at(2), "far")
"""

import math

import numpy as np
from _o2 import CENTRE, IN, OUT, RIGHT, WRONG, backward, both, bent, cross, hook, move, page, tint, word
from _o2_01 import band, say
from _o2_03 import general, step
from _o2_07 import ET, ETS, GIVE, TAKE, axis, chain, cutline, fields, molecules, panel, piece, scene, smooth

from chb.figlib import FULL, figure

NEAR, FAR = OUT, IN                                      # the near door is orange, the far door is blue
COLOUR = {"near": NEAR, "far": FAR}
CONSTANTS = (1.0, 0.10, 0.10, 0.0002)                    # near, back from near, far, back from far; invented for the chapter
WIDE = 2.54 * FULL


def door(c, p, which, r=0.24, words=None, side=(0, -1), gap=0.42):
    """A ring round a poor carbon atom, with the word near or far beside it. words = "" leaves the word out."""
    colour, text = COLOUR[which], which if words is None else words
    c.circle(tuple(p), r, color=colour, width=1.5, dash="solid" if which == "near" else "dashed")
    if text:
        say(c, p[0] + gap * side[0], p[1] + gap * side[1], text, colour, "right" if side[0] > 0.5 else "left" if side[0] < -0.5 else "center")


def shares(k, t):
    """The shares of enone, near and far product at the time t, from an enone with nothing else. k are the four constants."""
    kn, bn, kf, bf = k
    m = np.array([[-(kn + kf), bn, bf], [kn, -bn, 0.0], [kf, 0.0, -bf]])
    w, v = np.linalg.eig(m)
    return np.real(v @ (np.exp(w * t) * np.linalg.solve(v, np.array([1.0, 0.0, 0.0]))))


def curves(c, box, k, lo=-1, hi=3.5, words=(), ticks=(0.1, 1, 10, 100, 1000), n=160, title="", low=True):
    """The near product (orange, full line) and the far product (blue, dashed) against the logarithm of time. words are (text, colour, x, y) in the
    units of the graph. Gives the function from (logarithm of time, share) to the page."""
    x0, y0, x1, y1 = box

    def at(u, s):
        return x0 + (x1 - x0) * (u - lo) / (hi - lo), y0 + (y1 - y0) * s
    c.path([(x0, y1 + 0.15), (x0, y0), (x1, y0)], color="ink", width=0.7)
    for t in ticks:
        p = at(math.log10(t), 0)
        c.segment(p, (p[0], p[1] - 0.1), color="ink", width=0.6)
        if low:
            say(c, p[0], p[1] - 0.33, f"{t:g}", "mutedtext")
    for s in (0, 0.5, 1):
        p = at(lo, s)
        c.segment(p, (p[0] - 0.1, p[1]), color="ink", width=0.6)
        say(c, p[0] - 0.16, p[1], f"{100 * s:.0f}", "mutedtext", "left")
    u = np.linspace(lo, hi, n)
    s = np.array([shares(k, 10 ** x) for x in u])
    c.path([at(x, y) for x, y in zip(u, s[:, 1], strict=True)], color=NEAR, width=1.8)
    c.path([at(x, y) for x, y in zip(u, s[:, 2], strict=True)], color=FAR, width=1.8, dash="dashed")
    for text, colour, a, b in words:
        say(c, *at(a, b), text, colour)
    if title:
        say(c, (x0 + x1) / 2, y1 + 0.3, title)
    return at


def go(c, p, q, colour="ink", width=1.1, dash=None):
    c.path([p, q], color=colour, width=width, arrow="->", **({"dash": dash} if dash else {}))


S = math.sqrt(3) / 2
RIGHTSIDE = "[CH2:3][CH2:2][C:1](=[O:10])[CH3:9]"         # what the enone brings: the far carbon is number 3
WALK = {3: (2 * S, 0), 2: (3 * S, -0.5), 1: (4 * S, 0), 10: (4 * S, 1), 9: (5 * S, -0.5), 5: (0, 0), 50: (0, 1), 4: (S, -0.5)}
FIVES = {
    "diester": ("[CH3:30][O:31][C:5](=[O:50])[CH:4]([C:40](=[O:41])[O:42][CH3:43])" + RIGHTSIDE, {30: "Et", 43: "Et"}, [30, 31, 5, 4, 40, 42, 43],
                {31: (-S, -0.5), 30: (-2 * S, 0), 40: (S, -1.5), 41: (2 * S, -2), 42: (0, -2), 43: (-S, -1.5)}),
    "dione": ("[CH3:30][C:5](=[O:50])[CH:4]([C:40](=[O:41])[CH3:42])" + RIGHTSIDE, {}, [30, 5, 4, 40, 42], {30: (-S, -0.5), 40: (S, -1.5), 41: (0, -2), 42: (2 * S, -2)}),
    "ring": ("[C:5]1(=[O:50])[CH2:23][CH2:22][CH2:21][CH2:20][CH:4]1" + RIGHTSIDE, {}, [5, 4, 20, 21, 22, 23, 5], {20: (S, -1.5), 21: (0, -2), 22: (-S, -1.5), 23: (-S, -0.5)}),
}


def five(c, which, x, y, bond=0.72, numbers=True, shade=True, thick=True):
    """A product of a Michael addition with but-3-en-2-one, with its numbers 1 to 5 from the C=O of the taker (right). The middle is at (x, y)."""
    smiles, names, giver, more = FIVES[which]
    _, at = general(c, smiles, x, y, xy=WALK | more, names=names, bond=bond, middle=True)
    if shade:
        r = 0.34 * bond
        for way, colour in (([a for a in giver if a not in (40, 42, 43, 31, 30)], GIVE), ([3, 2, 1, 9], TAKE)):
            for a, b in zip(way, way[1:], strict=False):
                band(c, [at(a), at(b)], colour, r)
        if which != "ring":
            band(c, [at(4), at(40)], GIVE, r)
        if which == "dione":
            band(c, [at(5), at(30)], GIVE, r)
            band(c, [at(40), at(42)], GIVE, r)
    if thick:
        c.segment(at(4), at(3), color="ink", width=2.8)
    if numbers:
        for n, (dx, dy) in {1: (0, -0.42), 2: (0, -0.42), 3: (0, 0.42), 4: (0, 0.42), 5: (-0.06 if which == "ring" else 0, -0.42)}.items():
            say(c, at(n)[0] + dx, at(n)[1] + dy, r"\textbf{" + str(n) + "}", "#BE123C" if n in (1, 5) else "mutedtext")
    return at


def ringenone(c, x, y, bond=0.72, size=6, **kw):
    """Cyclohex-2-en-1-one or cyclopent-2-en-1-one with the C=O at the top. C1 is C=O, C3 is the far carbon."""
    r = 1.0 if size == 6 else 0.8507
    xy = {k + 1: (r * math.sin(2 * math.pi * k / size), r * math.cos(2 * math.pi * k / size)) for k in range(size)} | {9: (0, r + 1)}
    rest = "".join(f"[CH2:{k}]" for k in range(4, size))
    return general(c, f"[C:1]1(=[O:9])[CH:2]=[CH:3]{rest}[CH2:{size}]1", x, y, xy=xy, bond=bond, middle=True, **kw)


def nameatoms(c, record, k, at, numbers, gap=0.3, colour="mutedtext"):
    """The numbers of some atoms of a state, each in the widest gap between its bonds."""
    mol = record.states[k - 1].mol
    places = {a.map: np.array(p, float) for a, p in zip(mol.atoms, mol.xy, strict=True)}
    near = {n: [] for n in places}
    for b in mol.bonds:
        p, q = mol.atoms[b.a].map, mol.atoms[b.b].map
        near[p].append(q)
        near[q].append(p)
    for n in numbers:
        ways = sorted(math.atan2(*(places[m] - places[n])[::-1]) for m in near[n])
        wide, start = max(((b - a) % (2 * math.pi) or 2 * math.pi, a) for a, b in zip(ways, ways[1:] + ways[:1], strict=True))
        a = start + wide / 2
        say(c, at(n)[0] + gap * math.cos(a), at(n)[1] + gap * math.sin(a), str(n), colour)


def ringback(c, x, y, bond):
    """4-Acetyl-3-methylcyclohex-2-en-1-one with its middle at (x, y). The ring atoms are 1 to 6 with C=O at 1."""
    xy = {k + 1: (math.sin(math.pi * k / 3), math.cos(math.pi * k / 3)) for k in range(6)} | {7: (0, 2), 8: (2 * S, -1), 9: (0, -2), 10: (S, -2.5), 11: (-S, -2.5)}
    return general(c, "[C:1]1(=[O:7])[CH:2]=[C:3]([CH3:8])[CH:4]([C:9](=[O:10])[CH3:11])[CH2:5][CH2:6]1", x, y, xy=xy, bond=bond, middle=True)[1]


__all__ = ["molecules", "nameatoms", "ringback", "FIVES", "S", "five", "ringenone", "CENTRE", "COLOUR", "CONSTANTS", "ET", "ETS", "FAR", "FULL", "GIVE", "IN", "NEAR", "OUT", "RIGHT", "TAKE", "WIDE", "WRONG", "axis", "backward", "band", "bent", "both", "chain",
           "cross", "curves", "cutline", "door", "fields", "figure", "general", "go", "hook", "math", "move", "np", "page", "panel", "piece", "say", "scene", "shares", "smooth", "step", "tint", "word"]
