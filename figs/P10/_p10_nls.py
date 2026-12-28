"""Shared by the figures of Chapter 2 of P10: a page and a plot in centimetres, words, cards and arrows, a nucleus of balls, a ball on a slope.

A proton is an orange ball with a plus sign and a neutron a pale ball without a sign. The colours of the ways are those of the volume, always with their
letter: beta blue, electron capture violet, alpha yellow. A measured number is a filled dot, an invented one an open ring, and a curve from an equation
carries the word "model".
"""

import math

import numpy as np
from chb.figlib import BACK, FILL, FULL, LABEL, MARK, figure, tint

INK, GREY, PALE = "#1F2328", "#6B7280", "#D1D5DB"
ALPHA, BETA, GAMMA, CAPTURE = "#A16207", "#1D4ED8", "#15803D", "#7C3AED"      # as in the other chapters of P10
PROTON, NEUTRON = "#E8834A", "#E3E8EF"
TEAL, RUST = "#0F6868", "#C2410C"
BAD = "#BE123C"
W = 13.46                                # the width of a full figure in centimetres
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


def ball(c, x, y, r, proton, edge=INK, width=0.7, layer=MARK, sign=True):
    """A proton (orange, with a plus sign) or a neutron (pale)."""
    c.circle((x, y), r, color=edge, fill=PROTON if proton else NEUTRON, width=width, layer=layer)
    if proton and sign:
        k = 0.45 * r
        c.segment((x - k, y), (x + k, y), color=INK, width=0.9, layer=layer)
        c.segment((x, y - k), (x, y + k), color=INK, width=0.9, layer=layer)


def sites(n):
    """The n places of a close packing in the plane that lie nearest to a point, in units of the distance of two neighbours."""
    pts = [(i + 0.5 * j, j * math.sqrt(3) / 2) for i in range(-9, 10) for j in range(-9, 10)]
    u, v = 0.23, 0.14
    pts.sort(key=lambda p: (round(math.hypot(p[0] - u, p[1] - v), 6), p))
    pts = pts[:n]
    mx, my = sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n
    return [(p[0] - mx, p[1] - my) for p in pts]


def spread(n, z, seed=2):
    """n places, z of them for protons, chosen so that the protons touch each other as little as possible and do not all sit at the edge."""
    pts = sites(n)
    out = np.array([0.055 * (p[0] ** 2 + p[1] ** 2) for p in pts])
    rng = np.random.default_rng(seed)
    d = np.array([[math.hypot(a[0] - b[0], a[1] - b[1]) or 1e9 for b in pts] for a in pts])
    best, least = None, 1e9
    for _ in range(12):
        has = np.zeros(n, bool)
        has[rng.permutation(n)[:z]] = True
        go = True
        while go:
            go = False
            pull = (has / d**3).sum(axis=1) + out
            gain, i, j = max((pull[i] - pull[j] + 1 / d[i, j] ** 3, i, j) for i in np.flatnonzero(has) for j in np.flatnonzero(~has))
            if gain > 1e-9:
                has[i], has[j], go = False, True, True
        e = (has[:, None] * has[None, :] / d**3).sum() / 2 + out[has].sum()
        if e < least - 1e-9:
            best, least = has.copy(), e
    return pts, [bool(v) for v in best]


def nucleus(c, x, y, r, n, z, seed=2, sign=True):
    """A nucleus of n balls with z protons, drawn in the plane. Returns the middles of the balls and their kinds."""
    pts, has = spread(n, z, seed)
    out = [(x + 2 * r * u, y + 2 * r * v) for u, v in pts]
    for (u, v), p in zip(out, has, strict=True):
        ball(c, u, v, r, p, sign=sign)
    return out, has


def wave(c, p, q, color, turns=5, amp=0.1, width=1.3, head=True):
    """A wavy arrow from p to q."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    long = math.hypot(dx, dy)
    ux, uy = dx / long, dy / long
    t = np.linspace(0, 1, 30 * turns + 1)
    pts = [(p[0] + s * 0.86 * dx - amp * math.sin(2 * math.pi * turns * s) * uy, p[1] + s * 0.86 * dy + amp * math.sin(2 * math.pi * turns * s) * ux) for s in t]
    c.path(pts, color=color, width=width)
    if head:
        c.arrow(pts[-1], q, color=color, width=width)


__all__ = ["ALPHA", "AXIS", "BACK", "BAD", "BETA", "CAPTURE", "FILL", "FINE", "FULL", "GAMMA", "GREY", "INK", "LABEL", "MARK", "NEUTRON", "PALE", "PROTON", "RUST", "TEAL", "Plot", "W", "ball", "card", "comma", "figure", "lines", "math", "np", "nucleus", "number", "page", "rect", "sites", "spread", "tint", "wave", "way", "words"]
