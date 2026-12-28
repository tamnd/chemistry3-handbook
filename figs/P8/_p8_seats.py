"""Shared by the figures of Chapters 5 and 6 of P8: a plot in centimetres, cards and lines of words, a solid with seats, and molecules on it.

A solid is grey and has a cup for each seat. A molecule that sits is a full green ball with a dark line. A molecule in the gas is a pale ball with a
thin line, so that the two differ in grey print too. A second gas has a dark dot in its middle. An attraction is blue and a repulsion orange.
"""

import math

import numpy as np
from chb.figlib import BACK, FILL, FULL, figure, tint

INK, GREY, SOLID = "#1F2328", "#6B7280", "#D1D5DB"
SEAT, OTHER, WATER, PULL, PUSH, PRICE = "#15803D", "#7C3AED", "#0369A1", "#0369A1", "#C2410C", "#B45309"
STRUT = r"\strut "                       # keeps the words of a row on one line
FINE = "footnotesize"
AXIS = "ink"


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, text, pos="center", color=INK, **more):
    """Words with their middle, their left end (pos="right") or their right end (pos="left") at (x, y)."""
    more.setdefault("gap", 0)
    c.text((x, y), STRUT + text, pos=pos, color=color, **more)


def number(v, form="{:g}"):
    """A number with a true minus sign."""
    s = form(v) if callable(form) else form.format(v)
    return "$-$" + s[1:] if s.startswith("-") else s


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

    def show(self, words, start, x, y, color="muted", pos="center", **kw):
        """Words at `start` (data) with a thin line to the thing at (x, y) that they name."""
        self.c.segment(self.at(*start), self.at(x, y), color=color, width=0.7)
        self.text(*start, words, pos=pos, **{"gap": 1.5, "color": INK, **kw})


def lines(c, x, y, texts, step=0.46, **kw):
    """Lines of words under each other, from the left. (x, y) is the left end of the first one."""
    kw.setdefault("pos", "right")
    for k, text in enumerate(texts):
        words(c, x, y - k * step, text, **kw)


def card(c, x0, y0, x1, y1, color="muted", fill="white", width=0.9, r=0.14):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill, layer=FILL)


def way(c, p, q, color=INK, width=1.4, **kw):
    """An arrow from p to q."""
    c.arrow(p, q, color=color, width=width, **kw)


def ball(c, x, y, r=0.2, sits=True, other=False):
    """A molecule. It sits (full green) or flies (pale). The other gas is violet and has a dot in its middle."""
    ink = OTHER if other else SEAT
    c.circle((x, y), r, color=INK if sits else ink, fill=tint(ink, 0.3 if sits else 0.85), width=1.0 if sits else 0.9)
    if other:
        c.circle((x, y), 0.28 * r, color=None, fill=INK)


def solid(c, x0, x1, y, seats, r=0.2, depth=0.7, fill=SOLID, cup=0.45):
    """A block of solid from x0 to x1 with its top at y and one cup for each seat. Gives the middles of molecules that sit in the cups."""
    step = (x1 - x0) / seats
    half = r * math.sin(math.acos(1 - cup))
    top = [(x0, y)]
    out = []
    for k in range(seats):
        m = x0 + (k + 0.5) * step
        mid = y + r * (1 - cup)
        out.append((m, mid))
        a = math.acos(half / r)
        top += [(m + r * math.cos(t), mid + r * math.sin(t)) for t in np.linspace(math.pi + a, 2 * math.pi - a, 12)]
    top.append((x1, y))
    c.polygon([*top, (x1, y - depth), (x0, y - depth)], fill=fill, color=None, layer=FILL)
    c.path(top, color=INK, width=1.1)
    return out


def towers(c, x0, x1, y, heights, r=0.2, **more):
    """A block of solid with a tower of molecules on each seat. Gives the middles of the first molecules."""
    first = solid(c, x0, x1, y, len(heights), r, **more)
    for (x, y1), h in zip(first, heights, strict=True):
        for k in range(h):
            ball(c, x, y1 + 2 * r * k, r)
    return first


def board(c, x0, y0, nx, ny, taken, step=0.46, r=0.17, other=()):
    """The surface seen from above: nx times ny seats. taken and other are sets of numbers of seats, counted in rows from below."""
    c.polygon([(x0, y0), (x0 + nx * step, y0), (x0 + nx * step, y0 + ny * step), (x0, y0 + ny * step)], fill=tint(SOLID, 0.35), color=INK, width=0.9, layer=BACK)
    for k in range(nx * ny):
        x, y = x0 + (k % nx + 0.5) * step, y0 + (k // nx + 0.5) * step
        if k in taken:
            ball(c, x, y, r)
        elif k in other:
            ball(c, x, y, r, other=True)
        else:
            c.circle((x, y), r, color=GREY, fill="white", width=0.6)


__all__ = ["AXIS", "BACK", "FILL", "FINE", "FULL", "GREY", "INK", "OTHER", "PRICE", "PULL", "PUSH", "SEAT", "SOLID", "STRUT", "WATER", "Plot",
           "ball", "board", "card", "figure", "lines", "math", "np", "number", "page", "solid", "tint", "towers", "way", "words"]
