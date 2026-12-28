"""Shared by the figures of Chapter 13 of P10: a page and a plot in centimetres, a body from the front and on its back, the ring of detectors, the ways
of the photons, sugars as flat rings, and the numbers that two figures have in common.

A marked molecule is a full disc in teal, a decayed one an open disc. The rays have the colours of the volume, always with their letter: alpha yellow, beta
blue, gamma green. Nobody is shown: the bodies are drawn by us. A measured point is a full dot, an invented one an open ring, a computed one a small square.
"""

import math

import numpy as np
from chb.figlib import BACK, FILL, FULL, LABEL, MARK, figure, tint  # noqa: F401  (FULL and figure are for the programs that import this file)

INK, GREY, PALE = "#1F2328", "#6B7280", "#D1D5DB"
MOTHER, DAUGHTER, STABLE = "#0F6868", "#C2410C", "#6B7280"
ALPHA, BETA, GAMMA, CAPTURE = "#A16207", "#1D4ED8", "#15803D", "#7C3AED"      # as in the other chapters of P10
BAD, GOOD = "#BE123C", "#166534"
SHINE, BODY, DARK = "#F59E0B", "#94A3B8", "#1E293B"
FLUOR, OXY = "#7E22CE", "#B91C1C"
W = 13.46                                # the width of a full figure in centimetres
STRUT = r"\strut "                       # keeps the words of a row on one line
FINE = "footnotesize"
AXIS = "ink"

HALF = {"F": 109.77, "C": 20.364, "O": 122.24 / 60, "G": 67.71, "T": 6.0072 * 60}      # minutes, data service of the IAEA, read 28 Dec 2026
LUTETIUM = 6.6443                        # days
WATER = 0.096                            # 1/cm for photons of 511 keV in water, from the tables of NIST


def left(t, half):
    """The share of atoms that is left after the time t."""
    return 0.5 ** (np.asarray(t, float) / half)


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, text, pos="center", color=INK, **more):
    """Words with their middle, their left end (pos="right") or their right end (pos="left") at (x, y)."""
    more.setdefault("gap", 0)
    c.text((x, y), STRUT + text, pos=pos, color=color, **more)


def bold(c, x, y, text, **more):
    words(c, x, y, r"\textbf{" + text + "}", **more)


def says(c, text, y=0.25):
    """The word for the origin of the picture, at the lower right."""
    words(c, W - 0.15, y, text, pos="left", color="mutedtext")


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


def ellipse(c, x, y, a, b, color=INK, fill=None, width=1.0, layer=FILL, turn=0.0, n=60):
    t = np.linspace(0, 2 * math.pi, n + 1)[:-1]
    u, v = a * np.cos(t), b * np.sin(t)
    k, s = math.cos(turn), math.sin(turn)
    c.polygon([(x + p * k - q * s, y + p * s + q * k) for p, q in zip(u, v, strict=True)], color=color, fill=fill, width=width, layer=layer)


def body(c, x, y, h, fill="#CBD5E1", layer=BACK):
    """A person from the front, feet at (x, y), h high. Overlapping pieces of one colour and no face."""
    k = h / 10
    ellipse(c, x, y + 9.25 * k, 0.55 * k, 0.72 * k, color=None, fill=fill, layer=layer)
    for x0, y0, x1, y1, r in ((-0.25, 8.0, 0.25, 8.8, 0.1), (-1.15, 4.6, 1.15, 8.25, 0.5), (-1.7, 4.0, -1.2, 8.0, 0.24), (1.2, 4.0, 1.7, 8.0, 0.24),
                              (-1.0, 0.1, -0.12, 5.2, 0.3), (0.12, 0.1, 1.0, 5.2, 0.3), (-1.5, 7.3, 1.5, 8.15, 0.36)):
        c.rounded_rect(x + x0 * k, y + y0 * k, x + x1 * k, y + y1 * k, r * k, color=None, fill=fill, layer=layer)


def spot(c, x, y, a, b=None, color=SHINE, k=0.0, layer=MARK):
    """A place that shines. k makes it paler."""
    ellipse(c, x, y, a, b or a, color=None, fill=tint(color, k) if k else color, layer=layer)


def organs(c, x, y, h, wrong=False):
    """The places of a healthy body that collect much of the marked sugar an hour later: brain, heart, liver a little, kidneys, bladder."""
    k = h / 10
    spot(c, x, y + 9.35 * k, 0.42 * k, 0.5 * k)
    spot(c, x + 0.22 * k, y + 7.0 * k, 0.34 * k, 0.38 * k, k=0.15)
    spot(c, x - 0.45 * k, y + 6.15 * k, 0.55 * k, 0.3 * k, k=0.6)
    for s in (-1, 1):
        spot(c, x + 0.5 * s * k, y + 5.55 * k, 0.15 * k, 0.26 * k, k=0.35)
    spot(c, x, y + 4.75 * k, 0.3 * k, 0.22 * k)


def ring(c, x, y, r, n=40, thick=0.28, color=GREY, lit=(), light=GAMMA, fill="#E5E7EB"):
    """A ring of n detectors round (x, y), with the inner radius r. The ones in `lit` have the colour of the photon."""
    for k in range(n):
        a0, a1 = 2 * math.pi * (k + 0.08) / n, 2 * math.pi * (k + 0.92) / n
        pts = [(x + q * math.cos(a), y + q * math.sin(a)) for q, a in ((r, a0), (r + thick, a0), (r + thick, a1), (r, a1))]
        c.polygon(pts, color=light if k in lit else color, fill=light if k in lit else fill, width=0.6, layer=FILL)


def seat(x, y, r, k, n=40):
    """The middle of the face of the detector k."""
    a = 2 * math.pi * (k + 0.5) / n
    return x + r * math.cos(a), y + r * math.sin(a)


def wave(c, p, q, color=GAMMA, width=1.3, size=0.09, length=0.34, arrow="->"):
    """A photon from p to q: a small wave with an arrow at its end."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = float(np.linalg.norm(q - p))
    u = (q - p) / d
    m = np.array([-u[1], u[0]])
    tip = min(0.3, d / 3)
    s = np.linspace(0, d - tip, max(24, int(26 * d / length)))
    n = max(1, round((d - tip) / length))
    pts = [tuple(p + u * v + m * size * math.sin(2 * math.pi * n * v / (d - tip))) for v in s]
    c.path([*pts, tuple(q)], color=color, width=width, arrow=arrow)


def cross(c, x, y, s=0.45, color=BAD, width=3.0):
    """The red cross of a wrong picture."""
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=width, layer=LABEL)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=width, layer=LABEL)
