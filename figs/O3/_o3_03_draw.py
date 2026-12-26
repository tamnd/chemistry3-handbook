"""Shared drawing for the figures of Chapter 3 of O3: a molecule from its end, drops for the clouds of bonds, forks with three teeth,
and ethane in space. Words, axes, levels and bars come from Chapter 2.

    end(c, 2, 2, 60)                                     # ethane from the end, the back turned by 60 degrees
    drop(c, (2, 2), 90, 1.4, 0.4, FULL_INK)              # a full cloud that points up
"""

import math

import numpy as np
from _o3 import CENTRE, GREY, MODELS, POINT, STRUT, computed, hook, kill, leave, measured, model, page, tint, two
from _o3_02_draw import axes, balls, bar, bond_letters, frame, level, lines, rise, words
from _o3_03 import ETHANE
from _o3_ideas import box, card, link

from chb.figlib import BACK, FILL, FULL, elements, figure

FULL_INK, EMPTY_INK = "#1D4ED8", "#B45309"               # a full orbital and an empty one, in every figure of the chapter
FRONT, BEHIND = "#1F2937", "#6B7280"                     # the front end of a molecule and the back end
PUSH, LOAN = "#4C5FA8", "#8A6A2B"                        # the two parts of the hill


def way(angle):
    """The direction of a clock hand: 0 is up, and the angle grows with the clock."""
    a = math.radians(90 - angle)
    return np.array([math.cos(a), math.sin(a)])


def end(c, x, y, turn, front=("H", "H", "H"), back=("H", "H", "H"), r=0.5, reach=1.12, inks=None, thick=None, off=11, start=0):
    """A molecule from its end. The groups of the front stand at start, start + 120 and start + 240 with the clock, those of the back
    are turned by turn. A name in front or back may be empty, then no letters stand there, and None leaves out the line too. When the
    ends hide each other, the back is drawn off degrees farther, so that it can be seen. inks and thick are dicts from ("f", k) or
    ("b", k) to a colour and a width. Gives the places of the letters."""
    inks, thick, o, out = inks or {}, thick or {}, np.array([x, y], float), {}
    near = abs((turn + 60) % 120 - 60) < 9
    for side, groups, shift in (("b", back, turn + (off if near else 0)), ("f", front, 0)):
        if side == "f":
            c.circle(o, r, color=FRONT, width=1.3, fill="white", layer=3)
        for k, g in enumerate(groups):
            u = way(start + shift + 120 * k)
            out[side, k] = o + reach * u
            if g is None:
                continue
            first = 0 if side == "f" else r
            c.segment(o + first * u, o + (reach - (0.24 if g else 0)) * u, color=inks.get((side, k), FRONT if side == "f" else BEHIND),
                      width=thick.get((side, k), 1.6), layer=4 if side == "f" else 2)
            if g:
                words(c, *out[side, k], g, inks.get((side, k), FRONT if side == "f" else BEHIND))
    c.circle(o, 0.05, fill=FRONT, color=FRONT, width=0.5, layer=5)
    return out


def drop(c, p, angle, length, width, colour, k=0.72, sign="", layer=2, line=1.0, empty=False, at=0.66):
    """A drop-shaped cloud with its tip at p. angle is a clock angle. An empty one is only an outline with a pale fill."""
    p, d = np.asarray(p, float), way(angle)
    n = np.array([-d[1], d[0]])
    a = np.linspace(0, 2 * math.pi, 61)
    pts = p + (length * (1 - np.cos(a)) / 2)[:, None] * d + (width * np.sin(a) * np.sin(a / 2) ** 2 * 2)[:, None] * n
    c.polygon(pts, fill=tint(colour, 0.93 if empty else k), color=colour, width=line, layer=layer)
    if sign:
        words(c, *(p + at * length * d), sign, colour)


