"""Shared by the figures of F4 Chapter 8: the name of an alkane from its record, and one molecule laid out in many ways.

The connections always come from a record of structures/. A figure may bend the drawing, and it cannot change the molecule.
`name_of` builds the systematic name by the rules of the chapter, so a figure can compare it with the name in the record.
"""

from dataclasses import replace
from itertools import combinations

import numpy as np
from _f4_skel import BOND, COUNT, MARK, MINUS, PLUS, cross, dots, hook, page, skeleton, tint
STEM = {1: "meth", 2: "eth", 3: "prop", 4: "but", 5: "pent", 6: "hex", 7: "hept", 8: "oct", 9: "non", 10: "dec", 11: "undec", 12: "dodec",
        13: "tridec", 14: "tetradec", 15: "pentadec", 16: "hexadec", 17: "heptadec", 18: "octadec", 19: "nonadec", 20: "icos"}
TIMES = {1: "", 2: "di", 3: "tri", 4: "tetra", 5: "penta", 6: "hexa"}
WHERE, SIDE, CHAIN = COUNT, PLUS, MARK      # the colours of a name: the numbers, the branches, the chain


# ------------------------------------------------------------------------------------------ chains and names
def near(mol, n):
    return mol.neighbours(n)


def path(mol, a, b, before=0):
    """The atoms from a to b, along the only way that there is in a molecule without a ring."""
    if a == b:
        return [a]
    for m in near(mol, a):
        if m != before:
            rest = path(mol, m, b, a)
            if rest:
                return [a, *rest]
    return []


def longest(mol):
    """All chains of the greatest length, each once, from its end with the lower number of the record."""
    n = len(mol.atoms)
    ends = [i for i in range(1, n + 1) if len(near(mol, i)) <= 1]
    ways = [path(mol, a, b) for a, b in combinations(ends, 2)] or [[1]]
    most = max(map(len, ways))
    return [w for w in ways if len(w) == most]


def branches(mol, chain):
    """The branches of a chain as (number on the chain, first atom of the branch)."""
    return [(k + 1, m) for k, a in enumerate(chain) for m in near(mol, a) if m not in chain]


def whole_branch(mol, first, root):
    """All atoms of the branch that starts at the atom first and hangs on the atom root."""
    out, todo = [], [(first, root)]
    while todo:
        a, b = todo.pop()
        out.append(a)
        todo += [(m, a) for m in near(mol, a) if m != b]
    return out


def branch_name(mol, first, root):
    """The name of a branch: methyl, propan-2-yl, 2-methylpropyl, tert-butyl."""
    atoms = whole_branch(mol, first, root)
    inside = {a: [m for m in near(mol, a) if m in atoms] for a in atoms}

    def way(a, b, before=0):
        if a == b:
            return [a]
        for m in inside[a]:
            if m != before:
                rest = way(m, b, a)
                if rest:
                    return [a, *rest]
        return []

    ways = [w for a in atoms for b in atoms for w in [way(a, b)] if first in w]
    most = max(map(len, ways))
    best = min((w.index(first) + 1, sorted((k + 1) for k, a in enumerate(w) for m in inside[a] if m not in w), w) for w in ways if len(w) == most)
    at, _, chain = best
    parts = [(k + 1, branch_name(mol, m, a)) for k, a in enumerate(chain) for m in inside[a] if m not in chain]
    if len(atoms) == 4 and len(inside[first]) == 3:
        return "tert-butyl"
    stem = STEM[len(chain)]
    return prefixes(parts) + (stem + "yl" if at == 1 else f"{stem}an-{at}-yl")


def letter(name):
    """What the alphabet looks at: the first letters of the name, without tert- and without the numbers in front."""
    return name.removeprefix("tert-").lstrip("0123456789,-")


def prefixes(parts):
    """The branches in front of the chain: in the order of the alphabet, with their numbers and counting words."""
    group = {}
    for at, name in sorted(parts):
        group.setdefault(name, []).append(at)
    out = []
    for name in sorted(group, key=letter):
        inner = any(ch.isdigit() for ch in name)
        times = len(group[name])
        many = {1: "", 2: "bis", 3: "tris"}[times] if inner else TIMES[times]
        out.append(",".join(map(str, group[name])) + "-" + many + (f"({name})" if inner else name))
    return "-".join(out)


def best_chain(mol):
    """The parent chain, from its carbon 1: the longest, then the one with more branches, then the lower set of numbers at the
    first difference, then the lower number for the branch that is named first."""
    def rank(chain):
        parts = [(k, branch_name(mol, m, chain[k - 1])) for k, m in branches(mol, chain)]
        order = [k for name in sorted({n for _, n in parts}, key=letter) for k, n in sorted(parts) if n == name]
        return (-len(parts), sorted(k for k, _ in parts), order)

    return min((w for one in longest(mol) for w in (one, one[::-1])), key=rank)


