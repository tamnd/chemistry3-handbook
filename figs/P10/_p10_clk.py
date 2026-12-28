"""Shared by the figures of Chapter 3 of P10: a page and a plot in centimetres, atoms that are there and atoms that are gone, a die, the law of decay for
a mother and her daughter, and the tables of data/P10.

A mother is a full disc in teal and a daughter an open disc in orange. A stable atom is a grey square, an empty place a pale ring. The rays have the
colours of the volume, always with their letter: alpha yellow, beta blue, gamma green, electron capture violet. An invented point is an open ring, a
computed one a small square, and a curve from an equation carries the word "model" in its caption or beside it.
"""

import csv
import math
import os

import numpy as np
from chb.figlib import BACK, FILL, FULL, LABEL, MARK, figure, tint

INK, GREY, PALE = "#1F2328", "#6B7280", "#D1D5DB"
MOTHER, DAUGHTER, STABLE = "#0F6868", "#C2410C", "#6B7280"
ALPHA, BETA, GAMMA, CAPTURE = "#A16207", "#1D4ED8", "#15803D", "#7C3AED"      # as in the other chapters of P10
BAD = "#BE123C"
WATER = "#2B6CB0"
W = 13.46                                # the width of a full figure in centimetres
STRUT = r"\strut "                       # keeps the words of a row on one line
FINE = "footnotesize"
AXIS = "ink"
HERE = os.path.dirname(os.path.abspath(__file__))


def table(folder, name):
    """The rows of data/P10/FOLDER/extract/NAME as dictionaries. Lines that begin with # are notes."""
    with open(os.path.join(HERE, "..", "..", "data", "P10", folder, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def left(t, half):
    """The share of atoms that is left after the time t."""
    return 0.5 ** (np.asarray(t, float) / half)


def daughter(t, h1, h2):
    """The daughters at the time t for one mother at the start, with the half-lives h1 and h2 (not equal)."""
    a, b = math.log(2) / h1, math.log(2) / h2
    return a / (b - a) * (np.exp(-a * np.asarray(t, float)) - np.exp(-b * np.asarray(t, float)))


def ten(k):
    """A tick 10^k."""
    return f"10$^{{{k:g}}}$"


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, text, pos="center", color=INK, **more):
    """Words with their middle, their left end (pos="right") or their right end (pos="left") at (x, y)."""
    more.setdefault("gap", 0)
    c.text((x, y), STRUT + text, pos=pos, color=color, **more)


def lines(c, x, y, texts, step=0.46, **kw):
    """Lines of words under each other. (x, y) is the first one, by default its left end."""
    kw.setdefault("pos", "right")
    for k, text in enumerate(texts):
        words(c, x, y - k * step, text, **kw)


def number(v, form="{:g}"):
    """A number with a true minus sign."""
    s = form(v) if callable(form) else form.format(v)
    return "$-$" + s[1:] if s.startswith("-") else s


def comma(v):
    return f"{v:,.0f}"


class Plot:
    """A frame from (x0, y0) to (x1, y1) in centimetres for the numbers xs = (from, to) and ys = (from, to)."""

    def __init__(self, c, frame, xs, ys):
        self.c, self.frame, self.xs, self.ys = c, frame, xs, ys

    def at(self, x, y):
        x0, y0, x1, y1 = self.frame
        return (x0 + (x - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (y - self.ys[0]) / (self.ys[1] - self.ys[0]) * (y1 - y0))

    def axes(self, xticks=(), yticks=(), xlabel="", ylabel="", fx="{:g}", fy="{:g}", left=True, zero=False, bottom=True):
        x0, y0, x1, y1 = self.frame
        c = self.c
        for y in yticks:
            v = self.at(0, y)[1]
            c.segment((x0 - 0.09, v), (x0, v), color=AXIS, width=0.6)
            c.text((x0 - 0.16, v), number(y, fy), pos="left", gap=0, size=FINE, tick=True)
        for x in xticks:
            u = self.at(x, 0)[0]
            c.segment((u, y0 - 0.09), (u, y0), color=AXIS, width=0.6)
            c.text((u, y0 - 0.32), STRUT + number(x, fx), size=FINE, tick=True)
        if zero:
            c.segment(self.at(self.xs[0], 0), self.at(self.xs[1], 0), color=GREY, width=0.5, layer=BACK)
        if left:
            c.segment((x0, y0), (x0, y1), color=AXIS, width=0.8)
        if bottom:
            c.segment((x0, y0), (x1, y0), color=AXIS, width=0.8)
        if xlabel:
            c.text(((x0 + x1) / 2, y0 - (0.78 if xticks else 0.3)), STRUT + xlabel)
        if ylabel:
            c.text((x0 - 0.1, y1 + 0.3), STRUT + ylabel, pos="right", gap=0)

    def curve(self, f, a=None, b=None, color=INK, width=1.2, dash="solid", n=400):
        x = np.linspace(self.xs[0] if a is None else a, self.xs[1] if b is None else b, n + 1)
        self.points(x, f(x), color, width, dash)

    def points(self, xs, ys, color=INK, width=1.0, dash="solid", **kw):
        ys = np.clip(np.asarray(ys, float), *self.ys)
        self.c.path([self.at(u, v) for u, v in zip(xs, ys, strict=True)], color=color, width=width, dash=dash, **kw)

    def dots(self, xs, ys, r=1.5, color=INK, hollow=False):
        for u, v in zip(xs, ys, strict=True):
            self.c.point(self.at(u, v), color=color, r=r, hollow=hollow)

    def upright(self, x, y0=None, y1=None, color=GREY, width=1.0, dash="dashed"):
        self.c.segment(self.at(x, self.ys[0] if y0 is None else y0), self.at(x, self.ys[1] if y1 is None else y1), color=color, width=width, dash=dash)

    def level(self, y, a=None, b=None, color=GREY, width=1.0, dash="dashed"):
        self.c.segment(self.at(self.xs[0] if a is None else a, y), self.at(self.xs[1] if b is None else b, y), color=color, width=width, dash=dash)

    def room(self, a, b, color=GREY, k=0.9):
        """A pale stripe from a to b behind the plot."""
        x0, x1 = self.at(a, 0)[0], self.at(b, 0)[0]
        self.c.polygon([(x0, self.frame[1]), (x1, self.frame[1]), (x1, self.frame[3]), (x0, self.frame[3])], fill=tint(color, k), color=None, layer=BACK)

    def text(self, x, y, words, color=INK, pos="center", **kw):
        kw.setdefault("gap", 0)
        self.c.text(self.at(x, y), STRUT + words, color=color, pos=pos, **kw)

    def rings(self, xs, ys, color=INK, r=2.0):
        """Invented points: open rings."""
        for u, v in zip(xs, ys, strict=True):
            self.c.circle(self.at(u, v), 0.035 * r, color=color, fill="white", width=1.2, layer=MARK)

    def squares(self, xs, ys, color=INK, s=0.07):
        """Computed points: small squares."""
        for u, v in zip(xs, ys, strict=True):
            x, y = self.at(u, v)
            self.c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], fill="white", color=color, width=1.2, layer=MARK)


