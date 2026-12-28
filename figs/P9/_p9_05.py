"""Shared by the figures of P9, Chapter 5: the page in centimetres, a plot, cards, a flask, a cell, a lamp, tables, and the numbers of the chapter.

A straight arrow is light, a wavy arrow is no light (docs/plan/volumes/P9.md). A filled dot was measured, an open ring is invented, and a
curve that we computed has the word "model" or a formula beside it. The reference is ochre and the unknown is blue. The three scales for acetone
have one colour, one kind of line and one kind of mark each, so that a figure reads in grey too.
"""

import csv
import math
from pathlib import Path

import numpy as np
from chb.figlib import BACK, FILL, FULL, MARK, figure, tint

W = 2.54 * FULL                                            # the width of the page in centimetres
INK, GREY = "#1F2328", "#6B7280"
LIGHT, REACT, WRONG = "#6D28D9", "#15803D", "#BE123C"      # photons, a reaction, a mistake
REF, UNKNOWN, GLASS = "#A16207", "#1D4ED8", "#5B8DB8"
SCALES = {0.37: ("#0F766E", "solid"), 0.45: ("#A16207", "dashed"), 0.535: ("#9D174D", "dotted")}
WHO = {0.37: "Blitz 2006", 0.45: "Somnitz 2005", 0.535: "Rajakumar 2008"}
STRUT = r"\strut "
KJ_NM = 119_627                                            # a mole of photons of 1 nm in kJ, from N_A, h and c
DATA = Path(__file__).resolve().parents[2] / "data" / "P9"


def rows(folder, name):
    with open(DATA / folder / "extract" / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


ACETONE = [(float(r["wavelength_nm"]), float(r["yield_against_248"]), float(r["yield_error"])) for r in rows("acetone-helium", "lines.csv")]
RULER = rows("reference-that-moved", "yields.csv")


def taken(a):
    """The share of the light that a solution of the absorbance a takes."""
    return 1 - 10 ** -np.asarray(a, float)


# ---------------------------------------------------------------------------------------------------- page and words
def page(c, height):
    """The canvas in centimetres with the lower left corner at (0, 0). height is the one of the figure in inches."""
    c.view(0, W, 0, 2.54 * height)


def words(c, x, y, text, pos="center", color=INK, **more):
    """Words with their middle, their left end (pos="right") or their right end (pos="left") at (x, y)."""
    c.text((x, y), STRUT + text, pos=pos, color=color, gap=0, **more)


def lines(c, x, y, texts, step=0.44, **kw):
    """Lines of words under each other. (x, y) is the place of the first one."""
    for k, text in enumerate(texts):
        words(c, x, y - k * step, text, **kw)


def bold(t):
    return rf"\textbf{{{t}}}"


def card(c, x0, y0, x1, y1, color=GREY, k=0.94, width=0.9, fill=None):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=color, width=width, fill=fill or tint(color, k), layer=FILL)


def grid(c, x0, y1, wide, high, head=None):
    """A table. wide: the widths of the columns, high: the heights of the rows from above. Gives the left ends of the columns and the middles of the rows."""
    x1 = x0 + sum(wide)
    if head:
        c.polygon([(x0, y1 - high[0]), (x1, y1 - high[0]), (x1, y1), (x0, y1)], fill=tint(head, 0.88), color=None, layer=BACK)
    y, ys = y1, []
    c.segment((x0, y1), (x1, y1), color=INK, width=1.0)
    for k, h in enumerate(high):
        ys.append(y - h / 2)
        y -= h
        c.segment((x0, y), (x1, y), color=INK if k == len(high) - 1 else GREY, width=1.0 if k == len(high) - 1 else 0.6)
    return [x0 + sum(wide[:k]) for k in range(len(wide))], ys


# ---------------------------------------------------------------------------------------------------- light and things
def ray(c, p, q, color=LIGHT, width=1.6, dash="solid"):
    """Light on its way: a straight arrow."""
    c.path([p, q], color=color, width=width, dash=dash, arrow="->")


