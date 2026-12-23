"""Shared by the figures of S14, Chapter 2: ions as balls with their sign, atoms with rings, blocks of a crystal, and the tiles.

A plus ion is red and a minus ion is blue, and the sign or the formula stands in the ball. The radii of the ions are in
picometres: the set with 133 pm for fluoride and 140 pm for oxide, as in the text. Edges of the cells and melting points come
from the table of the data lab.
"""

import csv
import math
from pathlib import Path

from _s14 import MARK, MINUS, PLUS, PULL, PUSH, page, tint
from chb.figlib import FILL

RADIUS = {"Na+": 99, "Mg^{2+}": 71, "K+": 134, "F-": 133, "O^{2-}": 140, "Cl-": 180}      # pm
EDGE = 282.0                      # pm, from Na+ to the nearest Cl- in the crystal
TAKEN, GIVEN = 5.14, 3.61         # eV: the electron out of Na, the electron into Cl
STRUT = r"\strut "
PAPER = "#F6F1E7"
STEEL = "#6B7280"


def bars(c, x, y, s, plus, colour="white", width=None):
    """A plus or a minus from two bars, with the size of the ball and not of a letter."""
    w = width or max(0.7, 5.5 * s)
    c.segment((x - s, y), (x + s, y), color=colour, width=w)
    if plus:
        c.segment((x, y - s), (x, y + s), color=colour, width=w)


def ion(c, x, y, plus, r=0.3, name=None, size="footnotesize", pale=False, sign=True):
    """An ion with its middle at (x, y). With a name the formula stands in the ball, else the sign. pale is for the ions
    that the figure does not speak about."""
    colour = PLUS if plus else MINUS
    c.circle((x, y), r, fill=tint(colour, 0.8) if pale else colour, color="white" if not pale else tint(colour, 0.6), width=0.5)
    if name:
        c.label((x, y), rf"\mathrm{{{name}}}", pos="center", color=colour if pale else "white", size=size)
    elif sign:
        bars(c, x, y, 0.45 * min(r, 0.42), plus, colour=tint(colour, 0.35) if pale else "white")


def electron(c, x, y, r=0.09, ring=None):
    c.circle((x, y), r, fill=MINUS, color=MINUS, width=0.4)
    bars(c, x, y, 0.55 * r, False, width=0.7)
    if ring:
        c.circle((x, y), r + 0.06, color=ring, width=1.3)


def cross(c, x, y, r=0.09, colour=PLUS, width=1.3):
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def core(c, x, y, words, r=0.27):
    """The nucleus with its number of protons, drawn far too large."""
    c.circle((x, y), r, fill=PLUS, color=PLUS, width=0.4)
    c.text((x, y), words, pos="center", color="white", size="scriptsize")


def ring(c, x, y, q):
    c.circle((x, y), q, color="muted", width=0.5, dash="dashed")


def on(x, y, q, degrees):
    a = math.radians(degrees)
    return x + q * math.cos(a), y + q * math.sin(a)


def pairs(n, start=90):
    """The angles of n electrons on a ring: in twos at four places, as the reader draws them in school."""
    order = [start, start - 90, start - 180, start - 270]
    if n <= 4:
        return order[:n]
    out = []
    for k, a in enumerate(order):
        out += [a - 11, a + 11] if k < n - 4 else [a]
    return out


def atom(c, x, y, protons, counts, first=0.5, step=0.34, r=0.08, last=None):
    """An atom or an ion with rings: a count of electrons and not a path. last gives the angles on the outer ring. Gives
    the radius of the outer ring."""
    core(c, x, y, protons)
    for k, n in enumerate(counts):
        q = first + k * step
        ring(c, x, y, q)
        at = last if last is not None and k == len(counts) - 1 else ([90, 270] if n == 2 else pairs(n))
        for a in at:
            electron(c, *on(x, y, q, a), r)
    return first + (len(counts) - 1) * step


def tile(c, x, y, plus, n, u=0.85, high=0.85, tooth=0.34, name="", pale=False):
    """A tile with n teeth below (plus) or n gaps above (minus). (x, y) is the lower left corner of the body, or of the
    whole tile when it has gaps. Each tooth and each gap takes the width u."""
    colour = PLUS if plus else MINUS
    pts = []
    if plus:
        for k in range(n):
            a = x + u * k
            pts += [(a, y), (a + 0.3 * u, y), (a + 0.3 * u, y - tooth), (a + 0.7 * u, y - tooth), (a + 0.7 * u, y), (a + u, y)]
        pts += [(x + n * u, y + high), (x, y + high)]
        mid = y + high / 2
    else:
        for k in range(n):
            a = x + u * k
            pts += [(a, y + high), (a + 0.3 * u, y + high), (a + 0.3 * u, y + high - tooth), (a + 0.7 * u, y + high - tooth), (a + 0.7 * u, y + high),
                    (a + u, y + high)]
        pts += [(x + n * u, y), (x, y)]
        mid = y + (high - tooth) / 2
    c.path(pts, closed=True, color=colour, width=1.0, fill=tint(colour, 0.93 if pale else 0.82))
    if name:
        c.label((x + n * u / 2, mid), rf"\mathrm{{{name}}}", pos="center", color=colour)


