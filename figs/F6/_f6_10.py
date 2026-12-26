"""Shared by the figures of F6, Chapter 10: words, boxes, people without faces, sacks, cloth, plants, and the axes of a graph.

    page(c, FULL, 3.0)                              the canvas in centimetres
    person(c, 3, 1, VIOLET)                         a person as a head and shoulders, with the feet of the bust at (3, 1)
    sack(c, 3, 1, ["Bihar", "1897"], BLUE)          a sack with a label
    g = Graph(c, (1.4, 0.9, 13, 7), (1894, 1915), (0, 1800))    the frame of a graph; g.x(v) and g.y(v) are places on the page

The land and the crops come from data/F6/indigo-trade. A number that a source prints is blue, and one that we computed is black.
"""

import csv
import math
from pathlib import Path

from _f6 import CREAM, GREY, INK, SLIP, SOURCE, STRUT, TODAY, WOOD, canvas, chair, dot, land, strip, tint, today, when
from _f6 import page as paper

from chb.figlib import FULL, figure

ROOT = Path(__file__).resolve().parents[2]
W = 2.54 * FULL
page = canvas
SOFT = "#D1D5DB"                                        # the line of a thing that is not in question
VIOLET, BLUE, MADDER, RICE, TEA = "#7C3AED", "#1E3A8A", "#B3261E", "#4D7C0F", "#9A5B2A"


def rows(name):
    with open(ROOT / "data/F6/indigo-trade/extract" / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


CROP = {r["season"]: (int(r["acres"]), int(r["cwt"])) for r in rows("land-and-crop.csv")}
YEAR = {int(s[:4]): v for s, v in CROP.items()}         # by the first year of the season
assert len(YEAR) == 32 and min(YEAR) == 1894 and max(YEAR) == 1925


def short(year):
    """The name of a season, as 94-95 for 1894-95."""
    return f"{year % 100:02d}-{(year + 1) % 100:02d}"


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


def person(c, x, y, color=GREY, s=1.0, dash="solid"):
    """A person without a face: a head over shoulders. The bust is 1.0 s wide and 1.05 s high, with the middle of its foot at (x, y)."""
    pts = [(x + 0.5 * s * math.cos(math.pi * k / 24), y + 0.55 * s * math.sin(math.pi * k / 24)) for k in range(25)]
    c.polygon(pts, color=color, fill="white" if dash == "dashed" else tint(color, 0.6), width=1.1, dash=dash)
    c.circle((x, y + 0.78 * s), 0.25 * s, n=36, color=color, fill="white" if dash == "dashed" else tint(color, 0.75), width=1.1, dash=dash)


def sack(c, x, y, label, color=BLUE, w=2.2, h=2.6):
    """A sack that stands at the height y with its middle at x, with a white label."""
    cloth = "#E8DCC3"
    c.path([(x - 0.42 * w, y), (x + 0.42 * w, y), (x + 0.5 * w, y + 0.2 * h), (x + 0.46 * w, y + 0.66 * h), (x + 0.2 * w, y + 0.84 * h), (x - 0.2 * w, y + 0.84 * h),
            (x - 0.46 * w, y + 0.66 * h), (x - 0.5 * w, y + 0.2 * h)], closed=True, color=WOOD, fill=cloth, width=1.2)
    c.polygon([(x - 0.2 * w, y + 0.84 * h), (x + 0.2 * w, y + 0.84 * h), (x + 0.3 * w, y + h), (x + 0.1 * w, y + 0.93 * h), (x, y + h), (x - 0.1 * w, y + 0.93 * h), (x - 0.3 * w, y + h)],
              color=WOOD, fill=cloth, width=1.2)
    c.segment((x - 0.21 * w, y + 0.84 * h), (x + 0.21 * w, y + 0.84 * h), color=color, width=2.4)
    if label:
        n = len(label)
        mid = y + 0.4 * h
        box(c, x - 0.41 * w, mid - 0.22 * n - 0.05, x + 0.41 * w, mid + 0.22 * n + 0.05, INK, "white", 0.8, r=0.05)
        say(c, x, mid + 0.21 * (n - 1), label)


def cloth(c, x0, y0, x1, y1, color=BLUE, k=0.4, step=0.28):
    """A piece of woven cloth: a tint with thin threads both ways."""
    rect(c, x0, y0, x1, y1, None, tint(color, k), 0)
    thread = tint(color, max(0.0, k - 0.2)) if k < 0.98 else SOFT
    for i in range(1, round((x1 - x0) / step)):
        c.segment((x0 + i * step, y0), (x0 + i * step, y1), color=thread, width=0.5)
    for i in range(1, round((y1 - y0) / step)):
        c.segment((x0, y0 + i * step), (x1, y0 + i * step), color=thread, width=0.5)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=GREY, fill=None, width=0.9)


def plant(c, x, y, s=1.0, color=RICE):
    """A small bush: a stem and three pairs of leaves. It is s high."""
    c.segment((x, y), (x, y + s), color=color, width=1.2)
    for k, v in enumerate((0.35, 0.6, 0.85)):
        r = 0.34 * s * (1 - 0.2 * k)
        for d in (-1, 1):
            c.polygon([(x, y + v * s), (x + d * 0.55 * r, y + v * s + 0.38 * r), (x + d * r, y + v * s + 0.25 * r), (x + d * 0.6 * r, y + v * s + 0.02 * r)], color=color, fill=tint(color, 0.45), width=0.7)


class Graph:
    """A frame for a graph: rect is (x0, y0, x1, y1) in centimetres, xs and ys are the ranges of the two axes."""

    def __init__(self, c, rect, xs, ys):
        self.c, self.r, self.xs, self.ys = c, rect, xs, ys

    def x(self, v):
        return self.r[0] + (self.r[2] - self.r[0]) * (v - self.xs[0]) / (self.xs[1] - self.xs[0])

    def y(self, v):
        return self.r[1] + (self.r[3] - self.r[1]) * (v - self.ys[0]) / (self.ys[1] - self.ys[0])

    def frame(self, yticks, xticks=(), grid=True, low=0.33):
        """The two axes. A tick is a number, or a pair of the number and its word."""
        c, (x0, y0, x1, y1) = self.c, self.r
        for t in yticks:
            v, w = t if isinstance(t, tuple) else (t, f"{t:,}" if t >= 10_000 else str(t))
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

    def bar(self, a, b, v, color=SOURCE, k=0.35, base=0):
        rect(self.c, self.x(a), self.y(base), self.x(b), self.y(v), color, tint(color, k), 0.8)


__all__ = ["BLUE", "CREAM", "CROP", "FULL", "GREY", "Graph", "INK", "MADDER", "RICE", "SLIP", "SOFT", "SOURCE", "STRUT", "TEA", "TODAY", "VIOLET", "W", "WOOD", "YEAR", "bold", "box", "canvas", "chair",
           "cloth", "dot", "figure", "land", "math", "page", "paper", "person", "plant", "rect", "rows", "sack", "say", "short", "strip", "tint", "today", "when"]
