"""Shared by the figures of B1, Chapter 1: places at random for a crowd, water as rows of dots, molecules of water, the rod.

All lengths of the crowd are nanometres and each function takes the scale in centimetres for 1 nm.
"""

import math

import numpy as np
from _b1 import PROTEIN, RNA, STRUT, WATER, tint
from _b1_numbers import cell_counts

from chb.figlib.elements import atom
from chb.figlib.tikz import BACK, FILL, MAIN

COUNT = cell_counts()
ACROSS = COUNT["across"]                         # nm: a mean protein, 4.24
RIBOSOME = 21.0                                  # nm
WATER_WIDTH = 0.28                               # nm: one molecule of water
NEXT_WATER = 0.31                                # nm: from one molecule to the next in the liquid, the cube root of 0.030 nm³
WET = "#4A90C8"                                  # the dots of water, darker than the pale blue of the areas

SIDE = 50.0                                      # nm: the square of the inside that three figures show


def scatter(n, width, height, across, seed, first=(), inside=False, gap=0.0):
    """n middles of balls of one width in a rectangle, at random and without overlap. first are (x, y, width) of others that lie
    there already. inside keeps each ball in the rectangle."""
    rng = np.random.default_rng(seed)
    taken, out = [(x, y, d) for x, y, d in first], []
    edge = across / 2 if inside else 0.0
    for _ in range(400000):
        if len(out) == n:
            return out
        x, y = rng.uniform(edge, width - edge), rng.uniform(edge, height - edge)
        if all((x - a) ** 2 + (y - b) ** 2 >= ((d + across) / 2 + gap) ** 2 for a, b, d in taken):
            taken.append((x, y, across))
            out.append((x, y))
    raise ValueError(f"no room for {n} balls")


def square_50():
    """The square of 50 nm of the text: 35 proteins and one ribosome in a slice as thick as one protein."""
    assert round(COUNT["protein"] / 0.9e9 * SIDE ** 2 * ACROSS) == 35
    big = (15.0, 33.0)
    return scatter(35, SIDE, SIDE, ACROSS, 21, first=[(*big, RIBOSOME)], inside=True), [big]


def crossing(x, d=10.0):
    """Seconds for a way of x µm by chance, with D = d µm²/s."""
    return x * x / (6 * d)


def free(x0, x1, y, holes):
    """The pieces of the line at the height y from x0 to x1 that are outside the round holes (x, y, radius)."""
    cuts = sorted((a - math.sqrt(r * r - (y - b) ** 2), a + math.sqrt(r * r - (y - b) ** 2)) for a, b, r in holes if abs(y - b) < r)
    out, at = [], x0
    for p, q in cuts:
        if p > at:
            out.append((at, min(p, x1)))
        at = max(at, q)
    return [(p, q) for p, q in [*out, (at, x1)] if q - p > 1e-6 and p < x1]


def wet(c, x0, y0, x1, y1, step, holes=(), colour=WET, part=0.8, disc=None):
    """Water as dots, one for each molecule of a layer: rows of the distance step in centimetres, every second row moved by half
    a step. Holes stay empty, and with disc = (x, y, radius) all outside of this circle too. A dot has the width part times step."""
    c.pad = 0.0                                       # one unit of the canvas is one centimetre, as the dash needs it
    row, y, k = step * math.sqrt(3) / 2, y0 + step / 2, 0
    while y < y1 - 0.3 * step:
        left, right = x0 + step / 2, x1 - step / 2
        if disc:
            half = math.sqrt(max((disc[2] - step / 2) ** 2 - (y - disc[1]) ** 2, 0))
            left, right = max(left, disc[0] - half), min(right, disc[0] + half)
        for p, q in free(left, right, y, [(a, b, r + step / 2) for a, b, r in holes]):
            start = x0 + step / 2 + (k % 2) * step / 2
            p = start + math.ceil((p - start) / step - 1e-9) * step
            if p <= q:
                c.segment((p, y), (max(q, p + 0.001), y), color=colour, width=part * step * 72.27 / 2.54,
                          dash=f"line cap=round,dash pattern=on 0pt off {step:.4f}cm", layer=FILL)
        y, k = y + row, k + 1


def bar(c, x, y, length, words):
    """The bar of a scale with its words on the right side."""
    c.segment((x, y), (x + length, y), width=1.8)
    for a in (x, x + length):
        c.segment((a, y - 0.09), (a, y + 0.09), width=1.4)
    c.text((x + length + 0.12, y), STRUT + words, pos="right", gap=0)


