"""Shared by the figures of O3: the page in centimetres, the colours of the volume, two pictures in equal frames, and points
that were measured beside lines that were drawn.

    page(c, 5.35, 3.0)
    left, right = two(c, 0.2, 0.3, 13.2, 6.6, ("model A", "model B"))      # equal frames, neutral colours
    kill(c, x, y)   leave(c, x, y)                                         # after the data came, and not before
    model(c, x, y)                                                         # the word for invented numbers

The group that comes in, the group that leaves and the carbon between them have the colours of O1 and O2. The models of a
reaction are A, B and C, each with its own line, so that a figure reads in grey too. No model is red or green, because no
model is right or wrong before the data came.
"""

import numpy as np

from chb.figlib import molecules, tint

IN, OUT, CENTRE = "#1D4ED8", "#B45309", "#0F6868"        # comes in, leaves, the carbon between them: as in O1 and O2
RICH, POOR = "#BE123C", "#1D4ED8"                        # many electrons, few electrons; always with a sign
HEAVY = "#86198F"                                        # a heavy atom, always with its mass number or with D
LEFT_OVER, RULED_OUT = "#0F6868", "#BE123C"              # what the data leave, what they rule out: a hook and a cross
MODELS = {"A": "#4C5FA8", "B": "#8A6A2B", "C": "#6B4E8A"}
LINES = {"A": "solid", "B": "dashed", "C": "dash dot"}
POINT = "#1F2937"                                        # a measured point is full, a computed one is open
GREY = "#6B7280"
STRUT = r"\strut "                                       # keeps the words of a row on one line
PT = 2.54 / 72.27


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def cross(c, x, y, r=0.16, colour=RULED_OUT, width=1.6):
    """The mark of a drawing or a model that is ruled out."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=LEFT_OVER, width=1.8):
    """The mark of a drawing that is right, or of a model that is left."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


def kill(c, x, y, words="ruled out", pos="right"):
    """The cross with its words. It stands in a figure only where the data stand too."""
    cross(c, x, y)
    if words:
        c.text((x + (0.24 if pos == "right" else -0.24), y), STRUT + words, pos=pos, color=RULED_OUT, gap=1)


def leave(c, x, y, words="left", pos="right"):
    """The hook with its words: the data agree with this model. The word is never "proved"."""
    hook(c, x, y)
    if words:
        c.text((x + (0.28 if pos == "right" else -0.28), y), STRUT + words, pos=pos, color=LEFT_OVER, gap=1)


def model(c, x, y, words="model", pos="left"):
    """The word "model" for a figure with invented numbers, with its right end at (x, y)."""
    c.text((x, y), STRUT + words, pos=pos, color="mutedtext", gap=0)


def tag(c, letter, x, y, r=0.26):
    """The letter of a model in a ring, in its colour."""
    c.circle((x, y), r, fill=tint(MODELS[letter], 0.86), color=MODELS[letter], width=1.2)
    c.text((x, y), r"\textbf{" + letter + "}", color=MODELS[letter])


def two(c, x, y, width, height, titles, between=0.5, colour=GREY, n=None):
    """Equal frames beside each other, with neutral lines and a title over each. Gives the lower left corner and the size of
    each frame as (x, y, w, h)."""
    n = n or len(titles)
    w = (width - (n - 1) * between) / n
    out = []
    for k, t in enumerate(titles):
        left = x + k * (w + between)
        c.rounded_rect(left, y, left + w, y + height, 0.12, color=colour, width=0.8)
        if t:
            c.text((left + w / 2, y + height), STRUT + t, pos="above", gap=2)
        out.append((left, y, w, height))
    return out


def measured(c, x, y, error=None, colour=POINT, r=0.075, scale=1.0):
    """A measured point, with a bar for its error. scale is the length of one unit of the error on the page."""
    if error:
        e = error * scale
        c.segment((x, y - e), (x, y + e), color=colour, width=0.8)
        for s in (-1, 1):
            c.segment((x - 0.08, y + s * e), (x + 0.08, y + s * e), color=colour, width=0.8)
    c.circle((x, y), r, fill=colour, color=colour, width=0.6)


def computed(c, x, y, colour=POINT, r=0.075):
    """A computed point: open."""
    c.circle((x, y), r, fill="white", color=colour, width=0.9)


def bent(c, p, q, rise=0.55, colour="accent", half=False, width=0.9):
    """A curved arrow from p to q that rises to the left of the way (a negative rise is the other side). half is the hook of
    one electron. It is for the sign by itself: the arrows of a real step come from mechanisms/."""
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


def put(c, draw, x, y):
    """A drawing with its left side at x and its middle at y. draw(c, at) draws it and gives the molecules.Drawn."""
    return molecules._place(c, x, y, draw)


def state(c, record, k, x, y, **kw):
    """The state k of a mechanism with its left side at x and its middle at y. Gives the drawing, and a function from the
    number of an atom in the record to its place."""
    d = put(c, lambda cc, p: molecules.state(cc, record, k, p, **kw), x, y)
    index = record.states[k - 1].index
    return d, lambda n: d.atom(index[n] + 1)


def pair_of_ions(c, x, y, kind, r=0.42, plus="R", minus="X"):
    """The three drawings of a pair of ions, the same in Chapters 11 and 14, with the middle at (x, y): "contact", "solvent"
    (a layer of solvent between) or "free". Gives the half width of the drawing."""
    gap = {"contact": 0.0, "solvent": 2.4 * r, "free": 5.6 * r}[kind]
    d = r + gap / 2
    for s, name, sign, ink in ((-1, plus, "+", POOR), (1, minus, r"-", RICH)):
        c.circle((x + s * d, y), r, fill=tint(ink, 0.86), color=ink, width=1.1)
        c.text((x + s * d, y), "$\\mathrm{" + name + "}^{" + sign + "}$", color=ink)
    small = 0.42 * r
    spots = []
    if kind == "solvent":
        spots = [(x, y + k * 2.3 * small) for k in (-1, 0, 1)]
    if kind == "free":
        for s in (-1, 1):
            spots += [(x + s * d + 1.62 * r * np.cos(a), y + 1.62 * r * np.sin(a)) for a in np.arange(6) * np.pi / 3 + np.pi / 6]
    for p in spots:
        c.circle(p, small, fill=tint(GREY, 0.8), color=GREY, width=0.6)
    return d + (1.62 * r + small if kind == "free" else r)


__all__ = ["CENTRE", "GREY", "HEAVY", "IN", "LEFT_OVER", "LINES", "MODELS", "OUT", "POINT", "POOR", "PT", "RICH", "RULED_OUT", "STRUT",
           "bent", "both", "computed", "cross", "hook", "kill", "leave", "measured", "model", "page", "pair_of_ions", "put", "state", "tag",
           "tint", "two"]
