"""Shared by the figures of F6, Chapter 14: words, boxes, doors, people without a face, a table, and the axes of a graph.

The counts of this volume come from data/F6/names-and-sources, the prizes from data/F6/nobel-1901-1945. A number that a source prints
is blue, one that we computed is black, and what is missing is grey and dashed.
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
SOFT = "#D1D5DB"
WOMAN, NONE = "#7C3AED", "#B45309"                       # women, and lines without a name
DOORS = ("work", "print", "citation", "schoolbook")
TASKS = ("mould", "lead", "extract", "vessels", "night", "animals", "patients", "growing", "pots")
HANDS = (("Alexander Fleming", (0,)), ("Howard Florey", (1,)), ("Ernst Chain", (2,)), ("Norman Heatley", (2, 3, 4)), ("Margaret Jennings", (5,)),
         ("Mary Ethel Florey", (6,)), ("six women", (7,)), ("potters, no name", (8,)))


def rows(path):
    with open(ROOT / path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def laureates():
    return rows("data/F6/nobel-1901-1945/extract/laureates.csv")


def names():
    return rows("data/F6/names-and-sources/extract/names.csv")


def sources():
    return rows("data/F6/names-and-sources/extract/sources.csv")


def by_lot(p, k, n=43):
    """The chance of exactly k women among n names that are drawn by lot, when the share of women is p."""
    return math.comb(n, k) * p**k * (1 - p) ** (n - k)


def two_or_fewer(p):
    return sum(by_lot(p, k) for k in range(3))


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


def door(c, x, y, w=1.3, h=2.3, colour=WOOD, ajar=0.0, sign=""):
    """A door with its frame. Its foot stands at the height y with the middle at x. ajar from 0 (shut) to 1 turns the leaf away."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], color=colour, fill="white" if ajar else tint(colour, 0.7), width=2.0)
    if ajar:
        b, d = w * (1 - 0.62 * ajar), 0.16 * ajar
        c.polygon([(x - w / 2, y), (x - w / 2 + b, y - d), (x - w / 2 + b, y + h - d - 0.05), (x - w / 2, y + h)], color=colour, fill=tint(colour, 0.7), width=1.2)
        c.circle((x - w / 2 + b - 0.14, y + 0.46 * h - d), 0.06, color=colour, fill=colour)
    else:
        for a, b in ((0.1, 0.45), (0.55, 0.9)):
            rect(c, x - 0.32 * w, y + a * h, x + 0.32 * w, y + b * h, colour, tint(colour, 0.8), 0.7)
        c.circle((x + 0.4 * w, y + 0.5 * h), 0.06, color=colour, fill=colour)
    if sign:
        say(c, x, y + h + 0.32, bold(sign))


def mark(c, x, y, state, r=0.15):
    """Is the name there? full: it stands there. part: only sometimes, or late. gone: it is missing. open: a question for the reader."""
    if state == "full":
        c.circle((x, y), r, n=36, color=SOURCE, fill=SOURCE, width=1.0)
    elif state == "part":
        c.circle((x, y), r, n=36, color=SLIP, fill="white", width=1.8)
        c.circle((x, y), 0.4 * r, n=24, color=SLIP, fill=SLIP, width=0.5)
    elif state == "gone":
        c.circle((x, y), r, n=36, color=GREY, fill="white", width=1.2, dash="dashed")
    elif state == "open":
        say(c, x, y, bold("?"), color=TODAY, size="")
    else:
        raise ValueError(state)


def table(c, x0, top, widths, head, lines, lead=0.5, fill="#F3F4F6", size="footnotesize"):
    """A table with its head on a grey ground. Words begin at the left of each column. Gives the height of the lowest line."""
    xs, x = [], x0
    for w in widths:
        xs.append(x + 0.12)
        x += w
    rect(c, x0, top - lead, x, top, None, fill, 0)
    for u, w in zip(xs, head, strict=True):
        say(c, u, top - lead / 2, bold(w), pos="right", size=size)
    y = top - lead
    for line in lines:
        n = max(len(w) if isinstance(w, list) else 1 for w in line)
        h = lead + (n - 1) * 0.42
        for u, w in zip(xs, line, strict=True):
            m = len(w) if isinstance(w, list) else 1
            say(c, u, y - h / 2 + (m - 1) * 0.21, w, pos="right", size=size)
        y -= h
        c.segment((x0, y), (x, y), color=SOFT, width=0.6)
    return y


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
            say(c, x0 - 0.15, self.y(v), w, pos="left", color=GREY)
        for t in xticks:
            v, w = t if isinstance(t, tuple) else (t, str(t))
            c.segment((self.x(v), y0 - 0.08), (self.x(v), y0), color=GREY, width=1.0)
            say(c, self.x(v), y0 - low, w, color=GREY)
        c.segment((x0, y0), (x1, y0), color=GREY, width=1.1)
        c.segment((x0, y0), (x0, y1), color=GREY, width=1.1)


def bar(c, x0, y, length, h, colour, words="", after=""):
    """A flat bar from x0 to the right, with a word before it and a number behind it."""
    rect(c, x0, y - h / 2, x0 + length, y + h / 2, None, colour, 0)
    if words:
        say(c, x0 - 0.15, y, words, pos="left")
    if after:
        say(c, x0 + length + 0.12, y, after, pos="right")


__all__ = ["CREAM", "DOORS", "FULL", "GREY", "Graph", "HANDS", "INK", "NONE", "SLIP", "SOFT", "SOURCE", "STRUT", "TASKS", "TODAY", "W", "WOMAN", "WOOD", "arrow", "bar", "bold", "box",
           "by_lot", "canvas", "chair", "door", "dot", "figure", "laureates", "mark", "math", "names", "page", "paper", "person", "rect", "rows", "say", "sources", "strip", "table", "tint",
           "today", "two_or_fewer", "when"]
