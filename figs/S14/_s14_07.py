"""Shared by the figures of S14, Chapter 7: the ring of six with its marks, its double lines and its circle, nets of rings,
the two rings of carbon in space (flat and chair), and the measured lengths of the text.

Corner 1 of a ring is at the top, and the numbers go round like a clock. Side k goes from corner k to the next one. A unit
is a centimetre on the page and an angstrom in space.
"""

import itertools
import math

import numpy as np
from _s14 import SHARED

from chb.figlib import tint

RED, GREEN, VIOLET = "#BE123C", "#15803D", "#7C3AED"
FORM = {"ortho": "#0F6868", "meta": "#B45309", "para": "#6D28D9"}      # one colour for each form of two equal marks
# The lengths of the text in picometres (NIST CCCBDB, Release 22; graphite from Trucano and Chen, 1975).
CC = {"C2H6": 153.6, "graphite": 142.3, "C6H6": 139.7, "C2H4": 133.9, "C2H2": 120.3}

# ------------------------------------------------------------------------------------------ the chair in space
D6, A6 = 1.530, 111.28                                                 # cyclohexane: side in angstroms, angle C-C-C
WIDE6 = 2 * D6 * math.sin(math.radians(A6 / 2)) / math.sqrt(3)         # from the axis of the ring to each atom
UP6 = math.sqrt(D6 ** 2 - WIDE6 ** 2) / 2                              # each atom above or below the middle
assert round(200 * UP6) == 46


def hexagon(wide=1.397, up=0.0):
    """The six carbon atoms of a ring that lies like a plate, (x, y, z) with y up. up lifts every second atom."""
    return [(wide * math.sin(math.radians(60 * k)), up * (-1) ** k, wide * math.cos(math.radians(60 * k))) for k in range(6)]


FLAT, CHAIR = hexagon(), hexagon(WIDE6, UP6)
for _ring, _long in ((FLAT, 1.397), (CHAIR, D6)):
    assert all(abs(math.dist(_ring[k], _ring[k - 1]) - _long) < 1e-3 for k in range(6))


# ------------------------------------------------------------------------------------------ forms
def same(a, b, n=6):
    """True when a ring with the marks a, {place: kind}, can be turned or flipped into the ring with the marks b."""
    for flip, step in itertools.product((1, -1), range(n)):
        if {(flip * (k - 1) + step) % n + 1: v for k, v in a.items()} == b:
            return True
    return False


# ------------------------------------------------------------------------------------------ rings on the page
def corners(at, r, n=6, start=90.0):
    x, y = at
    return [np.array([x + r * math.cos(math.radians(start - 360 * k / n)), y + r * math.sin(math.radians(start - 360 * k / n))])
            for k in range(n)]