def oval(c, p, q, width, colour, k=0.72, layer=2, line=1.0):
    """A cloud round the bond from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = (q - p) / np.linalg.norm(q - p)
    n, m, h = np.array([-d[1], d[0]]), (p + q) / 2, np.linalg.norm(q - p) / 2
    a = np.linspace(0, 2 * math.pi, 61)
    c.polygon(m + (h * np.cos(a))[:, None] * d + (width * np.sin(a))[:, None] * n, fill=tint(colour, k), color=colour, width=line, layer=layer)


def full_bond(c, carbon, hydrogen, colour=FULL_INK, width=0.33, sign="+", layer=2, letters=True):
    """The full cloud of a C-H bond, from a little behind the carbon atom to a little behind the hydrogen atom."""
    p, q = np.asarray(carbon, float), np.asarray(hydrogen, float)
    d = (q - p) / np.linalg.norm(q - p)
    c.segment(p, q, color="ink", width=1.2, layer=layer + 1)
    oval(c, p - 0.08 * d, q + 0.3 * d, width, colour, layer=layer)
    if sign:
        words(c, *(p + 0.52 * (q - p) + 0.02 * d), sign, colour)


def empty_bond(c, carbon, hydrogen, colour=EMPTY_INK, back=1.15, layer=2, signs=True):
    """The empty partner of a C-H bond: a part round the hydrogen atom, a small one between the atoms with the other sign, and the large
    part behind the carbon atom."""
    p, q = np.asarray(carbon, float), np.asarray(hydrogen, float)
    d = (q - p) / np.linalg.norm(q - p)
    clock = 90 - math.degrees(math.atan2(d[1], d[0]))
    c.segment(p, q, color="ink", width=1.2, layer=layer + 1)
    drop(c, p, clock + 180, back, 0.42, colour, empty=True, layer=layer)
    drop(c, p, clock, 0.72, 0.24, colour, k=0.6, layer=layer)
    c.circle(q + 0.06 * d, 0.36, fill=tint(colour, 0.93), color=colour, width=1.0, layer=layer)
    if signs:
        words(c, *(p - 0.68 * back * d), "+", colour)
        words(c, *(p + 0.45 * d), "$-$", colour)


def fork(c, x, y, turn, colour, reach=1.6, wide=0.34, hub=0.42, layer=2, letters=None):
    """A fork with three teeth, seen from the end of its handle."""
    for k in range(3):
        u = way(turn + 120 * k)
        n = np.array([-u[1], u[0]]) * wide / 2
        o = np.array([x, y])
        tip = [o + reach * u + wide / 2 * (math.cos(a) * n * 2 / wide + math.sin(a) * u) for a in np.linspace(0, math.pi, 12)]
        c.polygon([o - n, *[p for p in reversed(tip)], o + n], fill=tint(colour, 0.45), color=colour, width=0.9, layer=layer)
        if letters:
            words(c, *(o + (reach + 0.42) * u), letters[k], colour)
    c.circle((x, y), hub, fill=tint(colour, 0.3), color=colour, width=0.9, layer=layer)


def ethane(turn, shape=ETHANE):
    """Ethane in space with the C-C bond along x, as atoms and bonds for `balls`. The front end is at the right."""
    cc, ch, hch = shape
    a = math.asin(math.sin(math.radians(hch / 2)) * 2 / math.sqrt(3))
    atoms, bonds = [("C", cc / 2, 0, 0), ("C", -cc / 2, 0, 0)], [(0, 1)]
    for s, t0 in ((1, 0), (-1, turn)):
        for k in range(3):
            t = math.radians(t0 + 120 * k)
            atoms.append(("H", s * (cc / 2 + ch * math.cos(a)), ch * math.sin(a) * math.cos(t), ch * math.sin(a) * math.sin(t)))
            bonds.append((0 if s > 0 else 1, len(atoms) - 1))
    return atoms, bonds


__all__ = ["BACK", "BEHIND", "CENTRE", "EMPTY_INK", "FILL", "FRONT", "FULL", "FULL_INK", "GREY", "LOAN", "MODELS", "POINT", "PUSH", "STRUT", "axes", "balls", "bar",
           "bond_letters", "box", "card", "computed", "drop", "elements", "empty_bond", "end", "ethane", "figure", "fork", "full_bond", "frame", "hook", "kill", "leave", "level", "lines", "link",
           "math", "measured", "model", "np", "oval", "page", "rise", "tint", "two", "way", "words"]
