"""Shared by the figures of O2, Chapter 2: molecules by the names of their records, states of a mechanism, glasses with dots,
and the numbers of the chapter.

The hydration constants are those of data/O2/hydration-constants (Doussin and Monod 2013), at 25 °C. A full dot is always a
hydrate, and an open ring is always a molecule with C=O.

Left out of the figures of this chapter, on purpose: a way to make or free hydrogen cyanide, amounts, times and temperatures of a
reaction, and the substances of the lists of docs/plan/volumes/O2.md.
"""

import dataclasses
import math

import numpy as np
from _o2 import CENTRE, IN, MOVES, OUT, PT, RIGHT, ROUTE, STRUT, TRAFFIC, WRONG, bent, both, corner, cross, hook, move, page, put, tint, word
from _o2_numbers import HYDRATION, R, height, share

from chb import molecule
from chb.figlib import FULL, figure, models, molecules
from chb.figlib.tikz import Canvas

GREY = "#6B7280"
OLD, NEW = "#B45309", "#1D4ED8"              # the oxygen atom that was in C=O, and the one that came in
SUGAR = "#86198F"
K = HYDRATION | {"propanal": 0.85, "2-methylpropanal": 0.50, "2,2-dimethylpropanal": 0.23, "butane-2,3-dione": 2.0, "pyruvate ion": 0.06}
RT = R * 298.15


def mol(name):
    return molecules.structure(f"structures/{name}.yaml")


