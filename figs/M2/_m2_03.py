"""Shared by the figures of M2, Chapter 3: packed layers from above and from the side, balls with a light spot, rows of letters with their marks.

One unit of length in the plane is the distance d of two neighbours. The three places of a layer are A (0, 0), B and C, each one step of
d/sqrt(3) further. The colours are the same in all figures: A teal, B ochre, C violet. A layer with the mark h is dark, one with c is light.
"""

import csv
import itertools
import math
import os

import numpy as np
from _m2_02 import (
    AXIS,
    FIRST,
    GREY,
    LIGHT,
    PLANE,
    RIGHT,
    SECOND,
    WRONG,
    Cell,
    Space,
    cross,
    hook,
    page,
    words,
)
from chb.figlib import tint

__all__ = [
    "AXIS",
    "BALL",
    "FIRST",
    "GREY",
    "INK",
    "LIGHT",
    "PLANE",
    "RIGHT",
    "RISE",
    "SECOND",
    "STEP",
    "WRONG",
    "Axes",
    "Cell",
    "H",
    "Space",
    "box",
    "cross",
    "data",
    "globe",
    "hook",
    "marks",
    "page",
    "patch",
    "record",
    "shift",
    "side",
    "strip",
    "words",
]

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M2")
INK = {"A": "#0F6868", "B": "#C77700", "C": "#6D28D9"}
BALL = {k: tint(v, 0.55) for k, v in INK.items()}
H = {"h": "#1F3A5F", "c": "#C6D9EC"}
STEP, RISE = 1 / (2 * math.sqrt(3)), math.sqrt(2 / 3)              # from the row A to the row B seen from the side, and the height of a layer


def data(folder, name):
    with open(os.path.join(DATA, folder, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def record(number):
    """The letters of one stack of the data set polytypes, from the bottom to the top."""
    return "".join(r["letter"] for r in data("polytypes", "layers") if r["record"] == str(number))


def marks(letters):
    """h where the layers on both sides have the same letter, c where they differ. The row goes on without end."""
    n = len(letters)
    assert all(letters[i] != letters[(i + 1) % n] for i in range(n))
    return "".join("h" if letters[i - 1] == letters[(i + 1) % n] else "c" for i in range(n))


def shift(letter):
    """The place of a layer in the plane, in units of d."""
    k = "ABC".index(letter)
    return np.array([0.5 * k, STEP * k])


def patch(letter, na, nb, start=(0, 0)):
    """The middles of a rhombus of na times nb balls."""
    return [shift(letter) + np.array([i + 0.5 * j, j * math.sqrt(3) / 2]) for i in range(start[0], start[0] + na) for j in range(start[1], start[1] + nb)]


def globe(c, x, r, colour, width=0.6, edge="ink", spot=True, n=48):
    """A ball with a light spot on the upper left side."""
    x = np.asarray(x, float)
    c.circle(tuple(x), r, n=n, fill=colour, color=edge, width=width)
    if spot:
        c.circle(tuple(x + r * np.array([-0.32, 0.36])), 0.3 * r, n=24, fill=tint(colour, 0.6) if colour.startswith("#") else "#FFFFFF", color=None)


def side(c, letters, at, d, columns=3, r=0.27, line=True, colour=None, height=1.0):
    """A stack from the side, along a row of balls, with small balls. at is the place of the first ball of the lowest layer if it is A.
    A zigzag joins one ball of each layer with the ball of the next one that lies one step beside it. Returns the heights of the layers."""
    x0, y0 = at
    wide = d * math.sqrt(3) / 2
    ys = [y0 + k * d * RISE * height for k in range(len(letters))]
    at_ = [x0 + wide * "ABC".index(letters[0]) / 3]
    for a, b in itertools.pairwise(letters):
        step = ("ABC".index(b) - "ABC".index(a) + 1) % 3 - 1
        at_.append(at_[-1] + wide * step / 3)
    if line:
        k = (columns - 1) // 2
        c.path([(x + k * wide, y) for x, y in zip(at_, ys, strict=True)], color=GREY, width=1.6)
    for t, y in zip(letters, ys, strict=True):
        for i in range(columns):
            x = x0 + wide * ("ABC".index(t) / 3 + i)
            c.circle((x, y), r * d, n=36, fill=(colour or BALL)[t], color="ink", width=0.6)
    return ys


def box(c, x, y, w, h, fill, text="", ink="ink", edge="ink", width=0.5, size="small"):
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, fill=fill, color=edge, width=width)
    if text:
        c.text((x + w / 2, y + h / 2), r"\strut " + text, pos="center", color=ink, size=size)


def strip(c, letters, x, y, w, h, show="letters", signs=None, size="small"):
    """A row of layers as boxes from left to right, dark for h and light for c."""
    for k, (t, m) in enumerate(zip(letters, signs or marks(letters), strict=True)):
        box(c, x + k * w, y, w, h, H[m], t if show == "letters" else m if show == "marks" else "", "#FFFFFF" if m == "h" else "ink", size=size)


class Axes:
    """Two plain axes in a box (left, bottom, right, top) in centimetres, for the range x0 to x1 and y0 to y1. log makes both logarithmic."""

    def __init__(self, c, where, x, y, log=False):
        self.c, self.where, self.x, self.y, self.log = c, where, x, y, log
        l, b, r, t = where
        c.path([(l, t), (l, b), (r, b)], color="ink", width=0.8)

    def _at(self, v, lo, hi, p, q):
        if self.log:
            v, lo, hi = math.log(v), math.log(lo), math.log(hi)
        return p + (v - lo) / (hi - lo) * (q - p)

    def __call__(self, x, y):
        l, b, r, t = self.where
        return self._at(x, *self.x, l, r), self._at(y, *self.y, b, t)

    def ticks(self, xs=(), ys=(), form="{:g}", grid=False):
        c, (l, b, r, _) = self.c, self.where
        for v in xs:
            x = self(v, self.y[0])[0]
            c.segment((x, b), (x, b - 0.1), color="ink", width=0.8)
            words(c, x, b - 0.33, form.format(v), size="small")
        for v in ys:
            y = self(self.x[0], v)[1]
            c.segment((l, y), (l - 0.1, y), color="ink", width=0.8)
            words(c, l - 0.16, y, form.format(v), pos="left", gap=0, size="small")
            if grid:
                c.segment((l, y), (r, y), color=LIGHT, width=0.4, layer=0)
