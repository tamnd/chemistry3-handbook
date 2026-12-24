"""Shared by the figures of B1: the page in centimetres, the four colours of the groups, the colours of the families, a chain of
beads, a bar for the scale and the outline of a folded protein.

The four colours mean groups of side chains and nothing else. Each has a sign that repeats it, so that a figure reads in grey too:

    badge(c, "oily", 2.0, 3.0)               # ochre with a drop
    key(c, 1.0, 0.5)                         # the four badges with their words, in one row
    chain(c, points, ["oily", "plus", ...])  # beads on a line, each with its sign

    scalebar(c, 1.0, 0.6, 2.0, "10 nm")
    blob(c, 5.0, 4.0, 1.2, seed=3)           # a folded protein as an outline
"""

import math

import numpy as np

from chb.figlib import tint

OILY, POLAR, PLUS, MINUS, NONE = "#B45309", "#4D7C0F", "#1D4ED8", "#BE123C", "#6B7280"
GROUPS = {"oily": OILY, "polar": POLAR, "plus": PLUS, "minus": MINUS, "none": NONE}       # none: glycine, or a group not yet known
SAY = {"oily": "oily", "polar": "polar", "plus": "positive", "minus": "negative", "none": "glycine"}
PROTEIN, RNA, LIPID, DNA, WATER, REST = "#0F6868", "#86198F", "#CA8A04", "#1E3A8A", "#7DB7E8", "#6B7280"
FAMILIES = {"protein": PROTEIN, "RNA": RNA, "lipid": LIPID, "DNA": DNA, "water": WATER, "the rest": REST}
RIGHT, WRONG = "#0F6868", "#BE123C"
STRUT = r"\strut "                                       # keeps the words of a row on one line
PT = 2.54 / 72.27


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def _drop(x, y, r):
    """A drop with its tip up: a circle of radius 0.62 r and the two lines that touch it from the tip."""
    s, low = 0.62 * r, y - 0.3 * r
    a = math.degrees(math.asin(s / (y + r - low)))
    t = np.radians(np.linspace(180 - a, 360 + a, 28))
    return [(x, y + r)] + [(x + s * math.cos(u), low + s * math.sin(u)) for u in t]


def badge(c, kind, x, y, r=0.2, sign=True):
    """The sign of a group in a disc of radius r: a drop, a dot, a plus or a minus. "none" is an empty disc."""
    colour = GROUPS[kind]
    c.circle((x, y), r, fill=tint(colour, 0.8), color=colour, width=1.0)
    if not sign or kind == "none":
        return
    q = 0.55 * r
    if kind == "oily":
        c.polygon(_drop(x, y, 1.15 * q), fill=colour, color=None)
    elif kind == "polar":
        c.circle((x, y), 0.55 * q, fill=colour, color=None)
    else:
        c.segment((x - q, y), (x + q, y), color=colour, width=1.5)
        if kind == "plus":
            c.segment((x, y - q), (x, y + q), color=colour, width=1.5)


def key(c, x, y, kinds=("oily", "polar", "plus", "minus"), step=2.4, r=0.2, words=None):
    """The badges with their words in one row, the first with its middle at (x, y)."""
    for k, kind in enumerate(kinds):
        badge(c, kind, x + k * step, y, r)
        c.text((x + k * step + r, y), STRUT + (words or SAY)[kind], pos="right", color="mutedtext", gap=3)


def chain(c, points, kinds, r=0.2, line="muted", width=1.6, ends=None):
    """A chain of beads: a line through the points and a badge at each. ends is a pair of words for the first and the last bead."""
    pts = np.asarray(points, float)
    if len(pts) != len(kinds):
        raise ValueError(f"{len(pts)} points for {len(kinds)} beads")
    c.path(pts, color=line, width=width)
    for (x, y), kind in zip(pts, kinds):
        badge(c, kind, x, y, r)
    for k, n, words in ((0, 1, ends[0]), (-1, -2, ends[1])) if ends else ():
        d = pts[k] - pts[n]
        c.text(pts[k] + r * d / np.linalg.norm(d), words, pos=math.degrees(math.atan2(d[1], d[0])), color="mutedtext", gap=3)


def scalebar(c, x, y, length, words, colour="ink", above=True):
    """A bar of the given length in centimetres with its left end at (x, y), with feet and with what it stands for."""
    c.segment((x, y), (x + length, y), color=colour, width=1.4)
    for u in (x, x + length):
        c.segment((u, y - 0.08), (u, y + 0.08), color=colour, width=1.4)
    c.text((x + length / 2, y), words, pos="above" if above else "below", color=colour, gap=3)


def outline(x, y, r, seed=1, rough=0.13, n=72):
    """The points of the outline of a folded protein: a circle of radius r with waves 2 to 6. The same seed gives the same shape,
    and the area is that of the circle."""
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    s = np.ones(n)
    for k in range(2, 7):
        s += rough * rng.uniform(0.4, 1.0) / math.sqrt(k) * np.cos(k * t + rng.uniform(0, 2 * math.pi))
    s *= r / math.sqrt(np.mean(s ** 2))
    return np.stack([x + s * np.cos(t), y + s * np.sin(t)], axis=1)


def blob(c, x, y, r, seed=1, colour=PROTEIN, k=0.7, width=0.9, rough=0.13):
    """A folded protein as an outline of mean radius r. Gives the points."""
    pts = outline(x, y, r, seed, rough)
    c.polygon(pts, fill=tint(colour, k), color=colour, width=width)
    return pts


def cross(c, x, y, r=0.16, colour=WRONG, width=1.6):
    """The mark of a wrong drawing."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=1.8):
    """The mark of a right drawing."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


__all__ = ["DNA", "FAMILIES", "GROUPS", "LIPID", "MINUS", "NONE", "OILY", "PLUS", "POLAR", "PROTEIN", "PT", "REST", "RIGHT", "RNA", "SAY", "STRUT",
           "WATER", "WRONG", "badge", "blob", "chain", "cross", "hook", "key", "outline", "page", "scalebar", "tint"]
