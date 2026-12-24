"""Shared by the figures of O2, Chapter 9 "Benzene": rings with sticks, levels from the circle, bars of heat, and arrows for electrons.

A ring is a polygon with one corner up. `sticks` draws it with its double bonds inside, and gives the places of the corners:

    p = sticks(c, 3.0, 2.0, 6, doubles=(0, 2, 4))                 # benzene, the double bonds start at the corners 0, 2 and 4
    p = sticks(c, 3.0, 2.0, 5, doubles=(1, 3), letters={0: "N"})  # corner 0 is at the top, and the numbers go round with the clock

All places are in centimetres. The heights of the levels are in units of beta, and a larger number is drawn lower. The heats are those of the
NIST Chemistry WebBook (linstrom2026), as the text of the chapter prints them.
"""

import math

import numpy as np
from _o2 import CENTRE, IN, OUT, RICH, RIGHT, STRUT, TRAFFIC, WRONG, bent, both, cross, hook, page, tint

from chb.figlib import physics as pl
from chb.figlib.tikz import FILL, MARK

PLUS, MINUS = "#1D4ED8", "#B45309"                    # the two signs of an orbital, never a charge
PAIR = "#86198F"                                      # a lone pair, and the atom that brings it
BRICK = "#0F6868"                                     # an aromatic ring
HEAT = {"cyclohexene": (118.6, 0.42), "cyclohexa-1,3-diene": (229.6, 0.42), "benzene": (205.3, 0.63)}      # kJ/mol, gas, 1936, corrected
TRIENE = 332.3                                        # (E)-hexa-1,3,5-triene, liquid in a solvent, 1973
FORMED = {"benzene": (82.9, 0.9), "cyclohexa-1,3-diene": (104.58, 0.63), "cyclohexene": (-4.32, 0.98), "cyclohexane": (-123.1, 0.8)}
EIGHT = {"cyclooctene": (96.1, 1), "1,3-diene": (204.8, 2), "1,5-diene": (224.6, 2), "tetraene": (409.9, 4)}                      # in acetic acid
SEVEN = {"cycloheptene": (108.9, 1), "1,3-diene": (212.4, 2), "1,3,5-triene": (301.7, 3)}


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


# ------------------------------------------------------------------------------- rings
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


# ------------------------------------------------------------------------------- levels
def polygon_levels(n):
    """The levels of a ring of n atoms, from the lowest, in units of beta."""
    return sorted((2 * math.cos(2 * math.pi * k / n) for k in range(n)), reverse=True)


def filling(levels, electrons):
    """Electrons in each level, from below. Equal levels take one each before one of them takes two."""
    occ, k, left = [0] * len(levels), 0, electrons
    while left and k < len(levels):
        g = [i for i, v in enumerate(levels) if abs(v - levels[k]) < 1e-9]
        for _ in range(2):
            for i in g:
                if left:
                    occ[i] += 1
                    left -= 1
        k = g[-1] + 1
    return occ


def spin(c, x, y, up=True, colour="ink", high=0.46, width=1.0):
    """An electron on a level, as an arrow."""
    s = 1 if up else -1
    c.path([(x, y - s * high / 2), (x, y + s * high / 2)], color=colour, width=width, arrow="->")


def level(c, x, y, electrons=0, wide=0.8, colour="ink", pale=False, high=0.46):
    """A level with its middle at (x, y) and with 0, 1 or 2 electrons."""
    c.path([(x - wide / 2, y), (x + wide / 2, y)], color="muted" if pale or not electrons else colour, width=1.6 if electrons else 1.0)
    if electrons == 2:
        spin(c, x - 0.11, y + 0.04, True, colour, high)
        spin(c, x + 0.11, y - 0.04, False, colour, high)
    elif electrons == 1:
        spin(c, x, y + 0.04, True, colour, high)


def ladder(c, x, y, levels, occ, unit=0.9, wide=0.8, gap=0.2, colour="ink", high=0.46):
    """Levels with electrons. The centre (0) is at the height y, and levels of one height stand side by side."""
    done = 0
    while done < len(levels):
        g = [i for i, v in enumerate(levels) if abs(v - levels[done]) < 1e-9]
        for k, i in enumerate(g):
            level(c, x + (k - (len(g) - 1) / 2) * (wide + gap), y - unit * levels[i], occ[i], wide, colour, high=high)
        done = g[-1] + 1