class View:
    """A look at a block from the side and a little from above. The place (i, j, k) counts steps of one ion."""

    def __init__(self, x, y, scale, az=28.0, el=22.0):
        self.x, self.y, self.s = x, y, scale
        a, e = math.radians(az), math.radians(el)
        self.right = (math.cos(a), math.sin(a), 0.0)
        self.up = (-math.sin(e) * math.sin(a), math.sin(e) * math.cos(a), math.cos(e))
        self.to = (math.cos(e) * math.sin(a), -math.cos(e) * math.cos(a), math.sin(e))

    def __call__(self, p):
        return (self.x + self.s * sum(a * b for a, b in zip(p, self.right, strict=True)),
                self.y + self.s * sum(a * b for a, b in zip(p, self.up, strict=True)))

    def depth(self, p):
        return sum(a * b for a, b in zip(p, self.to, strict=True))


def block(c, view, n, r=(0.36, 0.62), sticks=False, first=True, sign=True):
    """A block with n ions along each edge, its middle at the place of the view, drawn from back to front. r is the radius
    of a plus and of a minus in steps. first says whether the ion at the near upper corner is a minus."""
    half = (n - 1) / 2
    places = [(i, j, k) for i in range(n) for j in range(n) for k in range(n)]
    if n > 3 and not sticks:
        places = [p for p in places if p[0] == n - 1 or p[1] == 0 or p[2] == n - 1]

    def mid(p):
        return tuple(q - half for q in p)

    items = [(view.depth(mid(p)), "ion", p) for p in places]
    if sticks:
        for p in places:
            for d in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                q = tuple(a + b for a, b in zip(p, d, strict=True))
                if max(q) < n:
                    items.append((view.depth(tuple((a + b) / 2 - half for a, b in zip(p, q, strict=True))) - 0.05, "stick", (p, q)))
    for _, kind, p in sorted(items, key=lambda t: t[0]):
        if kind == "stick":
            c.segment(view(mid(p[0])), view(mid(p[1])), color="#9AA3AA", width=1.0)
        else:
            plus = (sum(p) + (0 if first else 1)) % 2 == 0
            ion(c, *view(mid(p)), plus, view.s * r[0 if plus else 1], sign=sign)


def floor(c, x, y, rows, cols, d, r=(0.3, 0.42), swap=(), pale=None, first=True):
    """A flat layer from above. (x, y) is the middle of the upper left ion. swap is a set of places (row, column) with the wrong
    sign; pale is a test (row, column) for the ions in the background. Gives a map from place to its middle."""
    at = {}
    for i in range(rows):
        for j in range(cols):
            plus = ((i + j) % 2 == 0) == first
            if (i, j) in swap:
                plus = not plus
            p = x + d * j, y - d * i
            ion(c, *p, plus, d * r[0 if plus else 1], pale=bool(pale and pale(i, j)))
            at[i, j] = p
    return at


def bill(c, f, taken, given, first, last, missing):
    """The bill of one electron as steps in the frame f (energies in eV): up, then down. first and last are the words at the
    two levels, missing says whether the gap gets its number."""
    x0, x1, x2, x3 = 0.0, 3.0, 5.6, 8.6
    left = taken - given
    c.segment(f(x0, 0), f(x3, 0), color="muted", width=0.7, dash="dashed")
    c.segment(f(x0, 0), f(2.4, 0), color="ink", width=2.0)
    c.segment(f(1.6, taken), f(6.9, taken), color="ink", width=2.0)
    c.segment(f(6.1, left), f(x3, left), color="ink", width=2.0)
    c.arrow(f(2.0, 0), f(2.0, taken), color=PUSH, width=2.2)
    c.arrow(f(6.5, taken), f(6.5, left), color=PULL, width=2.2)
    c.label(f(2.0, taken / 2), rf"{taken:.2f}\,\mathrm{{eV}}", pos="right", color=PUSH, gap=5)
    c.label(f(6.5, (taken + left) / 2), rf"{given:.2f}\,\mathrm{{eV}}", pos="left", color=PULL, gap=5)
    return left, x1, x2


def salts():
    """The eight salts of the data lab: name, edge of the cell in pm, charge, melting point in degrees C, and the pull number."""
    path = Path(__file__).resolve().parents[2] / "data" / "S14" / "eight-salts" / "extract" / "salts.csv"
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


__all__ = ["EDGE", "FILL", "GIVEN", "MARK", "MINUS", "PAPER", "PLUS", "PULL", "PUSH", "RADIUS", "STEEL", "STRUT", "TAKEN", "View", "atom", "bars", "bill",
           "block", "core", "cross", "electron", "floor", "ion", "on", "page", "pairs", "ring", "salts", "tile", "tint"]
