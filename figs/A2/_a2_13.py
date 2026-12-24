"""Shared by the figures of A2, Chapter 13: the deviations of the two invented suspects, a small graph, a table with cells, the
crystal of hexacyclinol, and the drawing of a cage whose bonds cross.

    g = Graph(c, (1, 9, 1, 5), (0, 9), (-10, 10), (1, 2, 3), (-5, 0, 5))
    g.bar(3, 7.4, B)
    atoms()["O28"]                      place in angstroms and the matrix of its size
"""

import csv
import math
from pathlib import Path

import numpy as np
from _a2 import CARBON, GREY, INFRARED, MASS, OUT, PROTON, RIGHT, STRUT, WITNESS, WRONG, cross, hook, page, sign, strip, tint
from _a2_evidence import board, card, clipping, file, pin, stamp, suspect, thread
from _a2_ideas import box, link

from chb.figlib import FULL, elements, figure, models, molecules

WIDE = 13.46
INK, STEEL, PAPER = "#1F2328", "#94A3B8", "#FAFAF9"
A, B, C = "#0F6868", "#C2410C", "#57534E"          # the colours of the suspects A, B and C
DEV_A = (1.2, -0.8, 2.1, -1.5, 0.4, -2.3, 1.0, -0.6)
DEV_B = (0.9, -1.1, 7.4, -1.8, 0.7, -8.2, 1.3, -0.4)
S_A, S_B = sum(d * d for d in DEV_A), sum(d * d for d in DEV_B)
DATA = Path(__file__).resolve().parents[2] / "data/A2/hexacyclinol-crystal/extract/atoms.csv"
CELL = (10.8270, 20.0530, 28.0247)
VIEW = (100, -20, -55)          # turn, tilt and roll of the molecule in the crystal, for the ellipses and for the lab


def num(v, digits=1):
    """A number with a true minus sign."""
    return f"${v:.{digits}f}$"


class Graph:
    """A small graph on the page. box is (x0, x1, y0, y1) in centimetres, xs and ys are the ends of the axes."""

    def __init__(self, c, at, xs, ys, xticks=(), yticks=(), xaxis="", yaxis="", grid=True, foot=None, digits=0, xnames=None, ynames=None):
        self.c, self.at, self.xs, self.ys = c, at, xs, ys
        x0, x1, y0, y1 = at
        for k, v in enumerate(yticks):
            if grid:
                c.segment((x0, self.y(v)), (x1, self.y(v)), color=tint(GREY, 0.7), width=0.5)
            c.text((x0 - 0.12, self.y(v)), STRUT + (ynames[k] if ynames else num(v, digits)), pos="left", size="footnotesize", gap=0)
        foot = y0 if foot is None else self.y(foot)
        c.segment((x0, y0), (x0, y1), color="ink", width=0.7)
        c.segment((x0, foot), (x1, foot), color="ink", width=0.7)
        for k, v in enumerate(xticks):
            c.text((self.x(v), y0 - 0.25), STRUT + (xnames[k] if xnames else num(v, 0)), size="footnotesize")
        if xaxis:
            c.text(((x0 + x1) / 2, y0 - 0.72), STRUT + xaxis)
        if yaxis:
            c.text((x0 - 0.1, y1 + 0.3), STRUT + yaxis, pos="right", gap=0)

    def x(self, v):
        return self.at[0] + (v - self.xs[0]) / (self.xs[1] - self.xs[0]) * (self.at[1] - self.at[0])

    def y(self, v):
        return self.at[2] + (v - self.ys[0]) / (self.ys[1] - self.ys[0]) * (self.at[3] - self.at[2])

    def p(self, x, y):
        return self.x(x), self.y(y)

    def bar(self, x, h, colour, wide=0.34, strong=True, base=0.0):
        a, b = self.x(x) - wide / 2, self.x(x) + wide / 2
        self.c.polygon([(a, self.y(base)), (b, self.y(base)), (b, self.y(h)), (a, self.y(h))], color=colour, width=0.7,
                       fill=colour if strong else tint(colour, 0.65))

    def line(self, f, colour, width=1.6, n=120, xs=None, **kw):
        a, b = xs or self.xs
        self.c.path([self.p(x, f(x)) for x in np.linspace(a, b, n)], color=colour, width=width, **kw)


