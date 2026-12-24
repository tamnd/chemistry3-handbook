"""Shared by the figures of F6, Chapter 1: vessels with their crust, grains of starch, lumps of stone, cups and rows of words.
All places are in centimetres.

    page(c, FULL, 3.0)                              the canvas
    pot(c, 3, 1, 1.6, crust=True)                   a wide pot that stands at (3, 1)
    lump(c, x, y, 0.4, GREEN, seed=3)               one piece of stone
    grains(c, places, eaten=(1, 4))                 grains of starch, some of them with a hole
"""

import math
import random

from _f6 import GREY, INK, SLIP, SOURCE, STRUT, TODAY, WOOD, canvas, chair, dot, land, span, strip, tint, today, when

from chb.figlib import FULL, WIDE, figure, particles

CLAY, CRUST = "#B9785A", "#C9A227"
GREEN, STONE, COPPER, BLACK, BLUE = "#2E8B57", "#9CA3AF", "#B4532A", "#1F2937", "#1D4ED8"
FIRE = "#D9480F"
W = 2.54 * FULL

page = canvas


def ch(species):
    """A formula inside the words of a figure."""
    return f"${particles.tex(species)}$"


def say(c, x, y, words, pos="center", color=INK, size="footnotesize", lead=0.42):
    """Words on one or several lines. words is a string or a list of strings; y is the height of the first line."""
    for k, line in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - k * lead), STRUT + line, pos=pos, gap=0, color=color, size=size)


def _mirror(half, x, y, s):
    return [(x + s * u, y + s * v) for u, v in half] + [(x - s * u, y + s * v) for u, v in reversed(half)]


WIDEPOT = ((0.55, 0.0), (0.86, 0.35), (1.0, 0.8), (0.95, 1.2), (0.8, 1.45), (0.9, 1.62))
NARROW = ((0.12, 0.0), (0.42, 0.5), (0.6, 1.1), (0.55, 1.6), (0.3, 1.95), (0.27, 2.25), (0.36, 2.4))
FUNNEL = ((0.14, 0.0), (0.16, 0.55), (0.45, 0.85), (0.95, 1.35))


def _smooth(half, n=8):
    """A soft line through the points of a half profile (Catmull and Rom)."""
    p, out = [half[0], *half, half[-1]], []
    for a, b, d, e in zip(p, p[1:], p[2:], p[3:], strict=False):
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * b[i] + (d[i] - a[i]) * t + (2 * a[i] - 5 * b[i] + 4 * d[i] - e[i]) * t * t
                                    + (3 * b[i] - a[i] - 3 * d[i] + e[i]) * t ** 3) for i in (0, 1)))
    return [*out, half[-1]]


_f6_smooth = _smooth


def vessel(c, half, x, y, s=1.0, crust=(), cut=True, fill=None, soot=False):
    """A vessel with the profile half, its foot at (x, y). cut shows the inside with a wall; crust is the part (from, to) of the
    height on which the crust sits."""
    line = _smooth(half)
    c.polygon(_mirror(line, x, y, s), color=None, fill=fill or tint(CLAY, 0.8 if cut else 0.55))
    top, wall = line[-1][1], 0.09
    if cut:
        inner = [(max(u - wall, 0.02), v + (wall if half[0][1] == v and half is not FUNNEL else 0)) for u, v in line]
        c.polygon(_mirror(inner, x, y, s), color=None, fill="white")
        for side in (1, -1):
            ring = [(x + side * s * u, y + s * v) for u, v in line] + [(x + side * s * u, y + s * v) for u, v in reversed(inner)]
            c.polygon(ring, color=CLAY, fill=tint(CLAY, 0.5), width=0.7)
        if half is not FUNNEL:
            u = line[0][0]
            c.polygon([(x - s * u, y), (x + s * u, y), (x + s * u, y + s * wall), (x - s * u, y + s * wall)], color=CLAY,
                      fill=tint(CLAY, 0.5), width=0.7)
        if crust:
            rnd = random.Random(4)
            for side in (1, -1):
                for u, v in inner:
                    if crust[0] <= v / top <= crust[1]:
                        c.circle((x + side * s * (u - 0.03), y + s * v), s * (0.03 + 0.025 * rnd.random()), n=16, color=None, fill=CRUST)
    else:
        c.path(_mirror(line, x, y, s), color=CLAY, width=1.3, closed=True)
    if soot:
        for side in (1, -1):
            c.path([(x + side * s * (u + 0.03), y + s * v) for u, v in line if v / top < 0.5], color=BLACK, width=3.0)