def turned(m, degrees):
    """The same molecule with its drawing turned counterclockwise. The hands stay, because the wedges follow from the places."""
    a = math.radians(degrees)
    return dataclasses.replace(m, xy=[(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in m.xy])


def flipped(m):
    """The mirror image of a drawing, left for right. Only for a molecule without a hand."""
    return dataclasses.replace(m, xy=[(-x, y) for x, y in m.xy])


def mid(c, draw, x, y):
    """A drawing with the middle of its box at (x, y). draw(c, at) gives the molecules.Drawn."""
    b = draw(Canvas(), (0.0, 0.0)).box
    return draw(c, (x - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2))


def sk(c, name, x, y, bond=0.66, left=False, turn=0, bare=(), **kw):
    """The skeletal formula of a record with its middle at (x, y), or its left side at x. bare are atoms whose hydrogens are not
    written, for full_oh."""
    m = mol(name) if isinstance(name, str) else name
    m = turned(m, turn) if turn else m
    if bare:
        m = dataclasses.replace(m, atoms=[dataclasses.replace(a, h=0) if n in bare else a for n, a in enumerate(m.atoms, 1)])
        m._free = lambda i: 0  # else the missing hydrogen would be drawn as an unpaired electron
    return (put if left else mid)(c, lambda cc, p: molecules.skeletal(cc, m, p, bond=bond, **kw), x, y)


def st(c, record, k, x, y, bond=0.72, left=False, **kw):
    """The state k of a mechanism with its middle at (x, y), or its left side at x. Gives the drawing, and a function from the
    number of an atom to its place."""
    d = (put if left else mid)(c, lambda cc, p: molecules.state(cc, record, k, p, bond=bond, **kw), x, y)
    index = record.states[k - 1].index
    return d, lambda n: d.atom(index[n] + 1)


def place(m, n, turn, tilt, scale, at):
    """The place on the page of atom n (from 1) in a drawing of models.molecule with the same turn, tilt, scale and middle."""
    q = models.view(np.asarray(molecule.solid(m)[1], float)[n - 1], turn, tilt)
    f = models.EYE / (models.EYE - q[2])
    return at[0] + scale * f * q[0], at[1] + scale * f * q[1]


def record(name):
    return molecules.mechanism(f"mechanisms/{name}.yaml")


def ce(text):
    """A formula in upright letters, as TeX math: ce("CH3CH(OH)2"), ce("H3O+"). A sign at the end is the charge."""
    text, q = (text[:-1], text[-1]) if text[-1] in "+-" else (text, "")
    text = "".join(f"_{{{s}}}" if s.isdigit() else "{=}" if s == "=" else "{-}" if s == "-" else s for s in text)
    return r"$\mathrm{" + text + "}" + (f"^{{{q}}}" if q else "") + "$"


def ring(c, p, colour, r=0.24, width=1.1):
    c.circle(tuple(p), r, color=colour, width=width, fill=None)


def full(c, p, r=0.2, colour="ink"):
    """A full disc with a white O: an oxygen atom with a mark."""
    c.circle(tuple(p), r, color=colour, width=0.6, fill=colour, layer=4)
    c.text(tuple(p), r"\textbf{O}", color="white")


def full_oh(c, p, side=1, colour="ink"):
    """The same mark for an OH group whose O is at p. side is +1 when the H is at the right of the O and -1 at the left. Draw the
    molecule with this atom under bare: letters always lie above lines, so nothing can cover its own H."""
    x, y = p
    full(c, p, colour=colour)
    c.text((x + 0.21 * side, y), STRUT + r"$\mathrm{H}$", pos="right" if side > 0 else "left", gap=0, color=colour)


def balance(c, x, y0, y1):
    """The sign of a balance that stands upright between y0 and y1: two half arrows, down at the left and up at the right."""
    for u, a, b, s in ((x - 0.07, y1, y0, 1), (x + 0.07, y0, y1, -1)):
        c.polyline([(u, a), (u, b)], color="ink", width=0.9)
        c.polyline([(u, b), (u - 0.13 * s, b + 0.2 * s)], color="ink", width=0.9)


def dots(c, x, y, many, changed, across, step=0.26, r=0.085, colour=CENTRE):
    """Dots in rows from the lower left one at (x, y): the first `changed` of them are full, the others are rings."""
    for i in range(many):
        p = (x + step * (i % across), y + step * (i // across))
        if i < changed:
            c.circle(p, r, color=colour, width=0.6, fill=colour)
        else:
            c.circle(p, r, color="ink", width=0.8, fill="white")


def mixed(many, changed):
    """An order of `many` places in which the `changed` ones are spread evenly."""
    return [int((i + 1) * changed / many) > int(i * changed / many) for i in range(many)]


def glass(c, x, y, w, h, level=0.88):
    """A plain glass with its floor from x to x + w at y, h high, with a clear liquid."""
    c.polygon([(x, y + 0.02), (x + w, y + 0.02), (x + w, y + level * h), (x, y + level * h)], fill=tint("#1D4ED8", 0.93), color=None)
    c.path([(x - 0.08, y + h), (x, y + h - 0.1), (x, y), (x + w, y), (x + w, y + h - 0.1), (x + w + 0.08, y + h)], color="ink", width=1.0)
    c.segment((x, y + level * h), (x + w, y + level * h), color="muted", width=0.6)


def say(c, x, y, *lines, pos="center", colour="ink", lead=0.4, size="small"):
    """Lines of words, the first one at (x, y)."""
    for i, t in enumerate(lines):
        c.text((x, y - i * lead), t if t.startswith("$") else STRUT + t, pos=pos, color=colour, gap=0, size=size)


def card(c, x0, y0, x1, y1, colour=GREY, fill="white", width=0.8, r=0.12):
    c.rounded_rect(x0, y0, x1, y1, r, color=colour, width=width, fill=fill)


def tag(c, x, y, text, colour="ink"):
    """A letter or a number in a small circle, the name of a frame."""
    c.circle((x, y), 0.23, color=colour, width=0.9, fill="white")
    c.text((x, y), r"\textbf{" + text + "}", color=colour)


def sign(c, x, y, kind="->", length=0.9, above="", below=""):
    """The arrow of a reaction with its middle at (x, y)."""
    molecules.reaction_arrow(c, (x - length / 2, y), kind, length, above, below)


def number(v, digits=2):
    """A number with a sign, as TeX math."""
    return f"${v:+.{digits}f}$"


__all__ = ["CENTRE", "FULL", "GREY", "HYDRATION", "IN", "K", "MOVES", "NEW", "OLD", "OUT", "PT", "R", "RIGHT", "ROUTE", "RT", "STRUT", "SUGAR",
           "TRAFFIC", "WRONG", "balance", "bent", "both", "card", "ce", "corner", "cross", "dots", "figure", "flipped", "full", "full_oh", "glass", "height", "hook", "math", "mid",
           "mixed", "mol", "molecules", "move", "np", "number", "page", "place", "put", "record", "ring", "say", "share", "sign", "sk", "st", "tag",
           "tint", "turned", "word"]
