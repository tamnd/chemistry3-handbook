"""Shared by the figures of F4 Chapter 12: a line of text for a molecule, written as a walk through its record.

A figure gives the record and the order in which the walk meets the atoms. `write` makes the line from that, and reads the
line back with the reader of chb, so that a line on a picture cannot belong to another molecule than the drawing. One unit
of the canvas is one centimetre.
"""

from dataclasses import dataclass

import numpy as np
from _f4_skel import centred, skeleton
from _f4_tags import COUNT, MARK, MINUS, PLUS, cross, hook, page, tag, tint

from chb import molecule as mole
from chb.figlib import elements as el
from chb.figlib import molecules

PITCH = 0.265                                              # the width of one sign of a line, in cm
SIGN = {1: "", 2: "=", 3: "#"}
TEX = {"#": r"\#", "\\": r"\textbackslash{}", "%": r"\%", "_": r"\_"}


@dataclass
class Token:
    """One sign of a line. kind is atom, bond, ring, open, close or dot. atom is the number in the record."""
    text: str
    kind: str
    atom: int = 0
    step: int = 0


def parity(a, b):
    """1 when b comes from a by an even number of exchanges, and -1 when the number is odd."""
    a, s = list(a), 1
    for i, x in enumerate(b):
        j = a.index(x)
        if j != i:
            a[i], a[j], s = a[j], a[i], -s
    return s


def write(mol, path, cuts=(), small=False):
    """The line of a walk: path has the numbers of all atoms in the order of the walk, and cuts the bonds that the walk
    cuts. The last way on from an atom needs no brackets."""
    path, cut = list(path), {frozenset(b) for b in cuts}
    if sorted(path) != list(range(1, len(mol.atoms) + 1)):
        raise ValueError("the walk meets each atom once")
    place = {a: k for k, a in enumerate(path)}
    parent, kids, stack = {}, {a: [] for a in path}, []
    for a in path:
        near = [b for b in mol.neighbours(a) if frozenset((a, b)) not in cut]
        while stack and stack[-1] not in near:
            stack.pop()
        if stack:
            parent[a] = stack[-1]
            kids[stack[-1]].append(a)
        stack.append(a)
    assert len(parent) + len(cut) == len(mol.bonds), "a bond is neither walked nor cut"
    out, open_ring = [], {}

    def bond(a, b):
        e = mol.bond(a, b)
        return "" if small and e.aromatic else SIGN[e.order]

    def go(a):
        atom = mol.atoms[a - 1]
        ends = []
        for pair in sorted((e for e in cut if a in e), key=lambda e: (e not in open_ring, place[next(x for x in e if x != a)])):
            b = next(x for x in pair if x != a)
            if pair in open_ring:
                ends.append((bond(a, b), open_ring.pop(pair), b))
            else:
                n = next(k for k in range(1, 9) if k not in open_ring.values() and k not in [x[1] for x in ends])
                open_ring[pair] = n
                ends.append(("", n, b))
        out.append(Token(name(mol, a, parent.get(a), [e[2] for e in ends] + kids[a], small), "atom", a, place[a] + 1))
        for sign, n, _ in ends:
            if sign:
                out.append(Token(sign, "bond", a))
            out.append(Token(str(n), "ring", a))
        for b in kids[a]:
            side = b != kids[a][-1]
            if side:
                out.append(Token("(", "open", a))
            if bond(a, b):
                out.append(Token(bond(a, b), "bond", a))
            go(b)
            if side:
                out.append(Token(")", "close", a))

    go(path[0])
    line = "".join(t.text for t in out)
    back = mole.read(line)
    for k, a in enumerate(path):
        old, new = mol.atoms[a - 1], back.atoms[k]
        assert (old.symbol, old.charge, old.h, bool(old.stereo)) == (new.symbol, new.charge, new.h, bool(new.stereo)), line
        assert {path[j - 1] for j in back.neighbours(k + 1)} == set(mol.neighbours(a)), line
        if old.stereo:
            order = [mole.HYDROGEN if j == mole.HYDROGEN else path[j] - 1 for j in new.stereo[0]]
            assert new.stereo[1] == old.stereo[1] * parity(old.stereo[0], order), line
    return out


