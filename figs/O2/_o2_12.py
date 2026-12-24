"""Shared by the figures of O2, Chapter 12 "Amines": a molecule by its middle, a nitrogen atom with a number of chains, noses, plates and cards.

    d = mole(c, "butan-1-amine", 3.0, 2.0, 0.6)              # a record of structures/ with the middle of its drawing at (3, 2)
    mark(c, d, 5)                                            # a coloured ring round atom 5 of the record

All places are in centimetres. A number of a partner comes from data/O2/anilinium (`PARTNER`, `GUESTS`), so that it is typed once. A share is computed
with `free(partner, ph)`. The colours: a lone pair and the atom that has it are violet, a proton and a plus charge are brown.
"""

import csv
import math
import os

import numpy as np
from _o2 import CENTRE, IN, OUT, RICH, RIGHT, STRUT, TRAFFIC, WRONG, bent, both, cross, hook, page, state, tint

from chb.figlib import molecules
from chb.figlib import physics as pl
from chb.figlib.tikz import FILL, MARK

PAIR, PROTON = "#86198F", "#B45309"                   # a lone pair and its atom; a proton that came, and the plus charge
WATER, FAT, FLESH, LEMON = "#1D4ED8", "#B45309", "#BE123C", "#A16207"
SINGLE, RING, BUSY = "#0F6868", "#1D4ED8", "#BE123C"   # three groups of bases


def _table(name):
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "O2", "anilinium", "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


PARTNER = {"ammonia": 9.25}                           # ammonia: Volume P2; it is not in the table
for _r in _table("partners"):
    PARTNER.setdefault(_r["base"], float(_r["pKa"]))
GUESTS = {}
for _r in _table("guests"):
    GUESTS.setdefault((_r["guest"], _r["place"]), {})[_r["ring"]] = float(_r["pKa"])
UNUSED = (("NO2", "across"), ("NH2", "across"))       # the two guests that the line of the lab does not use


def free(partner, ph):
    """The share of an amine that has no proton."""
    return 1 / (1 + 10 ** (np.asarray(partner, float) - ph))


def line():
    """The best line through the eight guests of the lab: slope and height at zero."""
    on = [(p["benzoic acid"], p["aniline"]) for g, p in GUESTS.items() if g not in UNUSED]
    b, a = np.polyfit([x for x, _ in on], [y for _, y in on], 1)
    return float(b), float(a)


def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def lines(c, x, y, rows, colour="ink", pos="center", leading=0.42):
    """Words on more than one line, with their middle at the height y."""
    for k, t in enumerate(rows):
        words(c, x, y + leading * ((len(rows) - 1) / 2 - k), t, colour, pos)


def panel(c, x0, y0, x1, y1, colour="muted", k=0.94, width=0.8, r=0.12, dash="solid"):
    c.rounded_rect(x0, y0, x1, y1, r, fill=tint(colour, k), color=colour, width=width, layer=FILL, dash=dash)


def tag(c, x, y, letter, colour="ink", r=0.24):
    """A letter in a small circle, for the parts of a question."""
    c.circle((x, y), r, color=colour, fill="white", width=0.9)
    c.text((x, y), r"\textbf{" + letter + "}", color=colour)


def way(c, x, y, length=0.9, colour="ink", above="", below=""):
    """The arrow of a reaction with its left end at x, and words over and under it."""
    c.path([(x, y), (x + length, y)], color=colour, width=0.9, arrow="->")
    if above:
        words(c, x + length / 2, y + 0.32, above, colour)
    if below:
        words(c, x + length / 2, y - 0.32, below, colour)


def resonance(c, x, y, length=0.9, colour="ink", width=1.0):
    """The double-headed arrow between two drawings of one molecule, with its left end at x."""
    c.path([(x, y), (x + length, y)], color=colour, width=width, arrow="<->")


def corners(x, y, n, bond=0.8, start=90.0):
    """The corners of a ring with its middle at (x, y). Corner 0 is at start degrees, and the numbers go round with the clock."""
    r = bond / (2 * math.sin(math.pi / n))
    return [np.array([x + r * math.cos(math.radians(start - 360 * k / n)), y + r * math.sin(math.radians(start - 360 * k / n))]) for k in range(n)]


