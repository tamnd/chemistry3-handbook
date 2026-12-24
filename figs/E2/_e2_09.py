"""Shared by the figures of E2, Chapter 9: the numbers of the chapter, the marks full, half and empty, grains of clay with
their charge, flocs, small pictures of the steps of a works, and a glass.

A grain of clay is a brown stone with minus signs. An ion of the salt is a small ring with a plus. A germ is a green rod. Each
speed and each share that a figure prints comes from `speed` and `strong`, so it is the number of the text.
"""

import math

import numpy as np
from _e2_01 import (
    BACK,
    BLUE,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    SOIL,
    STUFF,
    WATER,
    Plot,
    card,
    drop,
    figure,
    ground,
    house,
    lines,
    page,
    tap,
    tint,
    words,
)
from _e2_02 import WET, Ladder, bubble, formula, person, rows, spread, ten

PK = 7.55                                 # of HOCl at 25 degrees C
GREEN = "#15803D"                         # chlorine, as a sign and not as a colour of nature
JELLY = "#9CA3AF"                         # the hydroxide between the grains
MUD = "#C9A27E"


def speed(d, heavier=1650.0, thick=1.0e-3):
    """How fast a ball of the diameter d (m) sinks in m/s, by eq:tap-stokes."""
    return heavier * 9.81 * np.asarray(d, float) ** 2 / (18 * thick)


def strong(ph):
    """The share of the chlorine that is HOCl, by eq:tap-share."""
    return 1 / (1 + 10 ** (np.asarray(ph, float) - PK))


# ------------------------------------------------------------------------------------------------ marks
def mark(c, x, y, level, r=0.2, color=COMPUTED):
    """A full, a half or an empty mark: level is 1, 0.5 or 0."""
    c.circle((x, y), r, color=color, fill=color if level == 1 else "white", width=1.2)
    if level == 0.5:
        a = np.linspace(math.pi / 2, 3 * math.pi / 2, 30)
        c.polygon([(x + r * math.cos(v), y + r * math.sin(v)) for v in a], color=color, fill=color, width=0.6)


def marks(c, x, y, room=2.4, texts=("yes", "partly", "no")):
    """The key to the marks, in one line that starts at x."""
    for k, (level, text) in enumerate(zip((1, 0.5, 0), texts, strict=True)):
        mark(c, x + k * room, y, level, 0.14)
        words(c, x + k * room + 0.3, y, text, pos="right", size=FINE)


# ------------------------------------------------------------------------------------------------ grains, ions, germs
def plus(c, x, y, r=0.08, color=INK, width=0.9):
    c.segment((x - r, y), (x + r, y), color=color, width=width)
    c.segment((x, y - r), (x, y + r), color=color, width=width)


def minus(c, x, y, r=0.08, color=INK, width=0.9):
    c.segment((x - r, y), (x + r, y), color=color, width=width)


def stone(c, x, y, r, seed=1, fill=None, color=SOIL, width=0.9, rough=0.12):
    """A grain with seven corners and about the radius r."""
    rng = np.random.default_rng(seed)
    a = np.linspace(0, 2 * math.pi, 8)[:-1] + rng.uniform(-0.25, 0.25, 7) + rng.uniform(0, 1)
    s = r * (1 - rough * rng.uniform(0, 1.6, 7))
    c.polygon([(x + p * math.cos(v), y + p * math.sin(v)) for p, v in zip(s, a, strict=True)], color=color, fill=fill or tint(SOIL, 0.55), width=width)


def grain(c, x, y, r=0.42, seed=1, n=6, ions=False):
    """A grain of clay with n minus signs inside its edge. With ions, a triple positive ion sits beside every second one."""
    stone(c, x, y, r, seed)
    for k in range(n):
        a = 2 * math.pi * (k + 0.25) / n
        minus(c, x + 0.6 * r * math.cos(a), y + 0.6 * r * math.sin(a), 0.14 * r)
    if ions:
        for k in range(0, n, 2):
            a = 2 * math.pi * (k + 0.75) / n
            ion(c, x + 0.98 * r * math.cos(a), y + 0.98 * r * math.sin(a), 0.24 * r)


def ion(c, x, y, r=0.1, color=STUFF):
    c.circle((x, y), r, color=color, fill="white", width=0.8)
    plus(c, x, y, 0.55 * r, color, 0.8)