def name(mol, a, before, after, small):
    """The sign of an atom in a line, in square brackets when it has a charge or a hand."""
    atom = mol.atoms[a - 1]
    letter = atom.symbol.lower() if small and atom.aromatic else atom.symbol
    if not atom.charge and not atom.stereo:
        return letter
    turn = ""
    if atom.stereo:
        order = ([before - 1] if before else []) + ([mole.HYDROGEN] if atom.h else []) + [b - 1 for b in after]
        turn = "@" if atom.stereo[1] * parity(atom.stereo[0], order) > 0 else "@@"
    h = "" if not atom.h else "H" if atom.h == 1 else f"H{atom.h}"
    q = "" if not atom.charge else ("+" if atom.charge > 0 else "-") + (str(abs(atom.charge)) if abs(atom.charge) > 1 else "")
    return f"[{letter}{turn}{h}{q}]"


def text(tokens):
    return "".join(t.text for t in tokens)


def mono(words):
    return r"\texttt{" + "".join(TEX.get(ch, ch) for ch in words) + "}"


SHADE = {"atom": "ink", "bond": "#BE123C", "ring": "#B45309", "open": "#1D4ED8", "close": "#1D4ED8", "dot": "ink"}


def line(c, x, y, tokens, pitch=PITCH, shade=None, size="normalsize", centre=False, lit=None, plain=False):
    """A line of text with one cell for each sign, from x to the right, or with its middle at x. tokens are Tokens or a
    string. shade gives the colour of a sign from its token, and lit is a set of places that stand on a band. Gives the
    middle of each sign."""
    toks = [Token(ch, "atom") for ch in tokens] if isinstance(tokens, str) else tokens
    wide = [len(t.text) * pitch for t in toks]
    if centre:
        x -= sum(wide) / 2
    out = []
    for k, (t, w) in enumerate(zip(toks, wide, strict=True)):
        col = "ink" if plain else shade(t) if shade else SHADE[t.kind]
        if lit and k in lit:
            c.rounded_rect(x, y - 0.25, x + w, y + 0.25, 0.05, fill=tint(MARK, 0.8), color=None)
        for i, ch in enumerate(t.text):
            c.text((x + (i + 0.5) * pitch, y), r"\smash{" + mono(ch) + r"}\vphantom{X}", color=col, size=size, box=(pitch, 0.4))
        out.append(x + w / 2)
        x += w
    return out


@dataclass
class Graph:
    at: list
    r: float

    def atom(self, n):
        return self.at[n - 1]


def graph(c, mol, p, bond=1.0, r=0.24, turn=0.0, at=None, numbers=False, colours=True, faded=(), cuts=(), letter="footnotesize"):
    """The molecule as points and lines: a disc with its letter for each atom but hydrogen. The middle is at p."""
    xy = np.asarray(at if at is not None else mol.xy, float)
    t = np.radians(turn)
    xy = xy @ np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]]) * bond
    xy = xy - (xy.min(axis=0) + xy.max(axis=0)) / 2 + np.asarray(p, float)
    cut = {frozenset(b) for b in cuts}
    for b in mol.bonds:
        u, v = xy[b.a], xy[b.b]
        d = (v - u) / np.hypot(*(v - u))
        n = np.array([-d[1], d[0]])
        pale = b.a + 1 in faded or b.b + 1 in faded
        if frozenset((b.a + 1, b.b + 1)) in cut:
            m = (u + v) / 2
            c.segment(u, m - 0.09 * d, color=COUNT, width=1.3, dash="dashed")
            c.segment(m + 0.09 * d, v, color=COUNT, width=1.3, dash="dashed")
            for s in (-0.09, 0.09):
                c.segment(m + s * d - 0.14 * n, m + s * d + 0.14 * n, color=COUNT, width=1.3)
            continue
        for s in {1: (0,), 2: (-0.055, 0.055), 3: (-0.09, 0, 0.09)}[b.order]:
            c.segment(u + s * n, v + s * n, color="light" if pale else "#64748B", width=1.3)
    for i, a in enumerate(mol.atoms):
        pale = i + 1 in faded
        col = "ink" if a.symbol == "C" else el.word_colour(a.symbol)
        c.circle(xy[i], r, n=48, fill="white" if pale else tint(col, 0.86) if colours else "white",
                 color="light" if pale else col, width=1.0)
        c.text(xy[i], rf"\smash{{{a.symbol}}}\vphantom{{X}}", color="light" if pale else col, size=letter, box=(1.6 * r, 1.6 * r))
    if numbers:
        for i, q in enumerate(outside(mol, xy, r)):
            c.text(q, str(i + 1), color=MARK, size="footnotesize")
    return Graph(list(xy), r)


