"""Shared by the figures of Q1, Chapter 3: states, operators, clock hands, sums of states, and dots drawn by lot.

A positive part of a function is blue with a full line, a negative part is orange with a dashed line. The square of a function is purple.
A complex wave has a real part with a full green line and an imaginary part with a dashed grey line. A hand of a clock is the complex
number at one place. Dots are drawn by lot from the square of a function with a fixed seed, so that each run gives the same picture.
The numbers of the text are checked here and in the programs with an `assert`.
"""

import math
import random

import numpy as np
from _q1 import GREY, KINETIC, MINUS, PLUS, POTENTIAL, SQUARE, TOTAL, page, tint

from chb.figlib import BACK, FILL, FULL, WIDE
from chb.figlib import physics as pl
from chb.figlib.tikz import _overhang

SMALL, INK, WALL = "footnotesize", "#1F2328", "#64748B"
REAL, IMAG = POTENTIAL, "#64748B"                                 # the two parts of a complex wave
RIGHT, WRONG = "#166534", "#B91C1C"
W95, W90, W75 = 5.05, 4.8, 4.0                                    # inches, for blocks of 0.95, 0.9 and 0.75 of the text
HBAR2 = 0.0380998                                                 # hbar^2/(2 m_e) in eV nm^2
HBAR, PLANCK = 0.6582120, 4.1356677                               # eV fs
BOX = math.pi ** 2 * HBAR2                                        # h^2/(8 m_e) in eV nm^2
E1, E2, E3 = BOX, 4 * BOX, 9 * BOX                                # the levels of a box of 1 nm
SWING = PLANCK / (E2 - E1)
assert [round(e, 3) for e in (E1, E2, E3)] == [0.376, 1.504, 3.384] and round(SWING, 2) == 3.67


# ------------------------------------------------------------------------------------------------ words and lines
def text(c, x, y, words, color=INK, pos="center", **kw):
    """Words at a point; "$...$" inside them is math."""
    kw.setdefault("size", SMALL)
    c.text((x, y), words, pos=pos, color=color, **kw)


def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def area(c, f, pts, color, k=0.85):
    """A filled piece of a graph, without an edge."""
    c.path([f(*p) for p in pts], closed=True, color=None, fill=tint(color, k), layer=FILL)


def under(c, f, g, a, b, color=SQUARE, k=0.8, n=160):
    """The area between the curve g and the axis, from a to b."""
    xs = np.linspace(a, b, n)
    area(c, f, [(a, 0)] + [(x, g(x)) for x in xs] + [(b, 0)], color, k)


def wave(c, pts, base, width=1.7, fill=True, k=0.82):
    """A function as points of the drawing around the height `base`: blue and full above it, orange and dashed below it."""
    pts = [tuple(map(float, p)) for p in pts]
    runs, now = [], [pts[0]]
    for p, q in zip(pts, pts[1:]):
        a, b = p[1] - base, q[1] - base
        if a * b < 0:
            t = a / (a - b)
            m = (p[0] + t * (q[0] - p[0]), base)
            runs.append([*now, m])
            now = [m]
        now.append(q)
        if abs(b) < 1e-9 and len(now) > 1:
            runs.append(now)
            now = [q]
    runs.append(now)
    for r in runs:
        if len(r) < 2:
            continue
        up = max(r, key=lambda p: abs(p[1] - base))[1] > base
        col = PLUS if up else MINUS
        if fill:
            c.path([(r[0][0], base), *r, (r[-1][0], base)], closed=True, color=None, fill=tint(col, k), layer=FILL)
        c.path(r, color=col, width=width, dash="solid" if up else "dashed")


def line(c, x0, x1, base, color=GREY, width=0.6):
    """The axis of a small picture."""
    c.path([(x0, base), (x1, base)], color=color, width=width, layer=BACK)


def graph(g, x0, x1, base, high, n=160, a=0.0, b=1.0):
    """The points of the function g on [a, b], drawn from x0 to x1 around `base`, with `high` centimetres for the height one."""
    return [(x0 + (x1 - x0) * (u - a) / (b - a), base + high * g(u)) for u in np.linspace(a, b, n)]


def cloud(c, g, x0, x1, base, high, color=SQUARE, width=1.6, k=0.8, a=0.0, b=1.0, n=160):
    """A square as a filled hill over `base`."""
    pts = graph(g, x0, x1, base, high, n, a, b)
    c.path([(x0, base), *pts, (x1, base)], closed=True, color=None, fill=tint(color, k), layer=FILL)
    if width:
        c.path(pts, color=color, width=width)


def hard(c, x0, x1, y0, y1, w=0.16):
    """The two hard walls of a box between x0 and x1, in units of the drawing, and its floor."""
    for a, b in ((x0 - w, x0), (x1, x1 + w)):
        c.path([(a, y0), (b, y0), (b, y1), (a, y1)], closed=True, color=None, fill=tint(WALL, 0.45), layer=BACK)
    c.segment((x0, y0), (x1, y0), color=WALL, width=0.8)