def name_of(mol):
    """The systematic name of an alkane without a ring."""
    assert all(a.symbol == "C" for a in mol.atoms) and all(b.order == 1 for b in mol.bonds) and len(mol.bonds) == len(mol.atoms) - 1
    chain = best_chain(mol)
    return prefixes([(k, branch_name(mol, m, chain[k - 1])) for k, m in branches(mol, chain)]) + STEM[len(chain)] + "ane"


# ------------------------------------------------------------------------------------------ many drawings of one molecule
def bent(mol, *degrees):
    """The same molecule in another drawing: the direction of the bond to atom 2, to atom 3 and so on, each from the atom before
    it in the record to which it is bound."""
    xy = [np.zeros(2)]
    assert len(degrees) == len(mol.atoms) - 1, (len(degrees), len(mol.atoms))
    for n, deg in enumerate(degrees, 2):
        root = min(near(mol, n))
        assert root < n
        xy.append(xy[root - 1] + [np.cos(np.radians(deg)), np.sin(np.radians(deg))])
    apart(xy)
    return replace(mol, xy=[tuple(map(float, p)) for p in xy])


def apart(xy):
    for p, q in combinations(xy, 2):
        assert np.hypot(*(p - q)) > 0.9, "two atoms of the drawing meet"


def along(mol, chain=None, up=False):
    """The drawing with the chain (or the parent chain) as a level zigzag from left to right. up: the second carbon stands
    higher than the first. The branches point away from the zigzag."""
    chain = chain or best_chain(mol)
    xy = {}
    for k, a in enumerate(chain):
        xy[a] = np.array([k * 0.8660254, 0.5 * ((k % 2) == (1 if up else 0))])
    for k, a in enumerate(chain):
        high = 1 if (k % 2) == (1 if up else 0) else -1
        out = [m for m in near(mol, a) if m not in chain]
        for m, lean in zip(out, {0: (), 1: (0,), 2: (30, -30)}[len(out)], strict=True):
            grow(mol, xy, m, a, 90 * high + lean, high if len(out) == 1 else (1 if lean < 0 else -1))
    out = [xy[n] for n in range(1, len(mol.atoms) + 1)]
    apart(out)
    return replace(mol, xy=[tuple(map(float, p)) for p in out])


def grow(mol, xy, n, root, deg, side):
    """Put a branch on the drawing, each next bond 60 degrees to the side."""
    xy[n] = xy[root] + [np.cos(np.radians(deg)), np.sin(np.radians(deg))]
    more = [m for m in near(mol, n) if m != root]
    for m, turn in zip(more, {0: (), 1: (-60,), 2: (-60, 60), 3: (-90, 0, 90)}[len(more)], strict=True):
        grow(mol, xy, m, n, deg + turn * side, -side if len(more) == 1 else side)


def numbers(c, d, chain, colour=WHERE, gap=0.27, start=1):
    """The numbers of a chain beside its carbons, each on the side where no bond is."""
    for k, a in enumerate(chain, start):
        p = d.atom(a)
        away = [np.degrees(np.arctan2(*(d.atom(m) - p)[::-1])) % 360 for m in near(d.mol, a)]
        away.sort()
        gaps = [((b - x) % 360 or 360, x) for x, b in zip(away, away[1:] + away[:1], strict=True)]
        wide, first = max(gaps, key=lambda g: (round(g[0]), -abs(((g[1] + g[0] / 2) % 180) - 90)))
        t = np.radians(first + wide / 2)
        c.text((p[0] + gap * np.cos(t), p[1] + gap * np.sin(t)), rf"\textbf{{{k}}}", color=colour)


def part(name, colour):
    return rf"\textcolor{{{colour}}}{{{name}}}"


def hang(mol, root, deg=30, side=1):
    """One branch: the atom root stands for the chain, and the rest of the molecule hangs on it and goes to the right."""
    first, = near(mol, root)
    xy = {root: np.zeros(2)}
    grow(mol, xy, first, root, deg, side)
    for m in near(mol, first):                       # a branch on two arms goes to the right on both of them
        for n in near(mol, m):
            if root not in (m, n) and n != first and len(near(mol, first)) == 3:
                xy[n] = xy[m] + [1.0, 0.0]
    out = [xy[n] for n in range(1, len(mol.atoms) + 1)]
    apart(out)
    return replace(mol, xy=[tuple(map(float, p)) for p in out])


__all__ = ["BOND", "CHAIN", "COUNT", "MARK", "MINUS", "PLUS", "SIDE", "STEM", "WHERE", "along", "bent", "best_chain", "branch_name", "branches",
           "cross", "dots", "hang", "hook", "letter", "longest", "name_of", "near", "numbers", "page", "path", "prefixes", "skeleton", "tint",
           "whole_branch"]