def strokes(mol, tokens, doubles):
    """The line with a stroke on each side of the double bonds (pairs of atom numbers), read off the drawing of the record. At
    a stroke / the later of the two atoms is the higher one, and at \\ the lower one."""
    out, xy = list(tokens), np.asarray(mol.xy, float)
    place = {t.atom: t.step for t in tokens if t.kind == "atom"}
    for a, b in doubles:
        axis, side = xy[b - 1] - xy[a - 1], {}
        for u, other in ((a, b), (b, a)):
            v = next(n for n in mol.neighbours(u) if n != other)
            d = xy[v - 1] - xy[u - 1]
            side[u, v] = np.sign(axis[0] * d[1] - axis[1] * d[0])
        first = None
        for (u, v), s in sorted(side.items(), key=lambda e: max(place[e[0][0]], place[e[0][1]])):
            high = s if place[v] > place[u] else -s              # +1 when the later atom is the higher one
            first = first or high
            late = max(u, v, key=place.get)
            k = next(i for i, t in enumerate(out) if t.kind == "atom" and t.atom == late)
            out.insert(k, Token("/" if high == first else "\\", "bond", min(u, v, key=place.get)))
    return out


def outside(mol, xy, r, off=0.2):
    """A place for a number beside each atom, where there is the most room between its bonds."""
    out = []
    for i in range(len(xy)):
        near = [xy[b.other(i)] - xy[i] for b in mol.bonds if i in (b.a, b.b)]
        best = max(range(0, 360, 15), key=lambda g: (round(min((np.degrees(np.arccos(np.clip(
            (v @ (np.cos(np.radians(g)), np.sin(np.radians(g)))) / np.hypot(*v), -1, 1))) for v in near), default=180)), g == 90, -g))
        out.append(xy[i] + (r + off) * np.array([np.cos(np.radians(best)), np.sin(np.radians(best))]))
    return out


def steps(tokens):
    """The numbers of the atoms in the order of the walk, and the pairs from which to which it goes."""
    order, pairs, stack, last = [], [], [], None
    for t in tokens:
        if t.kind == "atom":
            if last:
                pairs.append((last, t.atom))
            order.append(t.atom)
            last = t.atom
        elif t.kind == "open":
            stack.append(last)
        elif t.kind == "close":
            last = stack.pop()
    return order, pairs


def trail(c, g, tokens, upto=99, colour=MARK, width=1.8, numbers=True, off=0.17, mol=None):
    """The way of the walk beside the bonds of a graph, with a number at each atom in the order of the walk."""
    order, pairs = steps(tokens)
    seen = set(order[:upto])
    for a, b in pairs:
        if b in seen:
            u, v = np.asarray(g.atom(a)), np.asarray(g.atom(b))
            d = (v - u) / np.hypot(*(v - u))
            n = np.array([-d[1], d[0]]) * off
            c.arrow(u + n + (g.r + 0.02) * d, v + n - (g.r + 0.02) * d, color=colour, width=width)
    if numbers:
        for k, q in zip(order, [outside(mol, np.asarray(g.at), g.r)[a - 1] for a in order], strict=True):
            if k in seen:
                c.text(q, str(order.index(k) + 1), color=colour, size="footnotesize")


__all__ = ["COUNT", "MARK", "MINUS", "PITCH", "PLUS", "SHADE", "Token", "centred", "cross", "graph", "hook", "line", "molecules",
           "mono", "outside", "page", "parity", "skeleton", "steps", "strokes", "tag", "text", "tint", "trail", "write"]