def second(c, p, q, middle, off=0.12, short=0.15, colour=SHARED, width=1.4):
    """The second line of a double bond from p to q, on the side of `middle`."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    w = np.array([-u[1], u[0]])
    w = w if w @ (np.asarray(middle, float) - p) > 0 else -w
    c.segment(p + short * u + off * w, q - short * u + off * w, color=colour, width=width)


def mark(c, p, kind="dark", r=0.17):
    if kind == "dark":
        c.circle(p, r, n=48, fill="#1F2937", color="ink", width=1.0)
    elif kind == "light":
        c.circle(p, r, n=48, fill="#FDE68A", color="ink", width=1.0)
    elif kind == "third":
        c.circle(p, r, n=48, fill="#93C5FD", color="ink", width=1.0)
    else:
        c.circle(p, r, n=48, fill="white", color="muted", width=0.8, dash="dashed")


def ring(c, at, r=1.0, double="", circle=False, marks=None, numbers=False, n=6, size=None, fill=None, colour="ink", start=90.0, more=0.37):
    """A ring. double is "a" for second lines at the sides 1, 3, 5, "b" for the sides 2, 4, 6. marks is {corner: kind}.
    Gives the corners, with corner 1 first."""
    p, at = corners(at, r, n, start), np.asarray(at, float)
    c.polygon(p, fill=fill, color=colour, width=1.3)
    if double:
        for k in range(0 if double == "a" else 1, n, 2):
            second(c, p[k], p[(k + 1) % n], at, off=0.13 * r ** 0.5, short=0.16 * r)
    if circle:
        c.circle(at, 0.58 * r, color=SHARED, width=1.4)
    for k, kind in (marks or {}).items():
        mark(c, p[k - 1], kind, size or 0.17)
    if numbers:
        for k, q in enumerate(p, 1):
            c.text(at + (q - at) * (r + more) / r, str(k), size="footnotesize", gap=0, color="mutedtext")
    return p


def arms(c, p, at, words, long=0.42, letter=0.24, size="small"):
    """Lines outward from corners of a ring to letters: words is {corner: letters}."""
    at = np.asarray(at, float)
    for k, w in words.items():
        q = p[k - 1]
        u = (q - at) / np.linalg.norm(q - at)
        c.segment(q, q + long * u, width=1.2)
        far = letter + 0.13 * (len(w.replace("_", "")) - 1) * abs(u[0])
        c.label(q + (long + far) * u, rf"\mathrm{{{w}}}", pos="center", size=size)


def uneven(at, one, two, start=90.0):
    """A ring of six with angles of 120 degrees whose sides are one, two, one, two, ... in turn: corner 1 is at the top left
    end of side 1 when both sides are equal and start is 90."""
    p, way = [np.zeros(2)], math.radians(start - 120)
    for k in range(5):
        s = one if k % 2 == 0 else two
        p.append(p[-1] + s * np.array([math.cos(way), math.sin(way)]))
        way -= math.radians(60)
    m = np.mean(p, axis=0)
    p = [np.asarray(at, float) + q - m for q in p]
    assert abs(np.linalg.norm(p[0] - p[-1]) - two) < 1e-9
    return p


def net(c, at, cells, r=0.5, fill=None, colour="ink", width=1.2):
    """Rings that share sides. cells has (column, row) in the net; the rings stand on a corner. Gives the corners and sides."""
    x0, y0 = at
    points, sides = {}, set()
    for i, j in cells:
        m = (x0 + r * math.sqrt(3) * (i + j / 2), y0 + 1.5 * r * j)
        p = corners(m, r)
        if fill:
            c.polygon(p, fill=fill, color=None)
        keys = [(round(float(q[0]), 3), round(float(q[1]), 3)) for q in p]
        for k, q in zip(keys, p, strict=True):
            points[k] = q
        sides |= {tuple(sorted((keys[k], keys[k - 1]))) for k in range(6)}
    for a, b in sorted(sides):
        c.segment(points[a], points[b], color=colour, width=width)
    return points, sides


def bottle(c, x, y, w=1.9, h=3.0, liquid="#CFE3EE", word=None):
    """A closed bottle with a clear liquid. (x, y) is the middle of its foot."""
    b, n = w / 2, 0.24 * w
    shoulder, neck = y + 0.62 * h, y + 0.76 * h
    out = [(x - b, y), (x - b, shoulder), (x - n, neck), (x - n, y + 0.88 * h), (x + n, y + 0.88 * h), (x + n, neck), (x + b, shoulder), (x + b, y)]
    top = y + 0.5 * h
    c.polygon([(x - b, y), (x - b, top), (x + b, top), (x + b, y)], fill=liquid, color=None)
    c.segment((x - b, top), (x + b, top), color="#6B8FA3", width=0.8)
    c.path(out, closed=True, color="ink", width=1.2)
    c.polygon([(x - n - 0.08, y + 0.88 * h), (x - n - 0.08, y + h), (x + n + 0.08, y + h), (x + n + 0.08, y + 0.88 * h)], fill="#475569", color="ink", width=0.9)
    if word:
        c.polygon([(x - 0.78 * b, y + 0.12 * h), (x - 0.78 * b, y + 0.38 * h), (x + 0.78 * b, y + 0.38 * h), (x + 0.78 * b, y + 0.12 * h)], fill="white",
                  color="muted", width=0.7)
        c.label((x, y + 0.25 * h), word, pos="center", size="small")


def both_ways(c, p, q, colour="ink", width=1.2):
    """The double arrow with two tips that stands between two drawings of one molecule."""
    c.arrow(p, q, both=True, color=colour, width=width)


PALE = tint(SHARED, 0.9)
# The edge of a torn piece of paper, for a mark of the lab.
MARKS_PAPER = [(-0.25, -0.17), (-0.06, -0.26), (0.13, -0.19), (0.27, -0.06), (0.2, 0.13), (0.07, 0.25), (-0.12, 0.2), (-0.28, 0.05)]