def compass(c, x, y, r, n, colour=CENTRE, turned=0.0, spots=True):
    """The circle with a polygon in it, one corner down. Gives the corners. turned is a wrong turn of the polygon in degrees."""
    c.circle((x, y), r, color="muted", width=0.8)
    p = [np.array([x + r * math.sin(math.radians(360 * k / n + turned)), y - r * math.cos(math.radians(360 * k / n + turned))]) for k in range(n)]
    c.polygon(p, color=colour, width=1.2, fill=tint(colour, 0.9))
    if spots:
        for q in p:
            c.circle(q, 0.075, n=24, fill=colour, color=None, layer=MARK)
    return p


# ------------------------------------------------------------------------------- bars and other shapes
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


def tube(c, x, y, wide, high, colour=None, level_=0.6, k=0.6):
    """A closed glass tube with its round bottom at the height y, filled up to the part level_ of its height."""
    r = wide / 2
    t = np.linspace(math.pi, 2 * math.pi, 30)
    low = [(x + r * math.cos(a), y + r + r * math.sin(a)) for a in t]
    if colour:
        c.polygon(low + [(x + r, y + level_ * high), (x - r, y + level_ * high)], fill=tint(colour, k), color=None, layer=FILL)
        c.path([(x - r, y + level_ * high), (x + r, y + level_ * high)], color="muted", width=0.8)
    c.path([(x - r, y + high), *low, (x + r, y + high)], color="ink", width=1.2)
    c.rounded_rect(x - r - 0.06, y + high - 0.12, x + r + 0.06, y + high + 0.3, 0.06, fill=tint("muted", 0.6), color="ink", width=0.9)


def ask(c, x, y, high=1.2, colour="muted", width=3.0):
    """A large question mark with its middle at (x, y)."""
    r = 0.27 * high
    t = np.linspace(math.radians(170), math.radians(-60), 30)
    top = y + high / 2 - r
    arc = [(x + r * math.cos(a), top + r * math.sin(a)) for a in t]
    c.path([*arc, (x + 0.02 * high, y - 0.12 * high), (x, y - 0.26 * high)], color=colour, width=width)
    c.circle((x, y - 0.45 * high), 0.05 * high + 0.02, n=30, fill=colour, color=None)


# ------------------------------------------------------------------------------- chains, two rings with one side, rings from the edge
def chain_ring(c, x, y, bondlength=0.8, width=1.1, colour="ink", start=90.0):
    """Hexa-1,3,5-triene in the shape of a ring that is open at one side, between the corners 5 and 0."""
    p = corners(x, y, 6, bondlength, start)
    for k in range(5):
        bond(c, p[k], p[k + 1], 2 if k % 2 == 0 else 1, (x, y), colour=colour, width=width)
    return p


TWO = ("1", "2", "3", "4", "4a", "5", "6", "7", "8", "8a")          # the ten places of naphthalene, round the outside
THREE = ({"1-2", "3-4", "4a-8a", "5-6", "7-8"}, {"1-2", "3-4", "4a-5", "6-7", "8-8a"}, {"2-3", "4-4a", "5-6", "7-8", "1-8a"})


def fused(c, x, y, doubles=(), bondlength=0.8, width=1.1, middle=True, colours=None, fill=None):
    """Two rings of six with one side in common, side by side. doubles are names like "1-2". Gives the places by name."""
    w, colours = bondlength * math.sqrt(3) / 2, colours or {}
    right, left = corners(x + w, y, 6, bondlength), corners(x - w, y, 6, bondlength)
    p = dict(zip(TWO, [*right[:5], left[3], left[4], left[5], left[0], left[1]], strict=True))
    if fill:
        for q in (right, left):
            c.polygon(q, fill=tint(fill, 0.8), color=None, layer=FILL)
    names = [f"{a}-{b}" for a, b in zip(TWO, TWO[1:], strict=False)] + ["1-8a"] + (["4a-8a"] if middle else [])
    for n in names:
        a, b = n.split("-")
        side = x + w if n in ("1-2", "2-3", "3-4", "4-4a", "1-8a", "4a-8a") else x - w
        bond(c, p[a], p[b], 2 if n in doubles else 1, (side, y), colour=colours.get(n, "ink"), width=width + (0.6 if n in colours else 0))
    return p


