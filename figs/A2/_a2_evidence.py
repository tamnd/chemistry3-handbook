"""The board of the detective for A2: cards with suspects, pins, threads, a file with its number, a clipping of a spectrum,
and the line that strikes a suspect out.

    a = card(c, 2, 3, 2.4, 1.6, name="propanone", number=1)
    b = card(c, 6, 3, 2.4, 1.6, name="oxetane", number=2, out=True)
    thread(c, a, b, "one bond")

The canvas is in centimetres (_a2.page). A card gives (x, y, w, h), so that `link` of _a2_ideas takes it too.
"""

import math

import numpy as np
from _a2 import GREY, OUT, STRUT, WITNESS, WRONG, sign, tint

from chb.figlib import molecules

CORK, PAPER, FILE = "#A16207", "#FFFFFF", "#B45309"


def board(c, x0, y0, x1, y1):
    """The wall on which the cards hang."""
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=CORK, width=1.0, fill=tint(CORK, 0.9))


def pin(c, x, y, colour=WRONG):
    """A pin that holds a card or a thread."""
    c.circle((x, y), 0.07, color=colour, fill=colour)


def card(c, x, y, w, h, name="", number=None, colour=GREY, out=False, strong=False, line=0.4, pinned=False):
    """A card with its middle at (x, y). name stands at its foot, as one string or a list of lines, and number in its upper
    left corner. out strikes the card out: it turns grey and gets a line from corner to corner. Gives (x, y, w, h)."""
    lines = [name] if isinstance(name, str) else list(name)
    lines = [t for t in lines if t]
    ink = OUT if out else colour
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, color=ink, width=1.6 if strong and not out else 0.8,
                   fill=tint(OUT, 0.88) if out else tint(colour, 0.85) if strong else PAPER)
    for k, t in enumerate(lines):
        c.text((x, y - h / 2 + 0.25 + line * (len(lines) - 1 - k)), STRUT + t, color="mutedtext" if out else "ink")
    if number is not None:
        c.text((x - w / 2 + 0.22, y + h / 2 - 0.24), STRUT + str(number), color="mutedtext" if out else ink)
    if pinned:
        pin(c, x, y + h / 2 - 0.12)
    if out:
        c.segment((x - w / 2, y - h / 2), (x + w / 2, y + h / 2), color=OUT, width=1.4)
    return x, y, w, h


def suspect(c, record, x, y, w, h, name="", number=None, out=False, bond=0.62, lift=0.0, **kw):
    """A card with the skeletal formula of a record in `structures/`, in the middle of the room above the name. record is the
    path of the file. lift moves the drawing up. Gives (x, y, w, h)."""
    lines = [name] if isinstance(name, str) else [t for t in name if t]
    line = kw.pop("line", 0.4)
    box = card(c, x, y, w, h, name, number, out=out, line=line, **kw)
    mol = molecules.structure(record)
    xy = np.asarray(mol.xy, float)
    mid = (xy.min(axis=0) + xy.max(axis=0)) / 2
    foot = 0.1 + line * len(lines) if lines and lines[0] else 0.0
    at = np.array([x, y + foot / 2 + lift]) + bond * (xy[0] - mid)
    molecules.skeletal(c, mol, at=tuple(at), bond=bond, color="muted" if out else None)
    return box


def thread(c, a, b, words="", colour=WRONG, sag=0.12, dash="solid", ends=None, side=1):
    """A thread from the card a to the card b, a little loose, with a pin at each end. ends are the two points when the
    threads do not go from middle to middle. words stand beside its middle."""
    p, q = ends or (a[:2], b[:2])
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    way = [(p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]) - 4 * sag * d * t * (1 - t) / 2) for t in np.linspace(0, 1, 25)]
    c.path(way, color=colour, width=1.1, dash=dash)
    pin(c, *p, colour)
    pin(c, *q, colour)
    if words:
        c.text(way[12], words, pos="above" if side > 0 else "below", color=colour, gap=3)


def file(c, x, y, w, h, label="", colour=FILE, tab=1.5):
    """A closed file with its lower left corner at (x, y) and its label on the tab. Gives the middle, the width and the
    height of the paper."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x + tab + 0.25, y + h), (x + tab, y + h + 0.42), (x + 0.12, y + h + 0.42), (x, y + h + 0.3)],
              color=colour, width=1.0, fill=tint(colour, 0.85))
    if label:
        c.text((x + 0.06 + tab / 2, y + h + 0.17), STRUT + label)
    return x + w / 2, y + h / 2, w, h


def clipping(c, who, x, y, w, h, lines, words=""):
    """A small spectrum on a slip of paper with its middle at (x, y), with the sign of its witness. lines are pairs (place,
    height), both from 0 to 1, with the place counted from the left; the infrared hangs from the top, the others stand."""
    ink = WITNESS[who]
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.05, color=ink, width=0.9, fill=PAPER)
    sign(c, who, x - w / 2 + 0.26, y + h / 2 - 0.25, 0.15)
    x0, x1 = x - w / 2 + 0.2, x + w / 2 - 0.2
    y0, y1 = y - h / 2 + (0.52 if words else 0.18), y + h / 2 - 0.5
    if who == "infrared":
        t = np.linspace(0, 1, 240)
        dip = sum(k * 0.018 ** 2 / ((t - p) ** 2 + 0.018 ** 2) for p, k in lines)
        c.path([(x0 + s * (x1 - x0), y1 - min(v, 1.0) * (y1 - y0)) for s, v in zip(t, dip, strict=True)], color=ink, width=1.1)
    else:
        c.segment((x0, y0), (x1, y0), color="ink", width=0.5)
        for p, k in lines:
            c.segment((x0 + p * (x1 - x0), y0), (x0 + p * (x1 - x0), y0 + k * (y1 - y0)), color=ink, width=2.2 if who == "mass" else 1.1)
    if words:
        c.text((x, y - h / 2 + 0.24), STRUT + words)
    return x, y, w, h


def stamp(c, x, y, words, colour=WRONG, w=None):
    """A stamp on a file, as "closed" or "not closed"."""
    w = w or 0.24 * len(words) + 0.5
    c.rounded_rect(x - w / 2, y - 0.28, x + w / 2, y + 0.28, 0.06, color=colour, width=1.8)
    c.text((x, y), STRUT + words, color=colour)


__all__ = ["CORK", "FILE", "board", "card", "clipping", "file", "pin", "stamp", "suspect", "thread"]