def pot(c, x, y, s=1.0, **kw):
    vessel(c, WIDEPOT, x, y, s, **kw)


def jar(c, x, y, s=1.0, **kw):
    vessel(c, NARROW, x, y, s, **kw)


def funnel(c, x, y, s=1.0, **kw):
    vessel(c, FUNNEL, x, y, s, **kw)


def lump(c, x, y, r, colour, seed=1, flat=0.8, k=0.35, edge=None, n=9):
    """One piece of stone: a polygon with uneven corners."""
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        a, q = 2 * math.pi * (i + 0.5 * rnd.random()) / n, r * (0.8 + 0.3 * rnd.random())
        pts.append((x + q * math.cos(a), y + flat * q * math.sin(a)))
    c.polygon(pts, color=edge or colour, fill=tint(colour, k), width=0.8)


def grain(c, x, y, r, eaten=0, seed=1):
    """A grain of starch under the microscope: a soft body with rings; eaten = 1 has a hole, 2 a channel to the edge."""
    rnd = random.Random(seed)
    q, a = 0.82 + 0.12 * rnd.random(), rnd.random() * math.pi
    ring = lambda s: [(x + s * r * (math.cos(t) * math.cos(a) - q * math.sin(t) * math.sin(a)),
                       y + s * r * (math.cos(t) * math.sin(a) + q * math.sin(t) * math.cos(a)))
                      for t in (2 * math.pi * i / 40 for i in range(40))]
    c.polygon(ring(1), color="#8A6D3B", fill="#F6ECD2", width=1.0)
    for s in (0.72, 0.45):
        c.path([*ring(s), ring(s)[0]], color="#CDB98A", width=0.5)
    if eaten == 1:
        c.circle((x + 0.1 * r, y + 0.05 * r), 0.24 * r, n=24, color="#5B4520", fill="#5B4520")
    elif eaten == 2:
        b = a + 0.7
        u, v = (math.cos(b), math.sin(b)), (-math.sin(b), math.cos(b))
        g = 0.09 * r
        c.polygon([(x - g * v[0], y - g * v[1]), (x + 0.93 * r * q * u[0] - 1.6 * g * v[0], y + 0.93 * r * q * u[1] - 1.6 * g * v[1]),
                   (x + 0.93 * r * q * u[0] + 1.6 * g * v[0], y + 0.93 * r * q * u[1] + 1.6 * g * v[1]), (x + g * v[0], y + g * v[1])],
                  color="#5B4520", fill="#5B4520", width=0.6)
        c.circle((x, y), 0.17 * r, n=24, color="#5B4520", fill="#5B4520")
    else:
        c.segment((x - 0.1 * r, y), (x + 0.1 * r, y), color="#8A6D3B", width=0.7)


def card(c, x0, y0, x1, y1, colour=GREY, k=0.94, width=0.8, r=0.1, **kw):
    c.rounded_rect(x0, y0, x1, y1, r, color=colour, width=width, fill=tint(colour, k), **kw)


def flames(c, x0, x1, y, h=0.8, n=5):
    """A row of flames from x0 to x1 with the foot at y."""
    step = (x1 - x0) / n
    for k in range(n):
        x, t = x0 + (k + 0.5) * step, h * (0.75 + 0.25 * ((k * 7) % 3) / 2)
        for s, col in ((1.0, FIRE), (0.55, "#F59F00")):
            c.polygon([(x - 0.45 * step * s, y), (x - 0.4 * step * s, y + 0.35 * t * s), (x - 0.1 * step * s, y + t * s),
                       (x + 0.12 * step * s, y + 0.62 * t * s), (x + 0.42 * step * s, y + 0.4 * t * s), (x + 0.42 * step * s, y)],
                      color=None, fill=tint(col, 0.25))


__all__ = ["BLACK", "BLUE", "CLAY", "COPPER", "CRUST", "FIRE", "FULL", "FUNNEL", "GREEN", "GREY", "INK", "NARROW", "SLIP", "SOURCE",
           "STONE", "STRUT", "TODAY", "W", "WIDE", "WIDEPOT", "WOOD", "card", "ch", "chair", "dot", "figure", "flames", "funnel", "grain",
           "jar", "land", "lump", "math", "page", "pot", "random", "say", "span", "strip", "tint", "today", "vessel", "when"]
