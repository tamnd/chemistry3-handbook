"""Shared by the figures of O1, Chapter 4 "The Curved Arrow": the steps from their records, the two marks at the ends of an
arrow, and the strip of turmeric.

    m = step("ammonia-and-oxonium")
    d, at = state(c, m, 1, 0.4, 2.0)          # at(5) is the place of the atom 5 of the record

A wrong arrow is drawn with `bent` of _o1 in the colour of the wrong. No record can hold it.
"""

from dataclasses import replace

import numpy as np

from _o1 import RIGHT, STRUT, WRONG, bent, cross, hook, page, put, state, tint

from chb.figlib import molecules

BRING = {"H": 1, "C": 4, "N": 5, "O": 6, "Cl": 7}
YELLOW, RED = "#F5C518", "#A93226"            # the dye of turmeric in water or acid, and in soap


def step(name):
    return molecules.mechanism(f"mechanisms/{name}.yaml")


def part(name, *keep):
    """The record with only some arrows of its first state (from 1): a drawing where an arrow is missing."""
    m = step(name)
    first = m.states[0]
    return replace(m, states=[replace(first, arrows=[first.arrows[k - 1] for k in keep]), *m.states[1:]])


def outer(mol):
    """The outer electrons of a drawing: those that its atoms bring, and those of its charge."""
    return sum(BRING[s] * n for s, n in mol.counts.items()) - mol.charge


def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def under(c, d, text, drop=0.45, colour="mutedtext"):
    """Words under a drawing, in its middle."""
    x0, y0, x1, _ = d.box
    words(c, (x0 + x1) / 2, y0 - drop, text, colour)


def middle(d):
    x0, y0, x1, y1 = d.box
    return (x0 + x1) / 2, (y0 + y1) / 2


def way(c, x, y, length=0.9, colour="ink"):
    """The arrow of a reaction, with its left end at x."""
    c.path([(x, y), (x + length, y)], color=colour, width=0.8, arrow="->")
    return x + length


def ring(c, p, r=0.24, colour="accent", width=1.1, dash="solid"):
    c.circle(p, r, color=colour, width=width, dash=dash, n=60)


def bubble(c, x0, y0, x1, y1, lines, colour, line=0.42):
    """A sentence in a box."""
    c.rounded_rect(x0, y0, x1, y1, 0.1, fill=tint(colour, 0.9), color=colour, width=0.8)
    for k, t in enumerate(lines):
        words(c, (x0 + x1) / 2, (y0 + y1) / 2 + line * ((len(lines) - 1) / 2 - k), t)


def lone(d, record, k, n, toward):
    """The lone pair of the atom n in the state k that is nearest to the point toward."""
    pairs = d.pairs[record.states[k - 1].index[n]]
    return min(pairs, key=lambda p: np.hypot(*(np.asarray(p) - toward)))


def table(c, x, y, widths, rows, leading=0.52, colours=None, head=True):
    """A small table with its upper left corner at (x, y). rows are lists of strings; the first one is the head."""
    edges = np.concatenate([[0], np.cumsum(widths)]) + x
    for i, row in enumerate(rows):
        yy = y - (i + 0.5) * leading
        for j, t in enumerate(row):
            colour = (colours or {}).get((i, j), "mutedtext" if head and i == 0 else "ink")
            if j == 0:
                words(c, edges[0] + 0.08, yy, t, colour, "right")
            else:
                words(c, (edges[j] + edges[j + 1]) / 2, yy, t, colour)
        if i == 0 and head:
            c.segment((edges[0], yy - leading / 2), (edges[-1], yy - leading / 2), color="muted", width=0.6)
    return y - len(rows) * leading


def strip(c, x0, y0, x1, y1, fields):
    """Paper with dried turmeric and a wet field for each item of fields, a pair (colour, colour of the rim or None)."""
    c.rounded_rect(x0, y0, x1, y1, 0.08, fill=tint(YELLOW, 0.25), color="muted", width=0.8)
    n = len(fields)
    at = []
    for k, (fill, rim) in enumerate(fields):
        x, y = x0 + (k + 0.5) * (x1 - x0) / n, (y0 + y1) / 2
        r = 0.36 * min((x1 - x0) / n, y1 - y0)
        t = np.linspace(0, 2 * np.pi, 80, endpoint=False)
        edge = r * (1 + 0.03 * np.sin(2 * t + k) + 0.018 * np.sin(5 * t + 2 * k))
        for s, colour in ((1.14, rim), (1.0, fill)):
            if colour:
                c.polygon([(x + s * e * np.cos(a), y + s * e * np.sin(a)) for e, a in zip(edge, t, strict=True)], fill=colour, color=None)
        at.append((x, y))
    return at


__all__ = ["RED", "RIGHT", "STRUT", "WRONG", "YELLOW", "bent", "bubble", "cross", "hook", "lone", "middle", "outer", "page", "part", "put", "ring",
           "state", "step", "strip", "table", "tint", "under", "way", "words"]