def edge_ring(c, x, y, n, scale=1.0, tilt=18.0, high=0.95, wide=0.42, first=None, spokes=True, back=None):
    """A flat ring seen a little from above, with a p orbital on each atom. Atom 0 is at the right. first is the colour of its p orbital. Gives the places."""
    r = scale / (2 * math.sin(math.pi / n))
    s = math.sin(math.radians(tilt))
    p = [np.array([x + r * math.cos(2 * math.pi * k / n), y + r * s * math.sin(2 * math.pi * k / n)]) for k in range(n)]
    order = sorted(range(n), key=lambda k: -p[k][1])

    def lobes(sign):
        for k in order:
            colour = first if k == 0 and first else (PLUS if sign > 0 else MINUS)
            t = np.linspace(0, 2 * math.pi, 48)
            q = (1 - np.cos(t)) / 2
            pts = np.stack([p[k][0] + wide / 2 * np.sin(t) * np.sqrt(q) * 1.15, p[k][1] + sign * high * q], axis=1)
            c.path(pts, color=colour, width=0.9, closed=True, fill=tint(colour, 0.62), layer=FILL)

    lobes(-1)
    for k in range(n):
        c.path([p[k], p[(k + 1) % n]], color="ink", width=2.0, layer=FILL)
    if spokes:
        for k in range(1, n):
            u = p[k] - np.array([x, y])
            c.path([p[k], p[k] + 0.62 * u * scale / r], color="muted", width=1.2, layer=FILL)
            c.circle(p[k] + 0.62 * u * scale / r, 0.09, n=24, fill="white", color="muted", width=0.9, layer=FILL)
    for q in p:
        c.circle(q, 0.1, n=24, fill="#43474D", color="ink", width=0.8, layer=FILL)
    lobes(1)
    return p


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


# ------------------------------------------------------------------------------- in space, x to the right, y up and z to the reader, as in space.js
def seen(p, turn, tilt):
    """A point after a turn about the upright axis and a tilt toward the reader. Gives x, y and the depth."""
    a, b = math.radians(turn), math.radians(tilt)
    x, z = p[0] * math.cos(a) + p[2] * math.sin(a), p[2] * math.cos(a) - p[0] * math.sin(a)
    return np.array([x, p[1] * math.cos(b) - z * math.sin(b), p[1] * math.sin(b) + z * math.cos(b)])


def egg(mid, axis, length, wide, n=40):
    """The outline of a long round body in space (half lengths length and wide) with its middle and its axis already seen. Points on the page."""
    d = np.asarray(axis[:2], float)
    m = float(np.hypot(*d))
    u = d / m if m > 1e-9 else np.array([0.0, 1.0])
    v = np.array([-u[1], u[0]])
    a = math.sqrt((length * m) ** 2 + wide ** 2 * max(0.0, 1 - m * m))
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.asarray(mid[:2]) + a * np.cos(t)[:, None] * u + wide * np.sin(t)[:, None] * v


TUB_ANGLE, DOUBLE, SINGLE = 126.1, 1.34, 1.47         # degrees (wikipediacyclooctatetraene2026); lengths of ethene and of a single bond between two double bonds


def tub():
    """The ring of eight as a tub: [(place, direction of its p orbital)] in angstroms, y up. The double bonds join 0 and 1, 2 and 3, and so on."""
    b = DOUBLE / 2
    k = -math.cos(math.radians(TUB_ANGLE)) * SINGLE
    a, h = b + k, math.sqrt((SINGLE ** 2 - 2 * k * k) / 4)
    n = math.hypot(2 * h, k)
    out_ = []
    for q in range(4):
        w = math.radians(90 * q)
        up = 1 if q % 2 == 0 else -1
        for s in (-1, 1):
            x, z = a, s * b
            out_.append((np.array([x * math.cos(w) - z * math.sin(w), up * h, x * math.sin(w) + z * math.cos(w)]),
                         np.array([-up * 2 * h / n * math.cos(w), k / n, -up * 2 * h / n * math.sin(w)])))
    return out_


__all__ = ["BRICK", "CENTRE", "EIGHT", "FORMED", "HEAT", "IN", "MINUS", "OUT", "PAIR", "PLUS", "RICH", "RIGHT", "SEVEN", "THREE", "TRAFFIC", "TRIENE", "TUB_ANGLE", "WRONG", "ask", "bar", "bent", "bond",
           "both", "chain_ring", "charge", "compass", "corners", "cross", "dots", "drop", "edge_ring", "egg", "error", "filling", "fused", "hook", "ladder", "level", "lines", "lying", "out", "page", "panel", "pl", "polygon_levels",
           "resonance", "seen", "span", "spin", "sticks", "tag", "tint", "tub", "tube", "way", "words"]
