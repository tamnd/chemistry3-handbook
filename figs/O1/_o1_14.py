"""Shared by the figures of O1, Chapter 14 "The Map of Volume One": the colours of the five gates, and a grid of words with
more than one line in a cell.

    grid(c, 0.4, 5.0, (2.0, 5.0, 5.4), [["", "says", "does not say"], ["rate", "which particles are\\nin the slowest step", "..."]])
"""

import math

import numpy as np
from _o1 import RIGHT, STRUT, WRONG, backward, bent, both, cross, hook, page, put, state, tint
from _o1_04 import middle, ring, step, way, words
from _o1_ideas import INKS, box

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


# The nine families of the map (and one leaf for what this volume leaves alone), with their places in centimetres.
PLACES = {"alkyne": (6.0, 7.75), "alkane": (1.5, 5.55), "alkene": (6.0, 5.55), "carbonyl": (12.4, 6.2), "epoxide": (9.35, 4.4),
          "leaf": (1.05, 2.6), "haloalkane": (4.0, 2.6), "alcohol": (9.5, 2.25), "diene": (1.5, 0.5), "ether": (6.2, 0.5)}
FAMILY = {"alkyne": "alkyne", "alkane": "alkane", "alkene": "alkene", "carbonyl": "with C=O", "epoxide": "epoxide",
          "leaf": "N, S or CN", "haloalkane": "haloalkane", "alcohol": "alcohol", "diene": "diene", "ether": "ether"}
# Each arrow of the map: from, to, the numbers of its ways, and how far it stands to the left of the straight line.
ARROWS = [("alkane", "haloalkane", (1,), 0), ("alkene", "haloalkane", (2, 3, 4), 0.27), ("alkene", "alcohol", (5, 6, 7), -0.2),
          ("alkene", "epoxide", (8,), 0), ("alkene", "alkane", (9,), 0), ("alkene", "carbonyl", (10,), 0),
          ("haloalkane", "alkene", (11,), 0.27), ("haloalkane", "alcohol", (12,), 0.2), ("haloalkane", "ether", (13,), 0.18),
          ("haloalkane", "leaf", (14,), 0), ("haloalkane", "haloalkane", (15,), 0), ("alkyne", "alkene", (16, 17), 0),
          ("alkyne", "alkane", (18,), 0), ("alkyne", "carbonyl", (19,), 0), ("alkyne", "alkyne", (20,), 0),
          ("diene", "haloalkane", (21,), 0), ("alcohol", "haloalkane", (22,), 0.2), ("alcohol", "alkene", (23,), -0.2),
          ("alcohol", "carbonyl", (24,), 0), ("alcohol", "ether", (25,), 0), ("epoxide", "alcohol", (26,), 0)]
# Six kinds of steps, and the ways of each kind.
KINDS = (("a pair comes and a group goes", (12, 13, 14, 15, 20, 22, 25, 26)), ("a hydrogen and a group go", (11, 23, 24)),
         ("a cloud takes a proton or bromine", (2, 4, 5, 19, 21)), ("one electron at a time", (1, 3, 17)),
         ("one partner makes both bonds", (6, 7, 8, 10)), ("on a metal", (9, 16, 18)))
PALE = "#B6BCC6"


def _leave(b, q):
    """The point where the line from the middle of the box b to the point q leaves the box."""
    x, y, w, h = b
    dx, dy = q[0] - x, q[1] - y
    t = min(w / 2 / abs(dx) if dx else 9e9, h / 2 / abs(dy) if dy else 9e9)
    return x + t * dx, y + t * dy


