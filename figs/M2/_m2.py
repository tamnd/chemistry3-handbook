"""Shared by the figures of M2: the page in centimetres, words and boxes, and a scene in space with balls, lines and faces.

    page(c, 5.3, 2.6)
    s = Scene(c, at=(3, 3), k=2.0, turn=22, tilt=14)         # one unit of the crystal is 2 cm on the page
    s.box()                                                  # the cube, or any box with cell=((..), (..), (..))
    s.ball((0, 0, 0), "Cl", r=0.13, charge=-1)
    s.point((0.5, 0.5, 0))                                   # a point of the lattice: a dark diamond and no atom
    s.face([(1, 0, 0), (0, 1, 0), (0, 0, 1)], ONE)           # a piece of a plane, half clear
    s.paint()                                                # from back to front

In space x goes right, y goes away from the reader and z goes up. A positive ion is the smaller ball. A place that is empty is a
ring with a dashed line. The numbers of a cell come from the data set cells-of-m2.
"""

import csv
import itertools
import math
import os

import numpy as np

from chb.figlib import FILL, tint
from chb.figlib import elements as el

ONE, TWO, THREE = "#1D4ED8", "#B45309", "#0F6868"
RIGHT, WRONG, GREY = "#0F6868", "#BE123C", "#6B7280"
NIGHT = "#1F2937"                                         # dark paper
STRUT = r"\strut "                                        # keeps the words of a row on one line
FCC = ((0, 0, 0), (0.5, 0.5, 0), (0.5, 0, 0.5), (0, 0.5, 0.5))
CUBE = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
HERE = os.path.dirname(os.path.abspath(__file__))


def cells(name):
    """The rows of data/M2/cells-of-m2/extract/NAME.csv, by the number of the record."""
    with open(os.path.join(HERE, "..", "..", "data", "M2", "cells-of-m2", "extract", name + ".csv"), encoding="utf-8") as f:
        return {row["record"]: row for row in csv.DictReader(f)}


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, text, colour="ink", pos="center", **kw):
    """Words on one line at (x, y); a text that starts with $ is math."""
    kw.setdefault("gap", 0)
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, **kw)


def lines(c, x, y, rows, colour="ink", pos="center", leading=0.42):
    """Words on more than one line, with their middle at the height y."""
    for k, t in enumerate(rows):
        words(c, x, y + leading * ((len(rows) - 1) / 2 - k), t, colour, pos)


def panel(c, x0, y0, x1, y1, colour="muted", k=0.94, width=0.8, dash="solid"):
    c.rounded_rect(x0, y0, x1, y1, 0.12, fill=tint(colour, k), color=colour, width=width, layer=FILL, dash=dash)


def box(c, x, y, w, h, rows, colour=GREY, strong=False, line=0.42):
    """An idea in a box with its middle at (x, y)."""
    rows = [rows] if isinstance(rows, str) else list(rows)
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=colour, width=1.4 if strong else 0.8,
                   fill=tint(colour, 0.8 if strong else 0.92))
    lines(c, x, y, rows, leading=line)


def cross(c, x, y, r=0.2, colour=WRONG, width=1.8):
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=1.8):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


def letter(c, x, y, t):
    """The capital letter that names a panel."""
    c.text((x, y), rf"\textbf{{{t}}}", gap=0)


def ball(c, p, symbol, r, charge=0, show="symbol", pale=False):
    """An atom or an ion on the page. A pale one belongs to the next cell."""
    if pale:
        c.circle(p, r, fill=tint(el.colour(symbol), 0.65), color="muted", width=0.5)
    else:
        el.atom(c, p, symbol, r=r, show=show, charge=charge)


def mark(c, p, r=0.09, colour="ink"):
    """A point of the lattice: a dark diamond with a white rim, so that it shows on an ion and between ions."""
    x, y = p
    c.polygon([(x - 1.7 * r, y), (x, y + 1.7 * r), (x + 1.7 * r, y), (x, y - 1.7 * r)], fill="white", color="white", width=0.3)
    c.polygon([(x - 1.2 * r, y), (x, y + 1.2 * r), (x + 1.2 * r, y), (x, y - 1.2 * r)], fill=colour, color=colour, width=0.3)