def germ(c, x, y, s=0.2, turn=20.0, color=LIFE):
    """A rod with round ends, 2 s long and 0.9 s wide."""
    t, h = math.radians(turn), 0.45 * s
    a = np.linspace(-math.pi / 2, math.pi / 2, 12)
    side = [(s - h + h * math.cos(v), h * math.sin(v)) for v in a]
    side += [(-u, -v) for u, v in side]
    c.polygon([(x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t)) for u, v in side], color=color, fill=tint(color, 0.55), width=0.8)


def heap(n, r, seed=1, loose=True):
    """The middles of n balls of the radius r that hang together, with the first at (0, 0). loose: a floc with gaps, where each
    ball comes from far and stays where it touches. Otherwise the balls lie as close as they can."""
    if not loose:
        spots = [(2 * r * (i + 0.5 * j), math.sqrt(3) * r * j) for i in range(-9, 10) for j in range(-9, 10)]
        spots.sort(key=lambda p: (round(p[0] ** 2 + p[1] ** 2, 6), math.atan2(p[1], p[0])))
        return spots[:n]
    rng = np.random.default_rng(seed)
    out = [np.zeros(2)]
    while len(out) < n:
        a = rng.uniform(0, 2 * math.pi)
        aim = rng.uniform(-1, 1) * (max(np.linalg.norm(p) for p in out) + 1.5 * r)
        u = np.array((math.cos(a), math.sin(a)))
        side = np.array((-u[1], u[0]))
        best = None
        for p in out:                     # the ball comes along -u at the distance aim from the middle, and stops at the first touch
            off = aim - p @ side
            if abs(off) < 2 * r:
                s = p @ u + math.sqrt(4 * r * r - off * off)
                best = s if best is None else max(best, s)
        if best is not None:
            out.append(best * u + aim * side)
    return [tuple(p) for p in out]


def floc(c, x, y, n=9, r=0.1, seed=1, loose=True, jelly=True, signs=False):
    """A floc with its middle at (x, y): n grains of the radius r, with the jelly between them."""
    p = np.array(heap(n, r, seed, loose))
    p = p - (p.max(axis=0) + p.min(axis=0)) / 2 + (x, y)
    if jelly:
        for a, b in p:
            c.circle((a, b), 1.45 * r, color=None, fill=tint(JELLY, 0.6))
    for k, (a, b) in enumerate(p):
        stone(c, a, b, 1.02 * r, seed + k, width=0.6)
    if signs:
        for a, b in p:
            minus(c, a, b, 0.35 * r, width=0.7)
    return p


# ------------------------------------------------------------------------------------------------ a works in small pictures
def box(c, x0, y0, x1, y1, fill="white", color=INK, width=1.1):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=fill, width=width, layer=FILL)