def cells(c, x, y, widths, heights, rows, head=True, colours=(), size="", left=(0,)):
    """A table with its upper left corner at (x, y). rows are lists of cells, a cell is a string or a list of lines. left are
    the columns whose words stand at the left side."""
    colours = dict(colours)
    top = y
    for r, row in enumerate(rows):
        h = heights[r] if isinstance(heights, (list, tuple)) else heights
        a = x
        for k, words in enumerate(row):
            w = widths[k]
            shade = colours.get((r, k), colours.get(r))
            c.polygon([(a, top), (a + w, top), (a + w, top - h), (a, top - h)], color=GREY, width=0.5,
                      fill=tint(shade, 0.85) if shade else tint(GREY, 0.88) if head and r == 0 else "white")
            lines = [words] if isinstance(words, str) else list(words)
            for j, t in enumerate(lines):
                yy = top - h / 2 + 0.2 * (len(lines) - 1) - 0.4 * j
                if k in left:
                    c.text((a + 0.14, yy), STRUT + t, pos="right", gap=0, size=size)
                else:
                    c.text((a + w / 2, yy), STRUT + t, size=size)
            a += w
        top -= h
    return top


# ------------------------------------------------------------------------------------------------ the crystal
def atoms():
    """name: (place in angstroms, U as a matrix in square angstroms along the axes of the cell)."""
    out = {}
    with DATA.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            u = np.array([[r["U11"], r["U12"], r["U13"]], [r["U12"], r["U22"], r["U23"]], [r["U13"], r["U23"], r["U33"]]], float)
            out[r["atom"]] = (np.array([float(r[k]) * a for k, a in zip("xyz", CELL, strict=True)]), u)
    return out


def bonds(places, longest=1.62):
    """The pairs of names that are closer than a bond of carbon and oxygen."""
    names = list(places)
    return [(a, b) for i, a in enumerate(names) for b in names[:i] if np.linalg.norm(places[a][0] - places[b][0]) < longest]


def rotation(turn, tilt, roll=0.0):
    """The matrix of a view: about the upright axis, then toward the reader, then in the page."""
    a, b, g = (math.radians(v) for v in (turn, tilt, roll))
    y = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    x = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
    z = np.array([[math.cos(g), -math.sin(g), 0], [math.sin(g), math.cos(g), 0], [0, 0, 1]])
    return z @ x @ y


def ellipse(c, middle, u, scale, **kw):
    """The outline of a matrix u (2 by 2) as an ellipse with the half axes scale times the roots of its two values."""
    v, e = np.linalg.eigh(u)
    r = scale * np.sqrt(v)
    c.path([middle + r[0] * math.cos(t) * e[:, 0] + r[1] * math.sin(t) * e[:, 1] for t in np.linspace(0, 2 * math.pi, 49)[:-1]], closed=True, **kw)


# ------------------------------------------------------------------------------------------------ cages
def wire(c, places, links, double=(), strong=(), colour=RIGHT, width=1.1, ink="ink"):
    """Bonds between places. links are pairs of names, in the order from back to front: a bond in front cuts the one behind.
    double are the pairs with a second line and strong the pairs in colour."""
    pick = lambda pairs, a, b: (a, b) in pairs or (b, a) in pairs
    for a, b in links:
        p, q = np.asarray(places[a], float), np.asarray(places[b], float)
        d = (q - p) / np.linalg.norm(q - p)
        c.segment(p + 0.12 * d, q - 0.12 * d, color="white", width=5.0)
        on = pick(strong, a, b)
        c.segment(p, q, color=colour if on else ink, width=2.6 if on else width)
        if pick(double, a, b):
            n = 0.085 * np.array([-d[1], d[0]])
            c.segment(p + n + 0.12 * d, q + n - 0.12 * d, color=ink, width=width)


def plate(c, at, words, size="", colour="ink", r=0.17):
    """A letter on a white ground."""
    c.circle(at, r, color=None, fill="white")
    c.text(at, words, size=size, color=colour)