def the_map(c, colour, y0=0.0, arrows=True, numbers=True, strong=()):
    """The map of the volume. colour is a function that gives the colour of a way by its number, or None for a pale one. y0
    is the height of the lower edge. The families in strong stand in strong boxes."""
    b = {}
    for k, (x, y) in PLACES.items():
        b[k] = box(c, x, y + y0, 2.0 if k != "leaf" else 1.9, 0.66, FAMILY[k], strong=k in strong,
                   colour=INKS[0] if k in strong else "#6B7280")
    if not arrows:
        return b
    for start, end, ways, shift in ARROWS:
        inks = [colour(n) or PALE for n in ways]
        lit = [i for i in inks if i != PALE]
        ink, bold = (lit[0], 1.4) if lit else (PALE, 0.8)
        if start == end:
            x, y, _, h = b[start]
            x -= 0 if start == "alkyne" else 0.2
            s = 1 if start == "alkyne" else -1
            top = y + s * (h / 2 + 0.58)
            c.path([(x - 0.42, y + s * h / 2), (x - 0.42, top), (x + 0.42, top), (x + 0.42, y + s * (h / 2 + 0.3))], color=ink, width=bold)
            c.arrow((x + 0.42, y + s * (h / 2 + 0.34)), (x + 0.42, y + s * (h / 2 + 0.04)), color=ink, width=bold)
            spots = [(x, top)]
        else:
            p, q = _leave(b[start], b[end][:2]), _leave(b[end], b[start][:2])
            d = math.hypot(q[0] - p[0], q[1] - p[1])
            u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
            n = (-u[1], u[0])
            p = (p[0] + 0.05 * u[0] + shift * n[0], p[1] + 0.05 * u[1] + shift * n[1])
            q = (q[0] - 0.05 * u[0] + shift * n[0], q[1] - 0.05 * u[1] + shift * n[1])
            c.arrow(p, q, color=ink, width=bold)
            at = d * (0.5 if shift == 0 else 0.42) - 0.05
            spots = [(p[0] + (at + 0.42 * (k - (len(ways) - 1) / 2)) * u[0], p[1] + (at + 0.42 * (k - (len(ways) - 1) / 2)) * u[1])
                     for k in range(len(ways))]
        if numbers:
            for m, way_, i in zip(spots, ways, inks, strict=True):
                c.circle(m, 0.19, fill="white", color=i, width=0.9)
                c.text(m, str(way_), color=i, tick=True)
    return b


def cards(c, first, rows, top=8.95, high=1.77):
    """Cards of the milestone, one under the other. first is the number of the first card. A row has the molecules (names of
    records, or a tuple of name and size of a bond), and the partner: words, or the name of a record in a tuple of one."""
    for k, (mols, partner, more) in enumerate(rows):
        y = top - high * (k + 0.5)
        c.rounded_rect(0.1, y - high / 2 + 0.08, 13.35, y + high / 2 - 0.08, 0.14, color="light", width=0.8)
        c.circle((0.55, y), 0.27, fill=tint(INKS[0], 0.85), color=INKS[0], width=0.9)
        c.text((0.55, y), str(first + k), color=INKS[0])
        x = 1.15
        for i, m in enumerate(mols):
            name, bond = m if isinstance(m, tuple) else (m, 0.78)
            if i:
                words(c, x + 0.02, y, "and", "mutedtext", "right")
                x += 0.82
            x = mol(c, name, x, y, bond).box[2] + 0.12
        plus(c, 7.65, y)
        if isinstance(partner, tuple):
            mol(c, partner[0], 8.0, y, 0.78)
        elif more:
            words(c, 8.0, y + 0.24, partner, "ink", "right")
            words(c, 8.0, y - 0.24, more, "ink", "right")
        else:
            words(c, 8.0, y, partner, "ink", "right")
        way(c, 11.9, y, 0.7)
        words(c, 12.95, y, "?", "accent")


def answers(c, first, rows, top=8.95, high=1.77, wide=6.72):
    """Key drawings of the answers in two columns of five. A row has the molecules, and the words beside or under them."""
    for k, (mols, lines) in enumerate(rows):
        x0, y = 0.1 + wide * (k // 5), top - high * (k % 5 + 0.5)
        words(c, x0 + 0.24, y, str(first + k), INKS[0])
        x = x0 + 0.62
        for m in mols:
            name, bond = m if isinstance(m, tuple) else (m, 0.62)
            x = mol(c, name, x, y, bond).box[2] + 0.35
        for i, t in enumerate(lines):
            words(c, x - 0.1, y + 0.42 * ((len(lines) - 1) / 2 - i), t, "mutedtext", "right")
        if k % 5 < 4:
            c.segment((x0, y - high / 2), (x0 + wide - 0.25, y - high / 2), color="light", width=0.5)


__all__ = ["ARROWS", "ASK", "FAMILY", "GATES", "KINDS", "PALE", "PLACES", "answers", "box", "cards", "INKS", "RIGHT", "STRUT", "WRONG", "backward", "bent", "both", "cross", "grid", "hook", "middle", "mol", "page", "plus",
           "put", "ring", "state", "step", "the_map", "tint", "way", "words"]