def bond(c, p, q, order=1, inside=None, cut=(0.0, 0.0), colour="ink", width=1.1, gap=0.12):
    """A bond from p to q. A double bond has its second line on the side of the point inside, or two even lines when inside is None.
    cut is the free room for a letter at each end."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    v = np.array([-u[1], u[0]])
    a, b = p + cut[0] * u, q - cut[1] * u
    if order == 1:
        c.path([a, b], color=colour, width=width)
    elif inside is None:
        for s in (0.5, -0.5):
            c.path([a + s * gap * v, b + s * gap * v], color=colour, width=width)
    else:
        s = gap if (np.asarray(inside, float) - p) @ v > 0 else -gap
        short = 0.13
        c.path([a, b], color=colour, width=width)
        c.path([a + s * v + (0 if cut[0] else short) * u, b + s * v - (0 if cut[1] else short) * u], color=colour, width=width)


def sticks(c, x, y, n, doubles=(), letters=None, bondlength=0.8, start=90.0, colour="ink", width=1.1, tints=None, fill=None, hydrogens=(), pairs=None, colours=None,
           lift=0.40):
    """A ring with sticks. doubles are the corners at which a double bond starts (to the next corner with the clock). letters are the atoms that are no
    carbon. hydrogens are the corners with an H beside the letter, outwards. fill is the colour of the area. Gives the corners."""
    p = corners(x, y, n, bondlength, start)
    letters, colours = letters or {}, colours or {}
    mid = np.array([x, y])
    if fill:
        c.polygon(p, fill=tint(fill, 0.8), color=None, layer=FILL)
    for k in range(n):
        m = (k + 1) % n
        bond(c, p[k], p[m], 2 if k in doubles else 1, mid, (0.2 if k in letters else 0, 0.2 if m in letters else 0), colour, width)
    for k, t in letters.items():
        words(c, *p[k], rf"$\mathrm{{{t}}}$", colours.get(k, colour))
    for k in hydrogens:
        u = (p[k] - mid) / np.linalg.norm(p[k] - mid)
        words(c, *(p[k] + (lift if abs(u[1]) > 0.5 else 0.33) * u), r"$\mathrm{H}$", colours.get(k, colour))
    return p


def out(c, p, mid, text, length=0.55, colour="ink", room=0.22, width=1.1, turn=0.0, cut=0.0):
    """A bond from the corner p away from the point mid, with the letters text at its end. Gives the place of the letters."""
    p, mid = np.asarray(p, float), np.asarray(mid, float)
    u = (p - mid) / np.linalg.norm(p - mid)
    a = math.radians(turn)
    u = np.array([u[0] * math.cos(a) - u[1] * math.sin(a), u[0] * math.sin(a) + u[1] * math.cos(a)])
    c.path([p + cut * u, p + length * u], color=colour, width=width)
    q = p + (length + room) * u
    words(c, *q, rf"$\mathrm{{{text}}}$", colour)
    return q


def dots(c, p, mid, away=0.3, colour=PAIR, spread=0.09, r=0.05):
    """A lone pair as two dots, outside of the corner p."""
    p, mid = np.asarray(p, float), np.asarray(mid, float)
    u = (p - mid) / np.linalg.norm(p - mid)
    v = np.array([-u[1], u[0]])
    for s in (spread, -spread):
        c.circle(p + away * u + s * v, r, n=20, fill=colour, color=None, layer=MARK)


def charge(c, x, y, sign, colour="ink", r=0.17):
    """A charge in a small circle."""
    c.circle((x, y), r, color=colour, width=0.8, fill="white", n=40)
    c.path([(x - 0.55 * r, y), (x + 0.55 * r, y)], color=colour, width=1.0)
    if sign == "+":
        c.path([(x, y - 0.55 * r), (x, y + 0.55 * r)], color=colour, width=1.0)


def bar(c, x, y0, y1, wide=1.2, colour=OUT, k=0.7, width=1.0, dash="solid"):
    c.polygon([(x - wide / 2, y0), (x + wide / 2, y0), (x + wide / 2, y1), (x - wide / 2, y1)], fill=tint(colour, k) if k is not None else None, color=colour, width=width, dash=dash)


def error(c, x, y, half, colour="ink", cap=0.12, width=1.0):
    c.path([(x, y - half), (x, y + half)], color=colour, width=width)
    for s in (half, -half):
        c.path([(x - cap, y + s), (x + cap, y + s)], color=colour, width=width)


def span(c, x, y0, y1, colour=WRONG, width=1.2):
    """A double-headed arrow from y0 to y1 for a difference."""
    c.path([(x, y0), (x, y1)], color=colour, width=width, arrow="<->")


def drop(c, x, y, high, wide, colour, k=0.55, width=0.8):
    """One lobe of an orbital: a drop with its tip at (x, y). high is negative for a lobe that hangs down."""
    t = np.linspace(0, 2 * math.pi, 48)
    s = (1 - np.cos(t)) / 2
    c.path(np.stack([x + wide / 2 * np.sin(t) * np.sqrt(s) * 1.15, y + high * s], axis=1), color=colour, width=width, closed=True, fill=tint(colour, k), layer=FILL)


def lying(c, x, y, long=1.0, wide=0.5, colour=PAIR, up=(1, 0)):
    """A lone pair as a lobe with its tip at (x, y) that lies in the direction up, with two dots in it."""
    t = np.linspace(0, 2 * math.pi, 48)
    q = (1 - np.cos(t)) / 2
    u = np.asarray(up, float) / np.linalg.norm(up)
    v = np.array([-u[1], u[0]])
    a, b = long * q, wide / 2 * np.sin(t) * np.sqrt(q) * 1.15
    c.path(np.array([x, y]) + a[:, None] * u + b[:, None] * v, color=colour, width=0.9, closed=True, fill=tint(colour, 0.7), layer=FILL)
    for s in (0.09, -0.09):
        c.circle(np.array([x, y]) + 0.68 * long * u + s * v, 0.05, n=20, fill=colour, color=None, layer=MARK)


# ------------------------------------------------------------------------------- molecules
def mole(c, name, x, y, size=0.6, **kw):
    """The record name of structures/ with the middle of its drawing at (x, y). size is the length of a bond. The rest goes to molecules.skeletal."""
    m = molecules.structure(f"structures/{name}.yaml")
    p = np.asarray(m.xy, float) * size
    lo, hi = p.min(axis=0), p.max(axis=0)
    at = np.array([x, y]) - (lo + hi) / 2 + p[0]
    return molecules.skeletal(c, m, at=tuple(at), bond=size, **kw)


def mark(c, d, n, colour=PAIR, r=0.24, k=0.75, width=0.9):
    """A pale disc behind the atom n of a drawing."""
    c.circle(d.atom(n), r, n=48, color=colour, fill=tint(colour, k), width=width, layer=FILL)


def zig(c, x, y, n, step=0.42, turn=0.0, colour="ink", width=1.1, up=1, cut=0.0):
    """A chain of n carbon atoms that starts at the bond to (x, y) and runs in the direction turn (degrees). Gives the end."""
    a = math.radians(turn)
    u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    p = [np.array([x, y]) + k * step * math.cos(math.radians(30)) * u + (0.5 * step * up if k % 2 else 0) * v for k in range(n + 1)]
    d = (p[1] - p[0]) / np.linalg.norm(p[1] - p[0])
    c.path([p[0] + cut * d, *p[1:]], color=colour, width=width)
    return p[-1]


def base(c, x, y, ion=False, r=0.2, colour=PAIR, dash="solid"):
    """A small amine that has no name: a round body with N. A free one has two dots, an ion has a proton with a plus."""
    ink = PROTON if ion else colour
    c.circle((x, y), r, n=40, color=ink, fill=tint(ink, 0.8), width=0.9, dash=dash)
    if ion:
        c.circle((x + 0.95 * r, y + 0.95 * r), 0.52 * r, n=30, color=PROTON, fill=PROTON, width=0.6)
        s = 0.3 * r
        q = np.array([x + 0.95 * r, y + 0.95 * r])
        c.path([q - (s, 0), q + (s, 0)], color="white", width=0.9)
        c.path([q - (0, s), q + (0, s)], color="white", width=0.9)
    else:
        for s in (-0.3 * r, 0.3 * r):
            c.circle((x + s, y + 1.35 * r), 0.2 * r, n=16, color=None, fill=colour, layer=MARK)


def pyramid(c, x, y, s=1.0, up=1.0, colours=("#43474D",) * 3, pair=True):
    """A nitrogen atom with three groups, a little from above, with the middle of the three groups at (x, y). up is the height of the nitrogen atom:
    1 is above the three groups, 0 is between them, -1 is below. The lone pair points away from the groups."""
    n = np.array([x, y + 0.5 * s * up])
    g = [np.array([x + s * math.cos(math.radians(a)), y + 0.36 * s * math.sin(math.radians(a))]) for a in (125, 5, -115)]
    c.path(g, color="muted", width=0.7, closed=True, dash="dashed", layer=FILL)
    if pair:
        high = 0.85 * s * (up if up else 1)
        drop(c, n[0], n[1], high, 0.5 * s, PAIR, 0.7)
        if not up:
            drop(c, n[0], n[1], -high, 0.5 * s, PAIR, 0.7)
        else:
            for k in (-0.07, 0.07):
                c.circle((n[0] + k * s, n[1] + 0.72 * high), 0.045 * s, n=16, color=None, fill=PAIR, layer=MARK)
    for k, q in enumerate(g):
        c.path([n, q], color="ink", width=2.0 if k == 2 else 1.3)
    for k, q in enumerate(g):
        c.circle(q, (0.19 if k == 2 else 0.15) * s, n=40, color="ink", width=0.8, fill=tint(colours[k], 0.35))
    c.circle(n, 0.19 * s, n=40, color=PAIR, width=0.9, fill=tint(PAIR, 0.5))
    return n


# ------------------------------------------------------------------------------- things
def nose(c, x, y, s=1.0, colour="ink"):
    """A nose from the side that looks to the left, with its tip at (x, y)."""
    p = np.array([(0.55, 1.05), (0.42, 0.75), (0.2, 0.35), (0.02, 0.08), (0.02, -0.1), (0.2, -0.2), (0.42, -0.18), (0.55, -0.3), (0.52, -0.55)]) * s + (x, y)
    q = _smooth(p)
    c.path(q, color=colour, width=1.6)
    t = np.linspace(math.radians(20), math.radians(200), 14)
    c.path(np.stack([x + 0.33 * s + 0.1 * s * np.cos(t), y - 0.12 * s + 0.07 * s * np.sin(t)], axis=1), color=colour, width=1.0)


def _smooth(p, n=10):
    """A smooth curve through the points p (Catmull and Rom)."""
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    t = np.linspace(0, 1, n, endpoint=False)[:, None]
    out_ = [0.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t ** 2 + (3 * b - a - 3 * d + e) * t ** 3)
            for a, b, d, e in zip(p, p[1:], p[2:], p[3:], strict=False)]
    return np.vstack([*out_, p[-2:-1]])


def plate(c, x, y, wide=2.0, high=0.34):
    """A plate from the side, a little from above, with its middle at (x, y)."""
    t = np.linspace(0, 2 * math.pi, 60)
    for k, f in ((1.0, tint("muted", 0.86)), (0.72, "white")):
        c.polygon(np.stack([x + k * wide * np.cos(t), y + k * high * np.sin(t)], axis=1), color="muted", width=1.0, fill=f, layer=FILL)


def fish(c, x, y, s=1.0, colour="#0F6868"):
    """A small whole fish that looks to the left, with its middle at (x, y)."""
    t = np.linspace(0, math.pi, 24)
    top = np.stack([-1.0 * np.cos(t), 0.33 * np.sin(t)], axis=1)
    c.polygon(np.vstack([top, top[::-1] * (1, -1)]) * s + (x, y), color=colour, width=1.1, fill=tint(colour, 0.78))
    c.polygon(np.array([(0.9, 0.0), (1.42, 0.36), (1.28, 0.0), (1.42, -0.36)]) * s + (x, y), color=colour, width=1.1, fill=tint(colour, 0.62))
    c.circle((x - 0.68 * s, y + 0.07 * s), 0.055 * s, n=20, color=None, fill="ink")
    for k in (-0.38, 0.0, 0.36):
        a = np.linspace(-0.9, 0.9, 10)
        c.path(np.stack([x + s * (k + 0.1 * np.cos(a)), y + 0.2 * s * np.sin(a)], axis=1), color=colour, width=0.7)


def slice_of(c, x, y, r=0.45, colour=LEMON):
    """A slice of lemon."""
    c.circle((x, y), r, n=60, color=colour, width=1.2, fill=tint(colour, 0.55))
    c.circle((x, y), 0.8 * r, n=60, color="white", width=0.8, fill=tint(colour, 0.75))
    for k in range(8):
        a = math.pi * k / 4 + 0.2
        c.path([(x, y), (x + 0.8 * r * math.cos(a), y + 0.8 * r * math.sin(a))], color="white", width=1.1)


def drop_of(c, x, y, s=0.4, colour=WATER, k=0.6):
    """A drop of a liquid with its round part at (x, y)."""
    t = np.linspace(math.radians(-215), math.radians(35), 40)
    c.polygon(np.vstack([np.stack([x + s * np.cos(t), y + s * np.sin(t)], axis=1), [(x, y + 2.0 * s)]]), color=colour, width=1.0, fill=tint(colour, k))


def guest_line(c, high=6.7, ring=("benzoic acid", "aniline")):
    """The eight guests of the lab on two axes with their best line. Gives the function from two numbers to a place."""
    def at(a, b):
        return 1.5 + 6.55 * (a - 3.3), 1.15 + (high - 1.75) / 7.0 * b

    c.path([at(3.3, 0), at(5.05, 0)], color="ink", width=1.0, arrow="->")
    c.path([at(3.3, 0), (1.5, high)], color="ink", width=1.0, arrow="->")
    for a in (3.4, 3.6, 3.8, 4.0, 4.2, 4.4, 4.6, 4.8, 5.0):
        x, y = at(a, 0)
        c.path([(x, y), (x, y - 0.1)], color="ink", width=1.0)
        words(c, x, y - 0.35, f"{a:.1f}")
    for b in range(8):
        x, y = at(3.3, b)
        c.path([(x, y), (x - 0.1, y)], color="ink", width=1.0)
        words(c, x - 0.2, y, f"{b}", pos="left")
    slope, zero = line()
    c.path([at(3.35, zero + slope * 3.35), at(5.0, zero + slope * 5.0)], color=PAIR, width=1.4)
    for g, p in GUESTS.items():
        if g not in UNUSED:
            c.circle(at(p[ring[0]], p[ring[1]]), 0.1, n=30, color=None, fill="ink")
    words(c, 7.2, 0.3, "number of the benzoic acid")
    words(c, 1.8, high, "partner of the aniline", pos="right")
    return at


__all__ = ["BUSY", "CENTRE", "FAT", "FILL", "FLESH", "GUESTS", "IN", "LEMON", "MARK", "OUT", "PAIR", "PARTNER", "PROTON", "RICH", "RIGHT", "RING", "SINGLE", "TRAFFIC", "UNUSED", "WATER", "WRONG", "bar", "base",
           "bent", "bond", "both", "charge", "corners", "cross", "dots", "drop", "drop_of", "error", "fish", "free", "guest_line", "hook", "line", "lines", "lying", "mark", "mole", "molecules", "nose", "out", "page", "panel", "pl", "plate", "pyramid",
           "resonance", "slice_of", "span", "state", "sticks", "tag", "tint", "way", "words", "zig"]