def step(c, what, x, y, w=1.5, h=1.5):
    """A small picture of one step of the works, in a box with its middle at (x, y)."""
    x0, y0, x1, y1 = x - w / 2, y - h / 2, x + w / 2, y + h / 2
    if what == "gone":
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=STUFF, width=1.2, dash="dashed")
        words(c, x, y, "?", STUFF, size="large")
        return
    top = y0 + 0.72 * h
    box(c, x0, y0, x1, y1)
    c.polygon([(x0, y0), (x1, y0), (x1, top), (x0, top)], color=None, fill=WET if what not in ("screen", "salt") else tint(MUD, 0.45), layer=FILL)
    c.segment((x0, top), (x1, top), color=WATER, width=1.0)
    if what == "screen":
        for k in range(5):
            c.segment((x + (k - 2) * 0.12 * w + 0.12 * w, y0), (x + (k - 2) * 0.12 * w - 0.06 * w, y1 - 0.08 * h), color=INK, width=1.0)
        leaf(c, x0 + 0.17 * w, y0 + 0.42 * h, 0.13 * w)
    elif what == "salt":
        c.segment((x, y0 + 0.2 * h), (x, y1 + 0.12 * h), color=INK, width=1.3)
        c.segment((x - 0.2 * w, y0 + 0.2 * h), (x + 0.2 * w, y0 + 0.2 * h), color=INK, width=2.2)
        for a, b in ((-0.33, 0.52), (0.3, 0.55), (-0.2, 0.36), (0.36, 0.3), (0.14, 0.46), (-0.38, 0.22)):
            ion(c, x + a * w, y0 + b * h, 0.055 * w)
    elif what == "settling":
        c.polygon([(x0, y0), (x1, y0), (x1, y0 + 0.14 * h), (x0, y0 + 0.22 * h)], color=None, fill=tint(SOIL, 0.4), layer=FILL)
        for k, (a, b) in enumerate(((-0.28, 0.52), (0.02, 0.38), (0.28, 0.44))):
            floc(c, x + a * w, y0 + b * h, 5, 0.045 * w, 3 + k)
            c.arrow((x + a * w, y0 + (b - 0.09) * h), (x + a * w, y0 + (b - 0.2) * h), color=SOIL, width=0.8)
    elif what in ("sand", "carbon"):
        rng = np.random.default_rng(5)
        for j in range(5):
            for i in range(9):
                a = x0 + w * (i + 0.5 + 0.28 * (j % 2 * 2 - 1) * 0.8) / 9
                dark = what == "carbon" or j == 4
                c.circle((a, y0 + 0.055 * h + 0.105 * h * j), 0.047 * w * rng.uniform(0.8, 1.05), color="#374151" if dark else "#B45309", fill="#4B5563" if dark else "#F3D9A8", width=0.4)
        c.arrow((x, top - 0.02 * h), (x, y0 + 0.55 * h), color=WATER, width=1.1)
    elif what == "chlorine":
        for a, b in ((-0.3, 0.5), (0.05, 0.56), (0.3, 0.34), (-0.12, 0.27), (0.33, 0.6), (-0.36, 0.16), (0.12, 0.13)):
            c.point((x + a * w, y0 + b * h), color=GREEN, r=2.0)
        germ(c, x - 0.02 * w, y0 + 0.4 * h, 0.1 * w, 30)
        for s in (1, -1):
            c.segment((x - 0.02 * w - 0.12 * w, y0 + 0.4 * h - s * 0.12 * h), (x - 0.02 * w + 0.12 * w, y0 + 0.4 * h + s * 0.12 * h), color=STUFF, width=1.1)
    elif what == "tank":
        c.polygon([(x0 - 0.05 * w, y1), (x1 + 0.05 * w, y1), (x, y1 + 0.2 * h)], color=INK, fill="#E5E7EB", width=1.0)
        for a, b in ((-0.25, 0.5), (0.2, 0.34), (-0.1, 0.18)):
            c.point((x + a * w, y0 + b * h), color=GREEN, r=2.0)
    elif what == "town":
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=INK, fill="white", width=1.1)
        for k in (-0.28, 0.08):
            house(c, x + k * w, y0 + 0.36 * h, 0.27 * w, 0.2 * h, chimney=False)
        c.segment((x0, y0 + 0.2 * h), (x1, y0 + 0.2 * h), color=WATER, width=3.0)
        for k in (-0.28, 0.08):
            c.segment((x + k * w, y0 + 0.2 * h), (x + k * w, y0 + 0.36 * h), color=WATER, width=1.4)
        c.segment((x0, y0 + 0.36 * h), (x1, y0 + 0.36 * h), color=SOIL, width=0.9)
    else:
        raise ValueError(f"no step has the name {what}")


def leaf(c, x, y, s, color=LIFE):
    half = [(t / 10, 0.42 * math.sin(math.pi * t / 10)) for t in range(11)]
    turn = lambda u, v: (x + s * (0.7 * (2 * u - 1) - 0.7 * v), y + s * (0.7 * (2 * u - 1) + 0.7 * v))
    c.polygon([turn(u, v) for u, v in half] + [turn(u, -v) for u, v in reversed(half)], color=color, fill=tint(color, 0.6), width=0.8)


def glass(c, x, y, w=1.3, h=1.9, level=0.75, water=WET, line=1.5):
    """A glass that stands on (x, y), a little wider above. Gives the height of the water."""
    side = lambda t: w / 2 * (0.82 + 0.18 * t)
    if level:
        c.polygon([(x - side(0), y + 0.05), (x + side(0), y + 0.05), (x + side(level), y + level * h), (x - side(level), y + level * h)], color=None, fill=water, layer=FILL)
        c.segment((x - side(level), y + level * h), (x + side(level), y + level * h), color=WATER, width=1.0)
    c.path([(x - side(1), y + h), (x - side(0), y), (x + side(0), y), (x + side(1), y + h)], color=INK, width=line)
    return y + level * h


__all__ = ["BACK", "BLUE", "COMPUTED", "FILL", "FINE", "FULL", "GREEN", "GREY", "INK", "JELLY", "LIFE", "Ladder", "MUD", "PK", "Plot", "SOIL", "STUFF", "WATER", "WET",
           "box", "bubble", "card", "drop", "figure", "floc", "formula", "germ", "glass", "grain", "ground", "heap", "house", "ion", "leaf", "lines", "mark",
           "marks", "math", "minus", "np", "page", "person", "plus", "rows", "speed", "spread", "step", "stone", "strong", "tap", "ten", "tint", "words"]