def heat(c, p, q, color=GREY, waves=4, high=0.1, width=1.3):
    """A way without light: a wavy arrow."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    end = d - 0.25
    way = []
    for k in range(20 * waves + 1):
        s, h = end * k / (20 * waves), high * math.sin(math.tau * k / 20)
        way.append((p[0] + s * u[0] - h * u[1], p[1] + s * u[1] + h * u[0]))
    c.path(way, color=color, width=width)
    c.path([way[-1], q], color=color, width=width, arrow="->")


def step(c, p, q, color=INK, width=1.6):
    """A thick plain arrow for "then", drawn as an open head. It is no light."""
    c.path([p, q], color=color, width=width, arrow="->")


def stream(c, points, wide, color=LIGHT, k=0.55):
    """A stream along the points. wide holds its width in centimetres at each point, measured up and down."""
    up = [(x, y + w / 2) for (x, y), w in zip(points, wide, strict=True)]
    low = [(x, y - w / 2) for (x, y), w in zip(points, wide, strict=True)]
    c.polygon([*up, *low[::-1]], fill=tint(color, k), color=None, layer=BACK)


def bend(p, q, n=24):
    """A soft way from p to q that starts and ends flat."""
    return [(p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * (3 * t * t - 2 * t ** 3)) for t in np.linspace(0, 1, n)]


def flask(c, x, y, size=1.0, liquid="#DDD6FE", level=0.55):
    """A flask with a flat foot that stands with its middle on (x, y). It is about 1.5 wide and 1.9 high for the size 1."""
    s = size
    left = [(-0.24, 1.9), (-0.24, 1.25), (-0.75, 0.12), (-0.66, 0.0)]
    body = [(x + s * a, y + s * b) for a, b in left] + [(x - s * a, y + s * b) for a, b in left[::-1]]
    if level:
        top = 1.13 * level + 0.12
        half = 0.75 - (top - 0.12) * 0.51 / 1.13
        c.polygon([(x - s * half, y + s * top), (x - s * 0.75, y + s * 0.12), (x - s * 0.66, y), (x + s * 0.66, y), (x + s * 0.75, y + s * 0.12), (x + s * half, y + s * top)], fill=liquid, color=None, layer=FILL)
        c.segment((x - s * half, y + s * top), (x + s * half, y + s * top), color=GREY, width=0.7)
    c.path(body, color=INK, width=1.3)
    c.path([(x - 0.31 * s, y + 1.9 * s), (x + 0.31 * s, y + 1.9 * s)], color=INK, width=1.6)


def lamp(c, x, y, size=1.0):
    """A closed lamp box with its opening on the right at (x, y)."""
    s = size
    c.rounded_rect(x - 1.25 * s, y - 0.42 * s, x, y + 0.42 * s, 0.1, fill="#D1D5DB", color=INK, width=1.1, layer=FILL)
    c.polygon([(x, y - 0.2 * s), (x + 0.16 * s, y - 0.2 * s), (x + 0.16 * s, y + 0.2 * s), (x, y + 0.2 * s)], fill="#9CA3AF", color=INK, width=0.9)


def molecule(c, x, y, state="rest", r=0.11):
    """A molecule as a disc: at rest it is pale, with a photon it is violet with a ring, and changed it is a green square."""
    if state == "changed":
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=tint(REACT, 0.35), color=REACT, width=1.0, layer=MARK)
        return
    c.circle((x, y), r, fill="#E5E7EB" if state == "rest" else tint(LIGHT, 0.35), color=GREY if state == "rest" else LIGHT, width=0.9, layer=MARK)
    if state == "excited":
        c.circle((x, y), 1.6 * r, color=LIGHT, width=0.8, layer=MARK)


def cross(c, x, y, r=0.16, color=WRONG, width=1.8):
    c.segment((x - r, y - r), (x + r, y + r), color=color, width=width, layer=MARK)
    c.segment((x - r, y + r), (x + r, y - r), color=color, width=width, layer=MARK)


# ---------------------------------------------------------------------------------------------------- plots
class Plot:
    """A frame from (x0, y0) to (x1, y1) in centimetres. fx and fy turn a number into its place, for an axis with equal steps for equal factors."""

    def __init__(self, c, frame, xs, ys, log=(False, False)):
        self.c, self.frame, self.log = c, frame, log
        self.xs, self.ys = [self.scale(v, 0) for v in xs], [self.scale(v, 1) for v in ys]

    def scale(self, v, k):
        return math.log10(v) if self.log[k] else v

    def at(self, x, y):
        x0, y0, x1, y1 = self.frame
        a, b = self.scale(x, 0), self.scale(y, 1)
        return (x0 + (a - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (b - self.ys[0]) / (self.ys[1] - self.ys[0]) * (y1 - y0))

    def axes(self, xticks, yticks, xlabel="", ylabel="", fx="{:g}", fy="{:g}", lines=True):
        x0, y0, x1, y1 = self.frame
        c, low = self.c, 10 ** self.xs[0] if self.log[0] else self.xs[0]
        base = 10 ** self.ys[0] if self.log[1] else self.ys[0]
        for y in yticks:
            v = self.at(low, y)[1]
            c.segment((x0 - 0.09, v), (x0, v), color=INK, width=0.6)
            if lines and v > y0 + 0.01:
                c.segment((x0, v), (x1, v), color="#E5E7EB", width=0.5, layer=BACK)
            c.text((x0 - 0.16, v), fy(y) if callable(fy) else fy.format(y), pos="left", gap=0, size="footnotesize", tick=True)
        for x in xticks:
            u = self.at(x, base)[0]
            c.segment((u, y0 - 0.09), (u, y0), color=INK, width=0.6)
            c.text((u, y0 - 0.32), STRUT + (fx(x) if callable(fx) else fx.format(x)), gap=0, size="footnotesize", tick=True)
        c.segment((x0, y0), (x0, y1), color=INK, width=0.9)
        c.segment((x0, y0), (x1, y0), color=INK, width=0.9)
        if xlabel:
            words(c, (x0 + x1) / 2, y0 - 0.8, xlabel)
        if ylabel:
            words(c, x0 - 0.5, y1 + 0.32, ylabel, "right")

    def curve(self, xs, ys, color=INK, width=1.5, dash="solid"):
        self.c.path([self.at(a, b) for a, b in zip(xs, ys, strict=True)], color=color, width=width, dash=dash)

    def mark(self, x, y, color=INK, r=0.09, full=True, shape="dot"):
        """A mark: a filled one was measured, an open one is invented."""
        p, fill = self.at(x, y), color if full else "white"
        if shape == "dot":
            self.c.circle(p, r, fill=fill, color=color, width=1.2, layer=MARK)
        else:
            turn = {"square": (45, 135, 225, 315), "diamond": (0, 90, 180, 270)}[shape]
            self.c.polygon([(p[0] + 1.3 * r * math.cos(math.radians(a)), p[1] + 1.3 * r * math.sin(math.radians(a))) for a in turn], fill=fill, color=color, width=1.2, layer=MARK)

    def bar(self, x, low, high, color=INK, cap=0.08):
        (u, a), (_, b) = self.at(x, low), self.at(x, high)
        self.c.segment((u, a), (u, b), color=color, width=1.0)
        for v in (a, b):
            self.c.segment((u - cap, v), (u + cap, v), color=color, width=1.0)

    def text(self, x, y, what, pos="center", dx=0.0, dy=0.0, **kw):
        u, v = self.at(x, y)
        words(self.c, u + dx, v + dy, what, pos, **kw)


SHAPE = {0.37: "dot", 0.45: "square", 0.535: "diamond"}

__all__ = [
    "ACETONE",
    "BACK",
    "FILL",
    "FULL",
    "GLASS",
    "GREY",
    "INK",
    "KJ_NM",
    "LIGHT",
    "MARK",
    "REACT",
    "REF",
    "RULER",
    "SCALES",
    "SHAPE",
    "STRUT",
    "UNKNOWN",
    "WHO",
    "WRONG",
    "Plot",
    "W",
    "bend",
    "bold",
    "card",
    "cross",
    "figure",
    "flask",
    "grid",
    "heat",
    "lamp",
    "lines",
    "math",
    "molecule",
    "np",
    "page",
    "ray",
    "rows",
    "step",
    "stream",
    "taken",
    "tint",
    "words",
]