class Scene:
    """Balls, lines, faces and lattice points of a crystal, seen from far away. All places are shares of the three edges in `cell`."""

    def __init__(self, c, at, k, turn=20.0, tilt=13.0, cell=CUBE, middle=(0.5, 0.5, 0.5)):
        self.c, self.at, self.k, self.cell = c, np.asarray(at, float), k, np.asarray(cell, float)
        a, b = math.radians(turn), math.radians(tilt)
        self.right = np.array([math.cos(a), -math.sin(a), 0.0])
        away = np.array([math.sin(a), math.cos(a), 0.0])
        self.up = math.sin(b) * away + math.cos(b) * np.array([0.0, 0.0, 1.0])
        self.eye = -math.cos(b) * away + math.sin(b) * np.array([0.0, 0.0, 1.0])
        self.middle, self.parts = np.asarray(middle, float) @ self.cell, []
        self.rods, self.rooms = [], []                      # the lines before the cut, and the balls as (middle, radius) in space

    def on(self, p):
        """The point p of the cell on the page, in centimetres."""
        q = np.asarray(p, float) @ self.cell - self.middle
        return self.at + self.k * np.array([q @ self.right, q @ self.up])

    def deep(self, p):
        return float((np.asarray(p, float) @ self.cell - self.middle) @ self.eye)

    def ball(self, p, symbol, r=0.13, charge=0, show="symbol", pale=False):
        self.rooms.append((np.asarray(p, float) @ self.cell, r))
        self.parts.append((self.deep(p), 2, ("ball", self.on(p), symbol, r * self.k, charge, show, pale)))

    def point(self, p, r=0.09, colour="ink"):
        self.parts.append((self.deep(p) + 0.03, 3, ("point", self.on(p), r, colour)))

    def ring(self, p, r=0.13):
        self.parts.append((self.deep(p), 2, ("ring", self.on(p), r * self.k)))

    def line(self, p, q, colour="ink", width=0.8, dash="solid", n=6):
        self.rods.append((np.asarray(p, float), np.asarray(q, float), colour, width, dash, 1 if dash != "solid" else n))

    def free(self, p, q):
        """The parts of the line from p to q that lie outside all balls, as pairs of shares from 0 to 1."""
        a, d = p @ self.cell, (q - p) @ self.cell
        hidden = []
        for m, r in self.rooms:
            half, square = (a - m) @ d / (d @ d), ((a - m) @ (a - m) - r * r) / (d @ d)
            if half * half > square:
                w = math.sqrt(half * half - square)
                hidden.append((-half - w, -half + w))
        out, at = [], 0.0
        for u, v in sorted(hidden):
            if min(u, 1.0) > at:
                out.append((at, min(u, 1.0)))
            at = max(at, v)
        return [*out, (at, 1.0)] if at < 1 else out

    def cut(self):
        """Put the free parts of all lines among the other parts, in short pieces, so that each piece has its own depth."""
        for p, q, colour, width, dash, n in self.rods:
            for u, v in self.free(p, q):
                for i in range(n):
                    a, b = (p + (q - p) * (u + (v - u) * j / n) for j in (i - 0.02 * (i > 0), i + 1))
                    self.parts.append((self.deep((a + b) / 2) - 1e-3, 1, ("line", self.on(a), self.on(b), colour, width, dash)))
        self.rods, self.rooms = [], []

    def arrow(self, p, q, colour="ink", width=1.4):
        self.parts.append((self.deep(q) + 0.05, 4, ("arrow", self.on(p), self.on(q), colour, width)))

    def box(self, corner=(0, 0, 0), steps=CUBE, colour="ink", width=0.8, dash="solid"):
        """The twelve edges of a box that begins at `corner` and has the three steps, in shares of the cell."""
        s, o = np.asarray(steps, float), np.asarray(corner, float)
        for i in range(3):
            j, m = (i + 1) % 3, (i + 2) % 3
            for u, v in itertools.product((0, 1), repeat=2):
                a = o + u * s[j] + v * s[m]
                self.line(a, a + s[i], colour, width, dash)

    def face(self, pts, colour=ONE, k=0.45, opacity=0.6, edge=None, depth=None):
        z = float(np.mean([self.deep(p) for p in pts])) if depth is None else depth
        self.parts.append((z, 0, ("face", [self.on(p) for p in pts], colour, k, opacity, edge or colour)))

    def paint(self):
        c = self.c
        self.cut()
        done = sorted(self.parts, key=lambda t: t[:2])
        balls = [(k, d[1], d[3]) for k, (_, _, d) in enumerate(done) if d[0] == "ball"]
        for k, (_, _, d) in enumerate(done):
            if d[0] == "line":
                c.segment(d[1], d[2], color=d[3], width=d[4], dash=d[5])
            elif d[0] == "arrow":
                c.arrow(d[1], d[2], color=d[3], width=d[4])
            elif d[0] == "ring":
                c.circle(d[1], d[2], color="muted", width=0.8, dash="dashed")
            elif d[0] == "draw":                            # a part that another helper draws, such as a ball in a chosen colour
                d[1](c)
            elif d[0] == "point":
                mark(c, d[1], d[2], d[3])
            elif d[0] == "face":
                c.polygon(d[1], fill=tint(d[2], d[3]), color=d[5], width=0.8, opacity=d[4])
            else:
                _, p, s, r, q, show, pale = d
                clear = all(math.dist(p, a) > 0.6 * r + t for j, a, t in balls if j > k)
                ball(c, p, s, r, q, show if clear or show != "symbol" else "none", pale)
        self.parts = []


def salt_sites(lo=(0, 0, 0), hi=(1, 1, 1)):
    """The ions of sodium chloride from the corner lo to the corner hi, with those on the walls: (place, symbol, charge)."""
    out = []
    n = [range(round(2 * a), round(2 * b) + 1) for a, b in zip(lo, hi, strict=True)]
    for i, j, k in itertools.product(*n):
        out.append(((i / 2, j / 2, k / 2), *(("Na", 1) if (i + j + k) % 2 else ("Cl", -1))))
    return out


__all__ = ["CUBE", "FCC", "GREY", "NIGHT", "ONE", "RIGHT", "STRUT", "THREE", "TWO", "WRONG", "Scene", "ball", "box", "cells", "cross", "hook",
           "letter", "lines", "mark", "page", "panel", "salt_sites", "tint", "words"]