def frame(c, x, y, w, h, fill=None, color="ink", width=1.0, layer=MAIN):
    """A rectangle with its lower left corner at (x, y)."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=fill, color=color, width=width, layer=layer)


def crowd(c, x, y, scale, side, proteins, ribosomes=(), dots=True, solid=True, across=ACROSS):
    """A square piece of the inside of a cell: proteins, ribosomes and water between them, all in nanometres times scale."""
    frame(c, x, y, side * scale, side * scale, fill="#EEF5FB", color=None, layer=BACK)
    holes = [(x + scale * a, y + scale * b, across / 2 * scale) for a, b in proteins] + [(x + scale * a, y + scale * b, RIBOSOME / 2 * scale) for a, b in ribosomes]
    if solid:
        for a, b, r in holes[:len(proteins)]:
            ball(c, a, b, r)
        for a, b in ribosomes:
            ribosome(c, x + scale * a, y + scale * b, scale)
    if dots:
        wet(c, x, y, x + side * scale, y + side * scale, NEXT_WATER * scale, holes if solid else (), part=WATER_WIDTH / NEXT_WATER)
    frame(c, x, y, side * scale, side * scale)


def cube_30():
    """The cube of 30 nm: 90 middles of proteins, each whole inside the cube, from its centre. The places are the ones that
    interactive/inside-in-space/figure.js has as numbers."""
    rng, out = np.random.default_rng(30), []
    assert round(COUNT["protein"] / 0.9e9 * 27000) == 90
    edge = 15 - ACROSS / 2 - 0.05
    for _ in range(200000):
        if len(out) == 90:
            return out
        p = tuple(round(float(v), 1) for v in rng.uniform(-edge, edge, 3))
        if all(math.dist(p, q) >= ACROSS for q in out):
            out.append(p)
    raise ValueError("no room for 90 balls")


def turned(p, turn, tilt):
    """A point after a turn about the upright axis and a tilt toward the reader, as in chbSpace.view."""
    a, b = math.radians(turn), math.radians(tilt)
    x, z = p[0] * math.cos(a) + p[2] * math.sin(a), p[2] * math.cos(a) - p[0] * math.sin(a)
    return x, p[1] * math.cos(b) - z * math.sin(b), p[1] * math.sin(b) + z * math.cos(b)


def protons(n, length, wide, seed=2, edge=0.18):
    """n places inside a rod with round ends, its middle at (0, 0), not too near to each other."""
    rng = np.random.default_rng(seed)
    r, h, out = wide / 2, length / 2 - wide / 2, []
    least = 0.62 * math.sqrt(length * wide / 34)
    for _ in range(100000):
        if len(out) == n:
            return out
        x, y = rng.uniform(-length / 2, length / 2), rng.uniform(-r, r)
        if math.hypot(max(abs(x) - h, 0), y) < r - edge and all(math.hypot(x - a, y - b) > least for a, b in out):
            out.append((x, y))
    raise ValueError(f"no room for {n} protons")


def ball(c, x, y, r, colour=PROTEIN, k=0.55, width=0.6, layer=MAIN):
    c.circle((x, y), r, n=40, fill=tint(colour, k), color=colour, width=width, layer=layer)


def ribosome(c, x, y, scale, k=0.6, width=0.8):
    """Two parts that lie on each other, 21 nm wide together."""
    r = RIBOSOME / 2 * scale
    c.circle((x, y), r, n=60, fill=tint(RNA, k), color=RNA, width=width)
    c.path([(x - 0.97 * r, y + 0.25 * r), (x - 0.3 * r, y + 0.42 * r), (x + 0.35 * r, y + 0.2 * r), (x + 0.97 * r, y + 0.24 * r)], color=RNA,
           width=width, smooth=True)


def water(c, x, y, scale, turn=0.0):
    """One molecule of water: the balls touch as in the real thing, O 0.152 nm and H 0.12 nm in radius, bonds of 0.096 nm at 104.5
    degrees. Drawn a little smaller, so that neighbours do not cover each other."""
    small = 0.75
    for a in (turn - 52.25, turn + 52.25):
        q = (x + 0.096 * scale * math.cos(math.radians(a)), y + 0.096 * scale * math.sin(math.radians(a)))
        atom(c, q, "H", r=0.11 * small * scale, show="none", width=0.4)
    atom(c, (x, y), "O", r=0.14 * small * scale, show="none", width=0.4)


def rod(c, x, y, length, wide, fill, colour, width=0.8, turn=0.0, layer=MAIN):
    """A bacterium from the side: a rod with round ends, its middle at (x, y). Gives the points."""
    r, h = wide / 2, length / 2 - wide / 2
    t = np.radians(np.linspace(-90, 90, 30))
    pts = [(h + r * math.cos(a), r * math.sin(a)) for a in t] + [(-h - r * math.cos(a), -r * math.sin(a)) for a in t]
    s, w = math.sin(math.radians(turn)), math.cos(math.radians(turn))
    pts = [(x + w * a - s * b, y + s * a + w * b) for a, b in pts]
    c.polygon(pts, fill=fill, color=colour, width=width, layer=layer)
    return pts


def wavy(c, drawn, n, half=0.26, waves=2.5):
    """A wavy line across the bond at the atom number n, for a molecule that goes on there."""
    i = n - 1
    j = next(b.b if b.a == i else b.a for b in drawn.mol.bonds if i in (b.a, b.b))
    p, q = np.asarray(drawn.at[i]), np.asarray(drawn.at[j])
    u = (p - q) / np.linalg.norm(p - q)
    v = np.array([-u[1], u[0]])
    t = np.linspace(-1, 1, 41)
    c.path([p + half * a * v + 0.05 * math.sin(math.pi * waves * a) * u for a in t], color="ink", width=1.2)


def lipid(c, x, y, up=True, head=0.09, tail=0.42, colour=None, width=1.1):
    """A lipid as a head at (x, y) and two tails, which go down when up is true."""
    from _b1 import LIPID, OILY
    s = -1 if up else 1
    for d in (-0.4 * head, 0.4 * head):
        c.path([(x + d * 1.4 + 0.12 * head * math.sin(2.2 * k), y + s * (head + tail * k / 5)) for k in range(6)], color=OILY, width=width)
    c.circle((x, y), head, n=24, fill=colour or LIPID, color=None)


__all__ = ["ACROSS", "COUNT", "NEXT_WATER", "RIBOSOME", "SIDE", "WATER", "WATER_WIDTH", "WET", "ball", "bar", "crossing", "crowd", "frame", "free", "lipid", "protons", "ribosome", "rod", "scatter", "square_50",
           "water", "wavy", "wet"]
