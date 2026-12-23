"""Shared by the figures of O1: the page in centimetres, the colours of the volume, and the signs for right and wrong.

The group that comes in, the group that leaves and the carbon between them have one colour each on every page. A letter or
a line repeats each colour, so that a figure reads in grey too.
"""

import numpy as np

from chb.figlib import molecules, tint

IN, OUT, CENTRE = "#1D4ED8", "#B45309", "#0F6868"        # comes in, leaves, the carbon between them
RICH, POOR = "#BE123C", "#1D4ED8"                        # many electrons, few electrons; always with a sign
RIGHT, WRONG = "#0F6868", "#BE123C"
STRUT = r"\strut "                                       # keeps the words of a row on one line
PT = 2.54 / 72.27


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def cross(c, x, y, r=0.16, colour=WRONG, width=1.6):
    """The mark of a wrong drawing."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=1.8):
    """The mark of a right drawing."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


def bent(c, p, q, rise=0.55, colour="accent", half=False, width=0.9, dash=None):
    """A curved arrow from p to q that rises to the left of the way (a negative rise is the other side). half is the hook of
    one electron. It is for the sign by itself and for a wrong arrow: the arrows of a real step come from mechanisms/."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    n = np.array([-(q - p)[1], (q - p)[0]]) / np.linalg.norm(q - p)
    a, b = p + 0.15 * (q - p) + 1.33 * rise * n, q - 0.15 * (q - p) + 1.33 * rise * n
    t = np.linspace(0, 1, 28)[:, None]
    pts = (1 - t) ** 3 * p + 3 * (1 - t) ** 2 * t * a + 3 * (1 - t) * t ** 2 * b + t ** 3 * q
    molecules._tipped(c, pts, colour, width=width, half=half)
    return pts


def both(c, p, length, back=None, colour="ink", width=0.8):
    """The sign of a balance with its left end at p. back is the length of the lower arrow, for a balance to one side."""
    x, y = p
    back = length if back is None else back
    e, tip, high = 1.7 * PT, 4.4 * PT, 2.6 * PT
    left, top = x + max(0.0, length - back) / 2, x + max(0.0, back - length) / 2
    c.path([(top, y + e), (top + length, y + e), (top + length - tip, y + e + high)], color=colour, width=width)
    c.path([(left + back, y - e), (left, y - e), (left + tip, y - e - high)], color=colour, width=width)


def backward(c, p, length, colour="ink", width=0.8):
    """The open double arrow "could be made from", with its left end at p."""
    x, y = p
    e, head = 1.7 * PT, 7 * PT
    for s in (1, -1):
        c.path([(x, y + s * e), (x + length - 0.62 * e / (4.2 * PT) * head, y + s * e)], color=colour, width=width)
    c.path([(x + length - head, y + 4.2 * PT), (x + length, y), (x + length - head, y - 4.2 * PT)], color=colour, width=width)


def put(c, draw, x, y):
    """A drawing with its left side at x and its middle at y. draw(c, at) draws it and gives the molecules.Drawn."""
    return molecules._place(c, x, y, draw)


def state(c, record, k, x, y, **kw):
    """The state k of a mechanism with its left side at x and its middle at y. Gives the drawing, and a function from the
    number of an atom in the record to its place."""
    d = put(c, lambda cc, p: molecules.state(cc, record, k, p, **kw), x, y)
    index = record.states[k - 1].index
    return d, lambda n: d.atom(index[n] + 1)


__all__ = ["CENTRE", "IN", "OUT", "POOR", "PT", "RICH", "RIGHT", "STRUT", "WRONG", "backward", "bent", "both", "cross", "hook",
           "page", "put", "state", "tint"]