def rect(c, x0, y0, x1, y1, color=INK, fill=None, width=1.0, layer=FILL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=fill, width=width, layer=layer)


def card(c, x0, y0, x1, y1, color="muted", fill="white", width=0.9, r=0.14):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill, layer=FILL)


def way(c, p, q, color=INK, width=1.4, **kw):
    """An arrow from p to q."""
    c.arrow(p, q, color=color, width=width, **kw)


def atom(c, x, y, r=0.17, state="mother"):
    """One place: a mother (full disc), a daughter (open disc), a stable atom (square) or an empty place (pale ring)."""
    if state == "mother":
        c.circle((x, y), r, color=MOTHER, fill=MOTHER, width=0.8, layer=MARK)
    elif state == "daughter":
        c.circle((x, y), r, color=DAUGHTER, fill=tint(DAUGHTER, 0.88), width=1.5, layer=MARK)
    elif state == "stable":
        s = 0.8 * r
        c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color=STABLE, fill=tint(STABLE, 0.55), width=0.9, layer=MARK)
    else:
        c.circle((x, y), r, color="#B4BAC4", fill="white", width=0.8, layer=MARK)


def field(c, x0, y1, columns, step, states, r=0.17):
    """Places row by row from the top left one at (x0, y1)."""
    for k, s in enumerate(states):
        atom(c, x0 + step * (k % columns), y1 - step * (k // columns), r, s)


def some_gone(n, gone, seed):
    """n places, of which `gone` are empty, chosen by chance with a fixed seed."""
    empty = set(np.random.default_rng(seed).choice(n, gone, replace=False).tolist())
    return ["gone" if k in empty else "mother" for k in range(n)]


PIPS = {1: ((0, 0),), 2: ((-1, 1), (1, -1)), 3: ((-1, 1), (0, 0), (1, -1)), 4: ((-1, 1), (1, 1), (-1, -1), (1, -1)),
        5: ((-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)), 6: ((-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1))}


def die(c, x, y, n, s=0.9, color=INK, fill="white"):
    """A die from above with n pips, with its middle at (x, y)."""
    h = s / 2
    c.rounded_rect(x - h, y - h, x + h, y + h, 0.16 * s, color=color, width=1.3, fill=fill, layer=FILL)
    for u, v in PIPS[n]:
        c.circle((x + 0.27 * s * u, y + 0.27 * s * v), 0.085 * s, color=color, fill=color, width=0.4, layer=MARK)


def cross(c, x, y, s=0.45, color=BAD, width=3.0):
    """The red cross of a wrong picture."""
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=width, layer=LABEL)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=width, layer=LABEL)


def ray(c, p, q, kind):
    """A straight arrow with the letter of its ray: a, b, g or e."""
    color = {"a": ALPHA, "b": BETA, "g": GAMMA, "e": CAPTURE}[kind]
    c.arrow(p, q, color=color, width=1.6)


__all__ = ["ALPHA", "BACK", "BAD", "BETA", "CAPTURE", "DAUGHTER", "FILL", "FINE", "FULL", "GAMMA", "GREY", "INK", "MARK", "MOTHER", "PALE", "STABLE", "WATER", "Plot", "W", "atom", "card", "comma", "cross", "daughter", "die", "field", "figure", "left", "lines", "math", "np", "page", "ray", "rect", "some_gone", "table", "ten", "tint", "way", "words"]
