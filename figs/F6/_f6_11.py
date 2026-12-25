"""Shared by the figures of F6, Chapter 11: words, boxes, balls with a charge, beakers, sacks, cubes, and the axes of a graph.

    page(c, FULL, 3.0)                              the canvas in centimetres
    ball(c, 3, 1, 0.2, "+", RED)                    a particle with its charge
    beaker(c, 1, 0.5, 5, 4)                         a glass with water in it
    g = Graph(c, (1.4, 0.9, 13, 7), (1.3, 1.8), (68, 78))    the frame of a graph; g.x(v) and g.y(v) are places on the page

The lines of Moseley come from data/P1/moseley-1914, the weighings from data/F6/curie-1902. A number that a source prints is blue, one that
we computed is black, and a number of today is a green ring.
"""

import csv
import math
from pathlib import Path

from _f6 import CREAM, GREY, INK, SLIP, SOURCE, STRUT, TODAY, WOOD, canvas, chair, dot, strip, tint, today, when
from _f6 import page as paper

from chb.figlib import FULL, figure

ROOT = Path(__file__).resolve().parents[2]
W = 2.54 * FULL
page = canvas
SOFT = "#D1D5DB"                                        # the line of a thing that is not in question
RED, GREEN, VIOLET, WATER = "#B3261E", "#15803D", "#7C3AED", "#EAF3FA"
BA, RA = 137, 225                                       # the atomic weights of the thesis
RYD = 1215.2                                            # Q = sqrt(RYD / wavelength), the K rule in angstrom


def rows(path):
    with open(ROOT / path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


K = {int(r["N"]): float(r["alpha_1e-8cm"]) for r in rows("data/P1/moseley-1914/extract/k-lines.csv")}
L = {int(r["N"]): float(r["alpha_1e-8cm"].strip("()")) for r in rows("data/P1/moseley-1914/extract/l-lines.csv")}
WEIGHTS = {int(r["N"]): float(r["weight"]) for r in rows("data/P1/moseley-1914/extract/weights-1913.csv")}


def q_of(wave):
    return math.sqrt(RYD / wave)


def k_line(place):
    """The strongest K line that the rule of 1913 foretells, in angstrom."""
    return RYD / (place - 1) ** 2


def l_line(place):
    """The strongest L line that the rule of 1914 foretells, in angstrom."""
    return (81.0 / (place - 7.4)) ** 2


def mean(share):
    """The mean atomic weight of barium and radium with this share of radium atoms."""
    return BA + (RA - BA) * share


def share(m):
    return (m - BA) / (RA - BA)


def say(c, x, y, words, pos="center", color=INK, size="footnotesize", lead=0.42):
    """Words on one or several lines. words is a string or a list of strings; y is the height of the first line."""
    for k, line in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - k * lead), STRUT + line, pos=pos, gap=0, color=color, size=size)


def bold(words):
    return rf"\textbf{{{words}}}"


def box(c, x0, y0, x1, y1, color=GREY, fill="white", width=0.8, dash="solid", r=0.09):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, dash=dash)


def rect(c, x0, y0, x1, y1, color=GREY, fill="white", width=0.8, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=fill, width=width, **kw)


def arrow(c, a, b, color=GREY, width=1.3, **kw):
    c.path([a, b], color=color, width=width, arrow="->", **kw)


def person(c, x, y, color=GREY, s=1.0):
    """A person without a face: a head over shoulders. The bust is 1.0 s wide and 1.05 s high, with the middle of its foot at (x, y)."""
    pts = [(x + 0.5 * s * math.cos(math.pi * k / 24), y + 0.55 * s * math.sin(math.pi * k / 24)) for k in range(25)]
    c.polygon(pts, color=color, fill=tint(color, 0.6), width=1.1)
    c.circle((x, y + 0.78 * s), 0.25 * s, n=36, color=color, fill=tint(color, 0.75), width=1.1)


def sack(c, x, y, w=1.7, h=2.0):
    """A sack that stands at the height y with its middle at x."""
    cloth = "#D9C3A0"
    c.path([(x - 0.42 * w, y), (x + 0.42 * w, y), (x + 0.5 * w, y + 0.2 * h), (x + 0.46 * w, y + 0.66 * h), (x + 0.2 * w, y + 0.84 * h), (x - 0.2 * w, y + 0.84 * h),
            (x - 0.46 * w, y + 0.66 * h), (x - 0.5 * w, y + 0.2 * h)], closed=True, color=WOOD, fill=cloth, width=1.2)
    c.polygon([(x - 0.2 * w, y + 0.84 * h), (x + 0.2 * w, y + 0.84 * h), (x + 0.3 * w, y + h), (x + 0.1 * w, y + 0.93 * h), (x, y + h), (x - 0.1 * w, y + 0.93 * h), (x - 0.3 * w, y + h)],
              color=WOOD, fill=cloth, width=1.2)
    c.segment((x - 0.21 * w, y + 0.84 * h), (x + 0.21 * w, y + 0.84 * h), color=WOOD, width=2.4)


def ball(c, x, y, r, sign="", color=GREY, k=0.7):
    """A particle, with its charge inside as a drawn plus or minus."""
    c.circle((x, y), r, n=36, color=color, fill=tint(color, k), width=1.0)
    if sign:
        c.segment((x - 0.5 * r, y), (x + 0.5 * r, y), color=INK, width=1.1)
        if sign.startswith("+"):
            c.segment((x, y - 0.5 * r), (x, y + 0.5 * r), color=INK, width=1.1)


