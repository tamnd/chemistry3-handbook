"""Shared by the figures of O1, Chapter 14 "The Map of Volume One": the colours of the five gates, and a grid of words with
more than one line in a cell.

    grid(c, 0.4, 5.0, (2.0, 5.0, 5.4), [["", "says", "does not say"], ["rate", "which particles are\\nin the slowest step", "..."]])
"""

import numpy as np
from _o1 import RIGHT, STRUT, WRONG, backward, bent, both, cross, hook, page, put, state, tint
from _o1_04 import middle, ring, step, way, words
from _o1_ideas import INKS

from chb.figlib import molecules

GATES = ("electrons", "places", "charges", "shape", "hill")
ASK = ("Which pairs are rich?", "Where can a pair go?", "What is left behind?", "Can the ends meet?", "Which pass is lowest?")


def grid(c, x, y, widths, rows, lead=0.42, pad=0.22, colours=None, first=None, head=True):
    """A table with its upper left corner at (x, y). A cell can have more than one line, and all cells begin at the left.
    colours gives the colour of a cell by (row, column), and first the colours of the first column, without the head. The words
    are measured by eye: look at the picture. Gives the y of the lower edge and the y of the middle of each row."""
    edges = np.concatenate([[0], np.cumsum(widths)]) + x
    mid = []
    for i, row in enumerate(rows):
        cells = [t.split("\n") for t in row]
        high = max(map(len, cells)) * lead + pad
        for j, lines in enumerate(cells):
            colour = "mutedtext" if head and i == 0 else (colours or {}).get((i, j), "ink")
            if j == 0 and first and not (head and i == 0):
                colour = first[(i - 1 if head else i) % len(first)]
            for k, t in enumerate(lines):
                if t:
                    words(c, edges[j] + 0.08, y - high / 2 + lead * ((len(lines) - 1) / 2 - k), t, colour, "right")
        mid.append(y - high / 2)
        y -= high
        if i < len(rows) - 1:
            top = head and i == 0
            c.segment((edges[0], y), (edges[-1], y), color="muted" if top else "light", width=0.6 if top else 0.5)
    return y, mid


def mol(c, name, x, y, bond=0.72, **kw):
    """The skeletal formula of a record with its left side at x and its middle at y."""
    m = molecules.structure(f"structures/{name}.yaml")
    return put(c, lambda cc, p: molecules.skeletal(cc, m, p, bond=bond, **kw), x, y)


def plus(c, x, y):
    words(c, x, y, "$+$")


__all__ = ["ASK", "GATES", "INKS", "RIGHT", "STRUT", "WRONG", "backward", "bent", "both", "cross", "grid", "hook", "middle", "mol", "page", "plus",
           "put", "ring", "state", "step", "tint", "way", "words"]
