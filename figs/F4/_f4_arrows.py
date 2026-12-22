"""The arrows of F4, Chapter 7, in one style, so that a sign looks the same in each figure of the chapter.

    arrow(c, "both-ways", (x, y), 1.2)      the sign with its left end at (x, y), 1.2 cm long

The canvas is in centimetres (_f4_tags.page). The curved arrows of a real step come from a record in mechanisms/ and not
from here; `bent` is for the sign by itself, and for a wrong arrow, which no record can hold.
"""

import numpy as np

from chb.figlib import molecules

INK = "accent"
WRONG = "#BE123C"
PT = 2.54 / 72.27


def _line(c, pts, colour, width):
    c.path(pts, color=colour, width=width)


def bent(c, p, q, rise=0.55, colour=INK, half=False, width=0.9):
    """A curved arrow from p to q that rises to one side (a negative rise is the other side). half is a hook."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    n = np.array([-(q - p)[1], (q - p)[0]]) / np.linalg.norm(q - p)
    a, b = p + 0.15 * (q - p) + 1.33 * rise * n, q - 0.15 * (q - p) + 1.33 * rise * n
    t = np.linspace(0, 1, 28)[:, None]
    pts = (1 - t) ** 3 * p + 3 * (1 - t) ** 2 * t * a + 3 * (1 - t) * t ** 2 * b + t ** 3 * q
    molecules._tipped(c, pts, colour, width=width, half=half)
    return pts


def both(c, p, length, colour="ink", back=None, width=0.8):
    """Two half arrows, one to the right and one to the left. back is the length of the lower one."""
    x, y = p
    back = length if back is None else back
    e, tip, high = 1.7 * PT, 4.4 * PT, 2.6 * PT
    left = x + (length - back) / 2 if back < length else x
    top = x + (back - length) / 2 if back > length else x
    _line(c, [(top, y + e), (top + length, y + e), (top + length - tip, y + e + high)], colour, width)
    _line(c, [(left + back, y - e), (left, y - e), (left + tip, y - e - high)], colour, width)


def backward(c, p, length, colour="ink", width=0.8):
    """The open double arrow of a question that is asked backward."""
    x, y = p
    e = 1.7 * PT
    head = 7 * PT
    for s in (1, -1):
        _line(c, [(x, y + s * e), (x + length - 0.62 * e / (4.2 * PT) * head, y + s * e)], colour, width)
    _line(c, [(x + length - head, y + 4.2 * PT), (x + length, y), (x + length - head, y - 4.2 * PT)], colour, width)


def crossed(c, p, q, colour="ink", width=1.0):
    """The older arrow of a dipole: the tip at the negative end, and a cross at the positive end."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]])
    c.path([p, q], color=colour, width=width, arrow="->")
    m = p + 4.5 * PT * u
    c.path([m + 3 * PT * n, m - 3 * PT * n], color=colour, width=width)


def arrow(c, kind, p, length=1.2, colour="ink", width=0.8):
    """One of the signs with its left end at p. The kinds are those of the chapter."""
    x, y = p
    end = (x + length, y)
    if kind in ("one-way", "dipole", "metal"):
        c.path([p, end], color=colour, width=width, arrow="->")
    elif kind in ("resonance", "length"):
        c.path([p, end], color=colour, width=width, arrow="<->")
    elif kind == "both-ways":
        both(c, p, length, colour, width=width)
    elif kind == "backward":
        backward(c, p, length, colour, width)
    elif kind in ("curved", "hook"):
        bent(c, (x + 0.1 * length, y - 0.1), (x + 0.9 * length, y - 0.1), 0.32 * length, colour, kind == "hook", width)
    elif kind == "crossed":
        crossed(c, p, end, colour, width)
    else:
        raise ValueError(f"no arrow {kind!r}")


def put(c, record, k, x, y, **kw):
    """The state k of a mechanism with its left side at x and its middle at y. Gives the drawing and the place of an atom."""
    d = molecules._place(c, x, y, lambda cc, p: molecules.state(cc, record, k, p, **kw))
    index = record.states[k - 1].index
    return d, lambda n: d.atom(index[n] + 1)


def outer(mol):
    """The outer electrons of a drawing: those that its atoms bring, and those of its charge."""
    return sum({"H": 1, "C": 4, "N": 5, "O": 6, "F": 7, "Cl": 7}[s] * n for s, n in mol.counts.items()) - mol.charge


__all__ = ["INK", "PT", "WRONG", "arrow", "backward", "bent", "both", "crossed", "outer", "put"]