# ------------------------------------------------------------------------------------------------ aquatolide in space
# The structure of 2012 (SMILES C/C1=C/CC[C@@]23C(=O)O[C@H]4[C@@H]2[C@@H](C1=O)[C@@H]3C4(C)C), the conformer of least energy of 20
# by ETKDGv3 (seed 1) and MMFF94, rdkit 2026.09.3, in angstroms. The names are the numbers of the paper. The corners 2 and 10 of the
# square lie on x, and the bridge 1-11 is above. Of the hydrogen atoms only those at C2 and C10 are kept.
SPACE = {
    "15": (-1.776, -3.399, 2.138),
    "7": (-1.187, -2.720, 0.937),
    "6": (-1.700, -2.844, -0.302),
    "5": (-1.212, -2.322, -1.630),
    "4": (0.115, -1.570, -1.654),
    "3": (-0.020, -0.149, -1.107),
    "12": (-0.361, 0.919, -2.229),
    "O1": (-0.259, 0.856, -3.443),
    "O": (-0.862, 2.019, -1.579),
    "1": (-0.680, 1.779, -0.179),
    "2": (-1.000, 0.275, 0.042),
    "9": (-0.010, -0.401, 1.022),
    "8": (0.045, -1.930, 1.231),
    "O2": (1.029, -2.522, 1.682),
    "10": (1.030, 0.275, 0.042),
    "11": (0.832, 1.800, 0.179),
    "13": (1.765, 2.553, -0.778),
    "14": (1.097, 2.314, 1.599),
    "H2": (-2.044, -0.030, -0.002),
    "H10": (2.041, -0.132, 0.014),
}
SPACE_BONDS = (("2", "3", 1), ("3", "10", 1), ("10", "9", 1), ("9", "2", 1), ("1", "2", 1), ("1", "11", 1), ("10", "11", 1), ("11", "13", 1), ("11", "14", 1),
               ("3", "12", 1), ("12", "O1", 2), ("12", "O", 1), ("O", "1", 1), ("3", "4", 1), ("4", "5", 1), ("5", "6", 1), ("6", "7", 2), ("7", "15", 1),
               ("7", "8", 1), ("8", "O2", 2), ("8", "9", 1), ("2", "H2", 1), ("10", "H10", 1))
SQUARE = ("2", "3", "9", "10")


def _put(p, turn, tilt, scale, at):
    """The point of the page, the depth and the factor of the perspective."""
    q = models.view(p, turn, tilt)
    f = models.EYE / (models.EYE - q[2])
    return np.asarray(at, float) + scale * f * q[:2], float(q[2]), f


def space(c, places, links, turn, tilt, scale, at, colour=RIGHT):
    """Balls and sticks from places with names, painted from back to front. The square of four carbon atoms is in colour with its
    numbers, the bonds between its corners are thick."""
    kind = {k: k[0] if k[0] in "OH" else "C" for k in places}
    spot = {k: _put(p, turn, tilt, scale, at) for k, p in places.items()}
    parts = []
    for a, b, order in links:
        u, v = np.asarray(places[a], float), np.asarray(places[b], float)
        cut = models.radius(kind[a]) / np.linalg.norm(v - u), 1 - models.radius(kind[b]) / np.linalg.norm(v - u)
        p, q = (_put(u + s * (v - u), turn, tilt, scale, at)[0] for s in cut)
        on = a in SQUARE and b in SQUARE
        n = np.array([-(q - p)[1], (q - p)[0]]) / (np.linalg.norm(q - p) + 1e-9) * 0.09 * scale
        for k in range(order):
            s = (2 * k - order + 1) * n
            parts.append(((spot[a][1] + spot[b][1]) / 2, lambda p=p + s, q=q + s, on=on: c.segment(p, q, color=colour if on else "ink", width=4.0 if on else 1.3)))
    for k, (p, z, f) in spot.items():
        r = scale * f * models.radius(kind[k])
        if k in SQUARE:
            parts.append((z, lambda p=p, r=r: c.circle(p, r, color=colour, width=1.2, fill=tint(colour, 0.8))))
            parts.append((z + 0.001, lambda p=p, k=k: c.text(p, k, size="footnotesize")))
        else:
            parts.append((z, lambda p=p, r=r, k=k: elements.atom(c, p, kind[k], r, "none")))
    for _, draw in sorted(parts, key=lambda e: e[0]):
        draw()


__all__ = ["A", "B", "C", "CARBON", "CELL", "DEV_A", "DEV_B", "FULL", "GREY", "Graph", "INFRARED", "INK", "MASS", "OUT", "PAPER", "PROTON", "RIGHT", "STEEL", "STRUT",
           "SPACE", "SPACE_BONDS", "S_A", "S_B", "VIEW", "WIDE", "WITNESS", "WRONG", "atoms", "board", "bonds", "box", "card", "cells", "clipping", "cross", "elements", "ellipse", "figure",
           "file", "hook", "link", "math", "models", "molecules", "np", "num", "page", "pin", "plate", "rotation", "sign", "space", "stamp", "strip", "suspect", "thread", "tint", "wire"]