def beaker(c, x0, y0, x1, y1, level=0.85, fill=WATER):
    """A glass with water in it, open at the top."""
    top = y0 + level * (y1 - y0)
    rect(c, x0, y0, x1, top, None, fill, 0)
    c.segment((x0, top), (x1, top), color=SOURCE, width=0.7)
    c.path([(x0 - 0.12, y1), (x0, y1 - 0.12), (x0, y0), (x1, y0), (x1, y1 - 0.12), (x1 + 0.12, y1)], color=GREY, width=1.6)
    return top


def spots(x0, y0, x1, y1, n, m, seed=3):
    """n places in a field, at least m apart, always the same ones for the same seed."""
    state, out = seed, []
    for _ in range(200_000):
        state = (1_103_515_245 * state + 12_345) % 2**31
        u = state / 2**31
        state = (1_103_515_245 * state + 12_345) % 2**31
        p = (x0 + (x1 - x0) * u, y0 + (y1 - y0) * state / 2**31)
        if all(math.dist(p, q) > m for q in out):
            out.append(p)
        if len(out) == n:
            return out
    raise ValueError("the field is too small for so many particles")


def cube(c, x, y, s, full, color=SOURCE, faint=()):
    """A cube of Lewis, seen a little from above, with the lower left front corner at (x, y). full holds the names of the corners that have an
    electron: three signs each, left or right (l, r), down or up (d, u), front or back (f, b). Gives the places of the corners."""
    at = {a + b + d: (x + s * (a == "r") + 0.42 * s * (d == "b"), y + s * (b == "u") + 0.34 * s * (d == "b")) for a in "lr" for b in "du" for d in "fb"}
    for p in at:
        for k, pair in enumerate(("lr", "du", "fb")):
            if p[k] == pair[0]:
                q = p[:k] + pair[1] + p[k + 1:]
                hidden = "ldb" in (p, q)
                c.segment(at[p], at[q], color=SOFT if hidden else GREY, width=0.8 if hidden else 1.1)
    for p, place in at.items():
        if p in full:
            c.circle(place, 0.1, n=30, color=color, fill=color, width=0.8)
        elif p in faint:
            c.circle(place, 0.1, n=30, color=SLIP, fill="white", width=1.3)
    return at


class Graph:
    """A frame for a graph: rect is (x0, y0, x1, y1) in centimetres, xs and ys are the ranges of the two axes."""

    def __init__(self, c, rect, xs, ys):
        self.c, self.r, self.xs, self.ys = c, rect, xs, ys

    def x(self, v):
        return self.r[0] + (self.r[2] - self.r[0]) * (v - self.xs[0]) / (self.xs[1] - self.xs[0])

    def y(self, v):
        return self.r[1] + (self.r[3] - self.r[1]) * (v - self.ys[0]) / (self.ys[1] - self.ys[0])

    def at(self, a, b):
        return self.x(a), self.y(b)

    def line(self, pts, **kw):
        self.c.path([self.at(*p) for p in pts], **kw)

    def frame(self, yticks, xticks=(), grid=True, low=0.33):
        """The two axes. A tick is a number, or a pair of the number and its word."""
        c, (x0, y0, x1, y1) = self.c, self.r
        for t in yticks:
            v, w = t if isinstance(t, tuple) else (t, str(t))
            if grid:
                c.segment((x0, self.y(v)), (x1, self.y(v)), color="#E5E7EB", width=0.6)
            c.segment((x0 - 0.08, self.y(v)), (x0, self.y(v)), color=GREY, width=1.0)
            say(c, x0 - 0.15, self.y(v), w, pos="left", color=GREY)
        for t in xticks:
            v, w = t if isinstance(t, tuple) else (t, str(t))
            c.segment((self.x(v), y0 - 0.08), (self.x(v), y0), color=GREY, width=1.0)
            say(c, self.x(v), y0 - low, w, color=GREY)
        c.segment((x0, y0), (x1, y0), color=GREY, width=1.1)
        c.segment((x0, y0), (x0, y1), color=GREY, width=1.1)


def scale(c, x0, x1, y, first, last, ticks, names=None):
    """A straight scale with ticks, for one kind of number. Gives a function from a number to its place."""
    at = lambda v: x0 + (x1 - x0) * (v - first) / (last - first)
    c.segment((x0, y), (x1, y), color=GREY, width=1.2)
    for t in ticks:
        c.segment((at(t), y - 0.09), (at(t), y + 0.09), color=GREY, width=1.0)
        say(c, at(t), y - 0.36, (names or {}).get(t, str(t)), color=GREY)
    return at


__all__ = ["BA", "CREAM", "FULL", "GREEN", "GREY", "Graph", "INK", "K", "L", "RA", "RED", "SLIP", "SOFT", "SOURCE", "STRUT", "TODAY", "VIOLET", "W", "WATER", "WEIGHTS", "WOOD", "arrow", "ball",
           "beaker", "bold", "box", "canvas", "chair", "cube", "dot", "figure", "k_line", "l_line", "math", "mean", "page", "paper", "person", "q_of", "rect", "rows", "sack", "say", "scale",
           "share", "spots", "strip", "tint", "today", "when"]
