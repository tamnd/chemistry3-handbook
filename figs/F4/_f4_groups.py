"""Shared by the figures of F4 Chapter 9: the groups of a molecule, found in its record, and their marks on a drawing.

`groups` reads the bonds and not the name, so a figure that marks a group cannot mark another thing. Each group has one
colour in the whole chapter, and a word always stands beside the colour.
"""

from collections import namedtuple

import numpy as np
from _f4_chain import along, bent, path
from _f4_skel import BOND, COUNT, MARK, MINUS, PLUS, bonds, centred, cross, dots, hook, page, ray, skeleton, spheres, tint, zigzag
from _f4_tags import tag, word

from chb.figlib.tikz import FILL, text_size

GREY = "#475569"
Kind = namedtuple("Kind", "colour name ending prefix")
# in the order of the chapter: the first one that a molecule has gets the ending
KINDS = {
    "acid": Kind("#BE123C", "acid", "-oic acid", "carboxy-"),
    "ester": Kind("#B45309", "ester", "-yl -oate", "acyloxy-"),
    "amide": Kind("#7C3AED", "amide", "-amide", "acylamino-"),
    "nitrile": Kind("#4338CA", "nitrile", "-nitrile", "cyano-"),
    "aldehyde": Kind("#A21CAF", "aldehyde", "-al", "oxo-"),
    "ketone": Kind("#0F6868", "ketone", "-one", "oxo-"),
    "alcohol": Kind("#1D4ED8", "alcohol", "-ol", "hydroxy-"),
    "amine": Kind("#4D7C0F", "amine", "-amine", "amino-"),
    "double": Kind(GREY, "double bond", "-en-", ""),
    "triple": Kind(GREY, "triple bond", "-yn-", ""),
    "ether": Kind(GREY, "ether", "", "-oxy-"),
    "halogen": Kind(GREY, "halogen", "", "chloro-"),
    "salt": Kind("#BE123C", "acid without its H", "-oate", ""),
}
ORDER = [k for k in KINDS if k != "salt"]


def groups(mol):
    """The groups as (kind, atoms from 1). A phenol counts as an alcohol, because its name takes the same ending."""
    sym = [a.symbol for a in mol.atoms]
    order = {}
    for b in mol.bonds:
        order[b.a, b.b] = order[b.b, b.a] = 1.5 if b.aromatic else b.order
    near = {i: [j for j in range(len(sym)) if (i, j) in order] for i in range(len(sym))}
    out, used = [], set()

    def put(kind, *atoms):
        out.append((kind, tuple(n + 1 for n in atoms)))
        used.update(atoms)

    for c in range(len(sym)):
        if sym[c] != "C":
            continue
        double = [o for o in near[c] if sym[o] == "O" and order[c, o] == 2]
        if not double:
            continue
        o2 = double[0]
        single = [x for x in near[c] if order[c, x] < 2 and sym[x] in "ON"]
        if not single:
            put("aldehyde" if mol.atoms[c].h else "ketone", c, o2)
        elif sym[single[0]] == "N":
            put("amide", c, o2, *single)
        elif mol.atoms[single[0]].charge:
            put("salt", c, o2, single[0])
        else:
            put("acid" if mol.atoms[single[0]].h else "ester", c, o2, single[0])
    for i in range(len(sym)):
        if i in used:
            continue
        if sym[i] == "O":
            put("alcohol" if mol.atoms[i].h else "ether", i)
        elif sym[i] == "N":
            triple = [c for c in near[i] if order[i, c] == 3]
            put("nitrile", triple[0], i) if triple else put("amine", i)
        elif sym[i] in ("F", "Cl", "Br", "I"):
            put("halogen", i)
    for b in mol.bonds:
        if sym[b.a] == sym[b.b] == "C" and not b.aromatic and b.order > 1:
            put("double" if b.order == 2 else "triple", b.a, b.b)
    return sorted(out, key=lambda g: (list(KINDS).index(g[0]), g[1]))


def glow(c, d, atoms, colour, r=0.2, light=0.72):
    """A light band under some atoms of a drawing and under the bonds between them."""
    fill = tint(colour, light)
    for n in atoms:
        c.circle(d.atom(n), r, n=28, color=None, fill=fill, layer=FILL)
    for b in d.mol.bonds:
        m, n = b.a + 1, b.b + 1
        if m in atoms and n in atoms:
            p, q = d.atom(m), d.atom(n)
            v = np.array([-(q - p)[1], (q - p)[0]]) / np.hypot(*(q - p)) * r
            c.path([p + v, q + v, q - v, p - v], color=None, closed=True, fill=fill, layer=FILL)


def ring(c, d, atoms, colour, r=0.34, width=1.3, dash="solid"):
    """A closed line round some atoms of a drawing: the points at the distance r from the shape that they make."""
    pts = [d.atom(n) for n in atoms]
    legs = [(d.atom(b.a + 1), d.atom(b.b + 1)) for b in d.mol.bonds if b.a + 1 in atoms and b.b + 1 in atoms] or [(p, p) for p in pts]

    def far(p):
        best = 1e9
        for a, b in legs:
            t = 0 if (a == b).all() else np.clip((p - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1)
            best = min(best, np.hypot(*(p - a - t * (b - a))))
        return best

    mid = np.mean(pts, axis=0)
    edge = []
    for t in np.linspace(0, 2 * np.pi, 121)[:-1]:
        u = np.array([np.cos(t), np.sin(t)])
        low, high = 0.0, 6.0
        s = max(k for k in np.linspace(low, high, 1501) if far(mid + k * u) <= r)
        edge.append(tuple(mid + s * u))
    c.path(edge, color=colour, width=width, closed=True, dash=dash)


def marked(c, mol, p, bond=BOND, kinds=None, r=0.2, **kw):
    """The skeleton with its middle at p and a band under each group, or under the groups of some kinds only."""
    d = skeleton(c, mol, p, bond, **kw)
    for kind, atoms in groups(mol):
        if kinds is None or kind in kinds:
            glow(c, d, atoms, KINDS[kind].colour, r)
    return d


def ending(c, p, name, tail, kind, size="small"):
    """A name with its middle at p. The letters `tail` in it are bold and in the colour of the group."""
    i = name.rindex(tail)
    colour = KINDS[kind].colour[1:]
    words = rf"\strut {name[:i]}\textcolor[HTML]{{{colour}}}{{\textbf{{{tail}}}}}{name[i + len(tail):]}"
    c.text(p, words, size=size, box=text_size(name, size))


def has(mol, *kinds):
    """The groups that a figure speaks of are the groups of the record, no more and no fewer."""
    found = [k for k, _ in groups(mol)]
    assert sorted(found) == sorted(kinds), (mol.name, found)
    return mol


__all__ = ["BOND", "COUNT", "GREY", "KINDS", "MARK", "MINUS", "ORDER", "PLUS", "along", "bent", "bonds", "centred", "cross", "dots", "ending",
           "glow", "groups", "has", "hook", "marked", "page", "path", "ray", "ring", "skeleton", "spheres", "tag", "tint", "word", "zigzag"]