def hand(c, x, y, r, degrees, color=INK, width=1.3, ring=True, trail=None):
    """A clock hand at (x, y): 0 degrees points to the right, and the angle grows against the clock."""
    if ring:
        c.circle((x, y), r, n=48, color=tint(GREY, 0.45), width=0.6)
    if trail is not None:
        a = math.radians(trail)
        c.segment((x, y), (x + r * math.cos(a), y + r * math.sin(a)), color=tint(color, 0.45), width=0.8, dash="dashed")
    a = math.radians(degrees)
    c.arrow((x, y), (x + 0.96 * r * math.cos(a), y + 0.96 * r * math.sin(a)), color=color, width=width)


def crossed(c, x0, y0, x1, y1):
    """The two red lines over a wrong picture."""
    for p, q in (((x0, y0), (x1, y1)), ((x0, y1), (x1, y0))):
        c.segment(p, q, color=WRONG, width=1.8)


def sign(c, x, y, good, r=0.17):
    """A small tick or a small cross."""
    if good:
        c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=RIGHT, width=1.7)
    else:
        for s in (1, -1):
            c.segment((x - 0.8 * r, y - 0.8 * s * r), (x + 0.8 * r, y + 0.8 * s * r), color=WRONG, width=1.7)


def electron(c, x, y, r=0.13, col=TOTAL):
    c.circle((x, y), r, n=40, color=col, fill="white", width=0.9)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=col, width=0.9)


def dot(c, x, y, r=0.035, col=SQUARE):
    c.circle((x, y), r, n=12, color=None, fill=col)


# ------------------------------------------------------------------------------------------------ states of a box of length one
def psi(j, x):
    return math.sqrt(2) * math.sin(j * math.pi * x)


def square(j):
    return lambda x: psi(j, x) ** 2


def swing(phase, share=0.5):
    """The square of a sum of levels 1 and 2 when the second hand is `phase` (radians) ahead of the first one."""
    a, b = math.sqrt(1 - share), math.sqrt(share)
    return lambda x: (a * psi(1, x)) ** 2 + (b * psi(2, x)) ** 2 + 2 * a * b * psi(1, x) * psi(2, x) * math.cos(phase)


def middle(phase):
    """The average place of the equal sum."""
    return 0.5 - 16 / (9 * math.pi ** 2) * math.cos(phase)


assert [round(middle(p), 2) for p in (0, math.pi / 2, math.pi)] == [0.32, 0.5, 0.68]


# ------------------------------------------------------------------------------------------------ dots drawn by lot
def draws(g, n, seed, a=0.0, b=1.0, top=None):
    """n places drawn by lot from the density g on [a, b]."""
    rng = random.Random(seed)
    top = max(g(x) for x in np.linspace(a, b, 2001)) * 1.001 if top is None else top
    out = []
    while len(out) < n:
        x = a + (b - a) * rng.random()
        if rng.random() * top < g(x):
            out.append(x)
    return out


def counts(xs, bars, a=0.0, b=1.0):
    out = [0] * bars
    for x in xs:
        out[min(bars - 1, int((x - a) / (b - a) * bars))] += 1
    return out


def cells(c, spots, colour, unit=0.03, most=400):
    """Many small squares of one colour as few long paths: `spots` are pairs (x, y) in centimetres, the lower left corners. Call it after the last label."""
    r, g, b = (int(colour[i:i + 2], 16) for i in (1, 3, 5))
    x0, x1, y0, y1 = c.window                                     # the page; raw code needs the place that the canvas gives to it
    k, _ = c.scale_for(x1 / 2.54, y1 / 2.54)
    e = _overhang(c.all_items(), c.window, k, k)
    left = (x1 - k * x1 - e[0] - e[1]) / 2 + e[0]
    low = e[2]                                                    # the canvas is as high as the drawing
    unit = k * unit
    for i in range(0, len(spots), most):
        path = " ".join(f"({left + k * x:.3f},{low + k * y:.3f}) rectangle ++({unit:.3f},{unit:.3f})" for x, y in spots[i:i + most])
        c.raw(rf"\fill[fill={{rgb,255:red,{r};green,{g};blue,{b}}}] {path};")


def blend(a, b, t):
    """The colour between a and b."""
    return "#" + "".join(f"{round(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t):02X}" for i in (1, 3, 5))


__all__ = ["BACK", "BOX", "E1", "E2", "E3", "FILL", "FULL", "GREY", "HBAR", "HBAR2", "IMAG", "INK", "KINETIC", "MINUS", "PLANCK", "PLUS", "POTENTIAL", "REAL",
           "RIGHT", "SMALL", "SQUARE", "SWING", "TOTAL", "W75", "W90", "W95", "WALL", "WIDE", "WRONG", "area", "blend", "cells", "cloud", "counts", "crossed", "dot", "draws", "electron",
           "frame", "graph", "hand", "hard", "line", "math", "middle", "np", "page", "pl", "psi", "random", "sign", "square", "swing", "text", "tint", "under", "wave"]
