"""Shared by the figures of Chapter 7 of O2, "Aldol and Claisen": chains from a line of text, with the carbon atoms of the giver orange and those of
the taker blue, and the new bond thick. The canvas is in centimetres (_o2.page).

    chain(c, "C C(O) | C C(=O)", 3.0, 2.0)                 # the aldol of ethanal; the taker is left of the cut and the giver right of it
    chain(c, "C C # C C(=O)", 3.0, 2.0)                    # an enal: the new bond is the double bond
    chain(c, "C C(=O)", 3.0, 2.0, who="giver")             # one partner

A word of the line is an atom of the chain with its side groups in brackets. R, P and other letters are parts that do not change.
"""

import re

import numpy as np
from _o2 import CENTRE, IN, OUT, RIGHT, WRONG, backward, both, bent, cross, hook, move, page, tint, word
from _o2_01 import S3, band, frame, say, tag
from _o2_03 import general, step
from _o2_03 import frame as lettered
from _o2_06 import RT10, axis, panel, smooth

from chb.figlib import FULL, figure, molecules

S = S3
GIVE, TAKE = OUT, IN                                     # the giver is orange, the taker is blue
SIDE = {1: [(0, 1)], 2: [(-0.5, 0.866), (0.5, 0.866)], 3: [(-0.8, 0.6), (0, 1), (0.8, 0.6)]}
VALENCE = {"C": 4, "O": 2, "S": 2, "N": 3, "H": 1}


def read(text):
    """The SMILES, the places, the names and the parts of a line: see the head of this file."""
    atoms, cut, order = [], None, {}
    for w in text.split():
        if w == "=":
            order[len(atoms) - 1] = 2
        elif w in "|#":
            cut = len(atoms) - 1
            order[cut] = 2 if w == "#" else 1
        else:
            head, groups = re.match(r"([A-Za-z]+)", w)[1], re.findall(r"\((=?)([A-Za-z]+)(-?)\)", w)
            atoms.append((head, groups))
    first = next((i for i, (_, g) in enumerate(atoms) if any(e == "=" for e, _, _ in g)), 1)
    smiles, xy, names, letters, where = "", {}, {}, [], {}
    for i, (head, groups) in enumerate(atoms):
        n, high = i + 1, (i - first) % 2 == 0
        xy[n] = (i * S, 0.0 if high else -0.5)
        ties = sum(order.get(j, 1) for j in (i - 1, i) if 0 <= j < len(atoms) - 1) + sum(2 if e else 1 for e, _, _ in groups)
        real = head in VALENCE
        free = VALENCE[head] - ties if real else 3
        if not real:
            names[n] = head
        symbol = head if real else "C"
        smiles += ("=" if order.get(i - 1) == 2 else "") + f"[{symbol}{f'H{free}' if free > 1 else 'H' if free else ''}:{n}]"
        end = len(atoms) == 1 or i in (0, len(atoms) - 1)
        if head == "C" and end and any(e for e, _, _ in groups):
            letters.append(n)
        for k, ((e, s, q), (dx, dy)) in enumerate(zip(groups, SIDE.get(len(groups), []), strict=True)):
            m = 10 * n + k
            xy[m] = (xy[n][0] + dx, xy[n][1] + (dy if high else -dy))
            h = 0 if e or q else VALENCE.get(s, 4) - 1
            smiles += f"({e}[{s if s in VALENCE else 'C'}{f'H{h}' if h > 1 else 'H' if h else ''}{q}:{m}])"
            if s not in VALENCE:
                names[m] = s
        where[n] = [n] + [10 * n + k for k, (e, s, _) in enumerate(groups) if s == "C"]
    carbon = [i + 1 for i, (head, _) in enumerate(atoms) if head == "C"]
    return smiles, xy, names, letters, where, carbon, None if cut is None else cut + 1


def shades(c, at, where, carbon, colour, r):
    """A pale band behind the carbon atoms of one partner."""
    if not carbon:
        return
    for a, b in zip(carbon, carbon[1:], strict=False):
        if b == a + 1:
            band(c, [at(a), at(b)], colour, r)
    for n in carbon:
        for m in where[n]:
            band(c, [at(n), at(m)] if m != n else [at(n)], colour, r)


def chain(c, text, x, y, bond=0.72, who=None, shade=True, new=True, r=None, letters=(), **kw):
    """The molecule of a line with its middle at (x, y). who is "giver" or "taker" for a molecule in one piece. Gives the drawing and the place of
    an atom: 1, 2, 3 along the chain, 10n and more for the side groups of the atom n."""
    smiles, xy, names, ends, where, carbon, cut = read(text)
    if not (kw.get("anchor") or kw.get("middle") is False):
        kw["middle"] = True
    d, at = general(c, smiles, x, y, xy=xy, names=names, bond=bond, letters=[*ends, *letters], **kw)
    r = r or 0.36 * bond
    if shade and cut:
        shades(c, at, where, [n for n in carbon if n <= cut], TAKE, r)
        shades(c, at, where, [n for n in carbon if n > cut], GIVE, r)
    elif shade and who:
        shades(c, at, where, carbon, GIVE if who == "giver" else TAKE, r)
    if new and cut:
        p, q = at(cut), at(cut + 1)
        u = (q - p) / np.linalg.norm(q - p)
        a = 0.17 if cut + 1 in ends and cut + 1 in d.boxes else 0
        if "#" not in text:
            c.segment(p, q - a * u, color="ink", width=2.8)
    return d, at


