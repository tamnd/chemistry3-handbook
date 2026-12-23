"""Shared by the figures of S14, Chapter 8: cores with their charge, the pool, coins and balls in rows, and stacks of layers.

A core is a red ball with its charge, as every plus in this volume. The pool is a pale green ground with blue electrons, and
their places come from a generator with a fixed seed. Atoms without a charge, and coins, are plain balls: copper is brown,
tin is grey and larger, iron is light grey and carbon is black and small.
"""

import csv
import math
from pathlib import Path

import numpy as np
from _s14 import IONIC, MARK, METALLIC, MINUS, PLUS, PULL, PUSH, page, tint
from _s14_02 import STEEL, STRUT, bars, electron, ion
from chb.figlib import FILL

COPPER, TIN, IRON, CARBON, COIN = "#E3AE83", "#A9B4BE", "#D5DBE1", "#1F2937", "#EAD9A8"
EDGE = {COPPER: "#8A4B1F", TIN: "#3F4A55", IRON: "#6B7280", CARBON: "#1F2937", COIN: "#8A6D1F"}
POOL = tint(METALLIC, 0.84)
NOTE = "#F59E0B"                  # the ring round the particle that the text speaks about
ROW = math.sqrt(3) / 2            # from one packed row to the next, for balls of width 1


def packed(x, y, rows, cols, d, turn=0):
    """The middles of balls in packed rows, first row at y and going up. turn says which rows are shifted."""
    return [(x + d * (j + 0.5 * ((i + turn) % 2)), y + d * ROW * i) for i in range(rows) for j in range(cols)]


def square(x, y, rows, cols, d):
    return [(x + d * j, y + d * i) for i in range(rows) for j in range(cols)]


def around(x, y, d, rings=1, start=0.0):
    """One place and the packed rings round it: 1, 7, 19 places."""
    a = math.radians(start)
    out = []
    for i in range(-rings, rings + 1):
        for j in range(-rings, rings + 1):
            if abs(i + j) <= rings:
                u, v = d * (i + 0.5 * j), d * ROW * j
                out.append((x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)))
    return sorted(out, key=lambda p: round(math.dist(p, (x, y)), 6))


def core(c, p, charge=1, r=0.27, pale=False):
    """A core: the red ball with a plus, or with 2+ or 3+ in it."""
    colour = tint(PLUS, 0.6) if pale else PLUS
    c.circle(p, r, fill=colour, color="white", width=0.5)
    if charge == 1:
        bars(c, p[0], p[1], 0.45 * r, True, width=max(0.9, 5.0 * r))
    else:
        c.label(p, rf"{charge}+", pos="center", color="white", size="footnotesize")


def spread(n, box, cores, r, re=0.085, seed=1, gap=0.12, inside=None):
    """n places in the box (x0, y0, x1, y1), away from the cores and from each other."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(200000):
        if len(out) == n:
            return out
        p = (rng.uniform(box[0], box[2]), rng.uniform(box[1], box[3]))
        if inside and not inside(p):
            continue
        if all(math.dist(p, q) > r + re + 0.05 for q in cores) and all(math.dist(p, q) > 2 * re + gap for q in out):
            out.append(p)
    raise ValueError(f"only {len(out)} of {n} electrons have a place")


def pool(c, box, cores, n, charge=1, r=0.27, re=0.085, seed=1, gap=0.12, round_=0.25, pale=False):
    """A piece of metal in the box: the green ground, the electrons and the cores. n must be the sum of the charges."""
    if n != charge * len(cores):
        raise ValueError(f"{len(cores)} cores of {charge}+ need {charge * len(cores)} electrons, not {n}")
    c.rounded_rect(*box, round_, fill=POOL, color=None, layer=FILL)
    m = re + 0.05
    for p in spread(n, (box[0] + m, box[1] + m, box[2] - m, box[3] - m), cores, r, re, seed, gap):
        electron(c, *p, re)
    for p in cores:
        core(c, p, charge, r, pale=pale)


def ball(c, p, r, colour=COPPER, pale=False, words=None, width=0.8, fill=True, **kw):
    """An atom without a charge, or a coin from above."""
    c.circle(p, r, fill=(tint(colour, 0.6) if pale else colour) if fill else None, color=tint(EDGE[colour], 0.45) if pale else EDGE[colour], width=width, **kw)
    if words:
        c.text(p, words, pos="center", color="white" if colour == CARBON else "ink", size="footnotesize")


def coin(c, p, r, colour=COIN, pale=False, words=None):
    """A coin from above, with a rim."""
    ball(c, p, r, colour, pale)
    c.circle(p, 0.84 * r, color=tint(EDGE[colour], 0.7 if pale else 0.35), width=0.5)
    if words:
        c.text(p, words, pos="center", size="footnotesize")


def ring(c, p, r, colour=NOTE, width=2.2):
    c.circle(p, r, color=colour, width=width)


def size_line(c, p, q, words, side="right", gap=3, over=0.0):
    """A length from p to q with arrows at both ends."""
    c.arrow(p, q, color=MARK, width=0.9, both=True)
    c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + over), words, pos=side, color=MARK, gap=gap)


class Look:
    """A look at balls in space from the front and a little from above, for cubes and stacks. A place is (x, y, z), with y
    away from the reader and z up."""

    def __init__(self, x, y, scale, az=0.0, el=14.0):
        a, e = math.radians(az), math.radians(el)
        self.x, self.y, self.s = x, y, scale
        self.u = (math.cos(a), math.sin(a), 0.0)
        self.v = (-math.sin(e) * math.sin(a), math.sin(e) * math.cos(a), math.cos(e))
        self.w = (math.cos(e) * math.sin(a), -math.cos(e) * math.cos(a), math.sin(e))

    def __call__(self, p):
        return tuple(o + self.s * sum(a * b for a, b in zip(p, t, strict=True)) for o, t in ((self.x, self.u), (self.y, self.v)))

    def near(self, p):
        return sum(a * b for a, b in zip(p, self.w, strict=True))


def layer(kind, cols, deep, z):
    """The places of one packed layer of a stack: kind 0, 1 or 2 is the set of hollows that it uses. Columns run away from
    the reader. The width of a ball is 1."""
    return [(ROW * (j + kind / 3), i + 0.5 * ((j + kind) % 2), z * math.sqrt(2 / 3)) for j in range(cols) for i in range(deep)]


def metals():
    """The twenty metals of the data lab."""
    path = Path(__file__).resolve().parents[2] / "data" / "S14" / "twenty-metals" / "extract" / "metals.csv"
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


__all__ = ["CARBON", "COIN", "COPPER", "EDGE", "FILL", "IONIC", "IRON", "MARK", "METALLIC", "MINUS", "NOTE", "PLUS", "POOL", "PULL", "PUSH", "ROW",
           "STEEL", "STRUT", "TIN", "Look", "around", "ball", "bars", "coin", "core", "electron", "ion", "layer", "metals", "packed", "page", "pool", "ring",
           "size_line", "spread", "square", "tint"]
