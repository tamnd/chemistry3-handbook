"""Shared by the figures of A3: a plot in centimetres, and words and cards beside it.

    page(c, FULL, 2.6)
    p = Plot(c, (1.4, 1.2, 13.0, 5.8), (0, 60), (0, 10))
    p.axes(range(0, 61, 10), (0, 5, 10), "time, min", "reading")
    p.points(t, y, ANALYTE, 1.2)

With logx or logy the numbers on an axis are powers of ten: give the ends and the ticks as numbers, as 1 and 1e6.
"""

import math

from _a3 import GREY, STRUT, tint
from chb.figlib import BACK, FILL

FINE, INK = "footnotesize", "ink"


def number(v, form="{:g}"):
    """A number with a true minus sign."""
    s = form(v) if callable(form) else form.format(v)
    return "$-$" + s[1:] if s.startswith("-") else s


def power(v):
    """A power of ten as the text writes it: 1, 10, 100, and then ten with an exponent."""
    k = round(math.log10(v))
    return {0: "1", 1: "10", 2: "100"}.get(k, f"$10^{{{k}}}$")


class Plot:
    """A frame from (x0, y0) to (x1, y1) in centimetres for the numbers xs = (from, to) and ys = (from, to)."""

    def __init__(self, c, frame, xs, ys, logx=False, logy=False):
        self.c, self.frame, self.logx, self.logy = c, frame, logx, logy
        self.xs, self.ys = [math.log10(v) for v in xs] if logx else list(xs), [math.log10(v) for v in ys] if logy else list(ys)

    def at(self, x, y):
        x0, y0, x1, y1 = self.frame
        x, y = math.log10(x) if self.logx else x, math.log10(y) if self.logy else y
        return (x0 + (x - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (y - self.ys[0]) / (self.ys[1] - self.ys[0]) * (y1 - y0))

    def u(self, x):
        return self.at(x, 1 if self.logy else 0)[0]

    def v(self, y):
        return self.at(1 if self.logx else 0, y)[1]

    def axes(self, xticks=(), yticks=(), xlabel="", ylabel="", fx=None, fy=None, left=True, bottom=True, grid=False):
        c, (x0, y0, x1, y1) = self.c, self.frame
        fx, fy = fx or (power if self.logx else "{:g}"), fy or (power if self.logy else "{:g}")
        for y in yticks:
            v = self.v(y)
            if grid and y0 + 0.02 < v:
                c.segment((x0, v), (x1, v), color=tint(GREY, 0.78), width=0.4, layer=BACK)
            c.segment((x0 - 0.09, v), (x0, v), color=INK, width=0.6)
            c.text((x0 - 0.16, v), number(y, fy), pos="left", gap=0, size=FINE, tick=True)
        for x in xticks:
            u = self.u(x)
            c.segment((u, y0 - 0.09), (u, y0), color=INK, width=0.6)
            c.text((u, y0 - 0.32), STRUT + number(x, fx), size=FINE, tick=True)
        if left:
            c.segment((x0, y0), (x0, y1), color=INK, width=0.8)
        if bottom:
            c.segment((x0, y0), (x1, y0), color=INK, width=0.8)
        if xlabel:
            c.text(((x0 + x1) / 2, y0 - (0.78 if xticks else 0.3)), STRUT + xlabel)
        if ylabel:
            c.text((x0 - 0.1, y1 + 0.3), STRUT + ylabel, pos="right", gap=0)

    def points(self, xs, ys, color=INK, width=1.0, dash="solid", **kw):
        """A line through the points. What lies outside the frame is an error of the figure and not of the reader."""
        path = [self.at(float(a), float(b)) for a, b in zip(xs, ys, strict=True)]
        x0, y0, x1, y1 = self.frame
        assert all(x0 - 0.05 <= a <= x1 + 0.05 and y0 - 0.05 <= b <= y1 + 0.05 for a, b in path), "a point outside the frame"
        self.c.path(path, color=color, width=width, dash=dash, **kw)

    def dots(self, xs, ys, r=1.5, color=INK, hollow=False):
        for a, b in zip(xs, ys, strict=True):
            self.c.point(self.at(float(a), float(b)), color=color, r=r, hollow=hollow)

    def upright(self, x, y0=None, y1=None, color=GREY, width=0.9, dash="dashed"):
        u = self.u(x)
        self.c.segment((u, self.frame[1] if y0 is None else self.v(y0)), (u, self.frame[3] if y1 is None else self.v(y1)), color=color, width=width, dash=dash)

    def level(self, y, a=None, b=None, color=GREY, width=0.9, dash="dashed"):
        v = self.v(y)
        self.c.segment((self.frame[0] if a is None else self.u(a), v), (self.frame[2] if b is None else self.u(b), v), color=color, width=width, dash=dash)

    def room(self, a, b, color=GREY, k=0.88):
        """A pale stripe from a to b behind the plot."""
        x0, x1 = self.u(a), self.u(b)
        self.c.polygon([(x0, self.frame[1]), (x1, self.frame[1]), (x1, self.frame[3]), (x0, self.frame[3])], fill=tint(color, k), color=None, layer=BACK)

    def text(self, x, y, said, color=INK, pos="center", **kw):
        kw.setdefault("gap", 0)
        self.c.text(self.at(x, y), STRUT + said, color=color, pos=pos, **kw)


def words(c, x, y, said, color=INK, pos="center", **kw):
    kw.setdefault("gap", 0)
    c.text((x, y), STRUT + said, color=color, pos=pos, **kw)


def card(c, x0, y0, x1, y1, color="muted", fill="white", width=0.9, r=0.14):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill, layer=FILL)


def rect(c, x0, y0, x1, y1, fill, color=None, width=0.6, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width, **kw)