def scene(c, box, number, words, route="mutedtext"):
    """The field of a frame, its number and its words at the foot."""
    x0, y0, x1, y1 = box
    panel(c, x0, y0, x1, y1)
    if number:
        c.circle((x0 + 0.33, y1 - 0.33), 0.2, color="muted", width=0.8, fill="white")
        say(c, x0 + 0.33, y1 - 0.33, str(number), "ink")
    if words:
        say(c, (x0 + x1) / 2, y0 + 0.27, words, route)


def fields(c, high, rows, columns, gap=0.12, low=0.05):
    """The boxes of a grid that fills the page, row by row from the top."""
    wide = (2.54 * FULL - 0.1 + gap) / columns
    tall = (high - low - 0.05 + gap) / rows
    return [(0.05 + wide * k, high - 0.05 - tall * (j + 1) + gap, 0.05 + wide * (k + 1) - gap, high - 0.05 - tall * j) for j in range(rows) for k in range(columns)]


def piece(c, record, k, x, y, change=(), names=None, shade=(), new=(), bond=0.8, arrows=True, letters=(), only=None, r=0.27, pairs="all", **kw):
    """The state k of a mechanism with its middle at (x, y). change is a list of (piece of the SMILES, what stands for it), names are the letters in
    the place of an atom, shade is a list of (colour, atoms ...), new a list of bonds that are drawn thick."""
    from chb import molecule as mole
    s = record.states[k - 1]
    xy = {a.map: p for a, p in zip(s.mol.atoms, s.mol.xy, strict=True)}
    text = s.mol.smiles
    if only is not None:
        text = ".".join(text.split(".")[i] for i in only)
    for old, now in change:
        text = text.replace(old, now)
    mol = mole.read(text)
    have = {a.map for a in mol.atoms}
    names = {n: t for n, t in (names or {}).items() if n in have}
    if pairs == "all":
        pairs = [a.map for i, a in enumerate(mol.atoms) if a.symbol not in "CH" and mol._free(i)]
    go = [(a.start, a.end) for a in s.arrows] if arrows else []
    d, at = general(c, mol, x, y, xy=xy, names=names, pairs=[n for n in pairs if n in have], arrows=go, bond=bond, letters=[n for n in letters if n in have],
                    middle=True, **kw)
    for colour, *atoms in shade:
        band(c, [at(n) for n in atoms], colour, r)
    index = {a.map: i for i, a in enumerate(mol.atoms)}
    for a, b in new:
        p, q = np.asarray(at(a)), np.asarray(at(b))
        u = (q - p) / np.linalg.norm(q - p)
        e = [0.17 if index[n] in d.boxes else 0.0 for n in (a, b)]
        c.segment(p + e[0] * u, q - e[1] * u, color="ink", width=2.8)
    return d, at


def phenyl(c, x, y, b, tail=1, colour=None, r=0.25, h=None):
    """A benzene ring with its middle at (x, y) and CHO (tail = 1) or CH=CH-CHO (tail = 3). The atoms are 1 to 6, with 1 at the tail, then 7 and so on;
    the O atom is 20. Gives the drawing and the place of an atom."""
    xy = {j + 1: (np.cos(np.pi * (j / 3 + 1 / 6)), np.sin(np.pi * (j / 3 + 1 / 6))) for j in range(6)}
    q = np.array(xy[1])
    for k in range(tail):
        q = q + (S, 0.5 if k % 2 == 0 else -0.5)
        xy[7 + k] = tuple(q)
    xy[20] = (q[0], q[1] + 1)
    chainpart = "[CH:7](=[O:20])" if tail == 1 else "[CH:7]=[CH:8][CH:9](=[O:20])"
    d, at = general(c, f"[C:1]1({chainpart})=[CH:2][CH:3]=[CH:4][CH:5]=[CH:6]1", x + b * S, y + b / 2, xy=xy, bond=b, letters=[6 + tail], anchor=1)
    if colour:
        for u, v in ((1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1), (1, 7)):
            band(c, [at(u), at(v)], colour, r)
    return d, at


ET = [("[CH2:22][CH3:23]", "[CH3:22]"), ("[CH2:24][CH3:25]", "[CH3:24]"), ("[CH3:20][CH2:21]", "[CH3:21]"), ("[CH3:25][CH2:24]", "[CH3:24]")]
ETS = {21: "Et", 22: "Et", 24: "Et"}


def alpha(c, p, colour="#BE123C", r=0.2):
    """A ring round an alpha carbon."""
    c.circle(tuple(p), r, color=colour, width=1.1, dash="solid")


def cutline(c, at, a, b, size=0.62, colour="#BE123C"):
    """The dashed line of a cut through the bond a-b."""
    p, q = np.asarray(at(a), float), np.asarray(at(b), float)
    m, u = (p + q) / 2, (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]])
    c.segment(m - size * n, m + size * n, color=colour, width=1.5, dash="dashed")


def roles(c, x, y, gap=0.0):
    """The two words of the chapter with their colours, from x to the right."""
    for words, colour in (("taker", TAKE), ("giver", GIVE)):
        c.circle((x, y), 0.15, color=None, fill=tint(colour, 0.6))
        say(c, x + 0.25, y, words, colour, "right")
        x += 1.45 + gap


__all__ = ["CENTRE", "ET", "ETS", "FULL", "GIVE", "RIGHT", "RT10", "S", "TAKE", "WRONG", "alpha", "axis", "backward", "band", "bent", "both", "chain", "cross", "cutline", "fields", "figure",
           "frame", "general", "hook", "lettered", "molecules", "move", "np", "page", "panel", "phenyl", "piece", "roles", "say", "scene", "shades", "smooth", "step", "tag",
           "tint", "word"]
