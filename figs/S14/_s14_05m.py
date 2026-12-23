"""The colour maps of S14, Chapter 5, from the tables of data/S14/polarity-maps: the outline of a molecule from the front, and on
it the electric potential in bands of colour. Plus is red and minus is blue, and all maps have one scale."""

import csv
import math

import numpy as np
from _s14_05 import MINUS, PLUS, words

STEP = 8                                           # pm, the grid of the tables
TOP = 2.0                                          # volts: the colour is full from here on
BANDS = 20                                         # bands from -TOP to TOP
FOLDER = "data/S14/polarity-maps/extract/"


def shade(v):
    """The colour of a potential in volts: white for zero, red for plus, blue for minus."""
    k, ink = min(1.0, abs(v) / TOP) ** 0.8, PLUS if v > 0 else MINUS
    return "#" + "".join(f"{round(255 + (int(ink[i:i + 2], 16) - 255) * k):02X}" for i in (1, 3, 5))


def table(name):
    with open(FOLDER + name + "-map.csv", encoding="utf-8") as f:
        return {(round(float(r["u_pm"]) / STEP), round(float(r["v_pm"]) / STEP)): float(r["potential_V"]) for r in csv.DictReader(f)}


def grids(name):
    """The potential on the grid, carried on a little beyond the edge, and a smooth function that is 0.5 at the edge."""
    points = table(name)
    n = max(max(abs(i), abs(j)) for i, j in points) + 4
    v = np.full((2 * n + 1, 2 * n + 1), np.nan)
    for (i, j), p in points.items():
        v[j + n, i + n] = p
    mask = np.where(np.isnan(v), 0.0, 1.0)
    while np.isnan(v).any():
        near = np.stack([np.roll(v, s, axis=a) for a in (0, 1) for s in (-1, 1)])
        known = ~np.isnan(near)
        mean = np.where(known, near, 0).sum(axis=0) / np.maximum(known.sum(axis=0), 1)
        v = np.where(np.isnan(v) & known.any(axis=0), mean, v)
    for _ in range(3):                             # the staircase of the grid gets smooth
        mask = (4 * mask + sum(np.roll(mask, s, axis=a) for a in (0, 1) for s in (-1, 1))) / 8
    return n, v, mask


def loops(g, n):
    """The curves where g is 0, as closed loops with the larger values on the left hand, so that a hole runs the other way."""
    follow = {}
    rows, cols = g.shape

    def cut(p, q):
        a, b = g[p[1], p[0]], g[q[1], q[0]]
        t = a / (a - b)
        return p[0] + t * (q[0] - p[0]) - n, p[1] + t * (q[1] - p[1]) - n

    for j in range(rows - 1):
        for i in range(cols - 1):
            corner = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            up = [g[y, x] > 0 for x, y in corner]
            if all(up) or not any(up):
                continue
            leave = [k for k in range(4) if up[k] and not up[(k + 1) % 4]]
            enter = [k for k in range(4) if not up[k] and up[(k + 1) % 4]]
            joined = sum(g[y, x] for x, y in corner) > 0
            for k in leave:
                # Go into the cell where the edge falls and out where it climbs again, with the high corners on the left.
                m = enter[0] if len(enter) == 1 else min(enter, key=lambda e, k=k: (e - k) % 4 if joined else (k - e) % 4)
                a, b = (tuple(sorted((corner[s], corner[(s + 1) % 4]))) for s in (k, m))
                follow[a] = b
    out = []
    while follow:
        start = at = next(iter(follow))
        line = []
        while at in follow:
            line.append(cut(*at))
            at = follow.pop(at)
        assert at == start
        out.append(line)
    return out


def area(line):
    return sum(x * b - a * y for (x, y), (a, b) in zip(line, line[1:] + line[:1], strict=True)) / 2


def region(c, g, n, at, k, fill):
    """Fill the places where g is above 0. All loops become one line that walks from loop to loop and back the same way."""
    walk = []
    for line in loops(g, n):
        if abs(area(line)) < 1.5:
            continue
        walk += [*line, line[0]]
        if walk[0] != line[0]:
            walk.append(walk[0])
    if walk:
        c.polygon([(at[0] + k * STEP * x, at[1] + k * STEP * y) for x, y in walk], fill=fill, color=None)


def molecule(c, name, at, k):
    """The map of one molecule round `at`; k is the length of 1 pm in centimetres."""
    n, v, mask = grids(name)
    edges = np.linspace(-TOP, TOP, BANDS + 1)
    inside = v[mask > 0.5]
    for a, b in zip(edges[:-1], edges[1:], strict=True):
        first = a == edges[0]
        if inside.max() <= a and not first:
            break
        if inside.min() >= b and b != edges[-1]:   # nothing is below the band, and a later band covers all
            continue
        g = mask - 0.5 if first or inside.min() >= a else np.minimum(mask - 0.5, (v - a) / 2)
        region(c, g, n, at, k, shade((a + b) / 2))
    for line in loops(mask - 0.5, n):
        c.polygon([(at[0] + k * STEP * x, at[1] + k * STEP * y) for x, y in line], fill=None, color="ink", width=0.6)


def scale(c, x0, x1, y, high=0.3):
    """The scale of colour with its volts."""
    edges = np.linspace(-TOP, TOP, BANDS + 1)

    def at(v):
        return x0 + (x1 - x0) * (v + TOP) / (2 * TOP)

    for a, b in zip(edges[:-1], edges[1:], strict=True):
        c.polygon([(at(a), y), (at(b), y), (at(b), y + high), (at(a), y + high)], fill=shade((a + b) / 2), color=None)
    c.polygon([(x0, y), (x1, y), (x1, y + high), (x0, y + high)], fill=None, color="ink", width=0.7)
    for v in (-2, -1, 0, 1, 2):
        c.segment((at(v), y), (at(v), y - 0.1), color="ink", width=0.7)
        c.label((at(v), y - 0.1), f"{v:+d}" if v else "0", pos="below", size="footnotesize", gap=1.5, tick=True)
    words(c, (x1 + 0.55, y + high / 2 - 0.02), "volt", size="footnotesize")
    return math.dist((x0, y), (x1, y))
