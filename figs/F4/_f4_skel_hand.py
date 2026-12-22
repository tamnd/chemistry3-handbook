"""Shared by two answers of F4 Chapter 5: skeletons with letters, drawn by hand without a record."""

import numpy as np
from _f4_skel import bonds, ray

from chb.figlib import elements

TONE = {"O": elements.word_colour("O"), "N": elements.word_colour("N")}
L = 0.72
UP = 90            # the direction of a branch that stands up


def put(c, at, pairs, words):
    """A drawing by hand with letters. at has the places, words has the letters by the number of the atom: (text, shift of
    the text to the right). A line stops before a letter."""
    for a, b, *more in pairs:
        p, q = np.array(at[a], float), np.array(at[b], float)
        u = (q - p) / np.hypot(*(q - p))
        p, q = p + 0.2 * u * (a in words), q - 0.2 * u * (b in words)
        bonds(c, [p, q], [(0, 1, *more)])
    for n, (tex, dx) in words.items():
        if tex == "NH":             # between two lines, so the H stands below the N
            c.label((at[n][0], at[n][1]), r"\mathrm{N}", pos="center", color=TONE["N"])
            c.label((at[n][0], at[n][1] - 0.34), r"\mathrm{H}", pos="center", color=TONE["N"])
            continue
        c.label((at[n][0] + dx, at[n][1]), rf"\mathrm{{{tex}}}", pos="center", color=TONE["N" if "N" in tex else "O"])


def chain(p, n, up=True):
    """The places of a zigzag with its middle at p."""
    w = (n - 1) * L * 0.8660254
    s = 1 if up else -1
    return [(p[0] - w / 2 + k * L * 0.8660254, p[1] + s * (0.25 if k % 2 else -0.25) * L) for k in range(n)]


def line(n, words=None, up=True, extra=(), second=None):
    """A chain of n atoms with letters, and more atoms on its second one: (direction, bond)."""
    def draw(c, p):
        at = chain(p, n, up)
        pairs = [(k, k + 1, *((2, -1) if second == k else ())) for k in range(n - 1)]
        for deg, kind in extra:
            at.append(ray(at[1], deg, L))
            pairs.append((1, len(at) - 1, *kind))
        put(c, at, pairs, words or {})
    return draw
