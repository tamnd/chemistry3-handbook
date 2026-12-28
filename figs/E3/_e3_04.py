"""E3, Chapter 4: chains with marked ends, balls folded from one chain, nets of chains and nets of balls, a glass and a cup.

Three chains have three patterns: a plain line, a dashed line and a line with beads. Each chain has two ends, and each end is a dark dot.
Nothing here is drawn from chance: the wiggles come from sums of sines and from a fixed seed.
"""

import csv
import math
import random

from _e3 import AIR, COMPUTED, FAT, FAT_LIGHT, FILL, GREY, INK, INVENTED, MEASURED, PROTEIN, WATER, page, tint, words
from _e3_plot import FILL as PLATE
from _e3_plot import BACK, FINE, FULL, Plot, bowl, card, figure, jar, lines, np, way

DARK = "#7F1D1D"
PALE = tint(WATER, 0.88)
WRONG = "#B91C1C"
RIGHT = "#15803D"
KINDS = ("plain", "dashed", "beads")
ALPHA = 1.4e-7                                    # m2/s, water and most wet food


def spline(points, n=12):
    """A smooth line through the points (Catmull and Rom)."""
    p = [np.asarray(q, float) for q in points]
    p = [2 * p[0] - p[1], *p, 2 * p[-1] - p[-2]]
    out = []
    for a, b, d, e in zip(p, p[1:], p[2:], p[3:], strict=False):
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t**2 + (3 * b - a - 3 * d + e) * t**3))
    return [tuple(q) for q in [*out, p[-2]]]


def wave(p, q, high=0.16, turns=3.0, phase=0.0, n=70):
    """A wavy line from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    s = np.array([-d[1], d[0]]) / math.hypot(*d)
    return [tuple(p + t * d + s * high * math.sin(math.pi * t) ** 0.3 * (math.sin(2 * math.pi * turns * t + phase) + 0.35 * math.sin(3.7 * math.pi * turns * t + 2 * phase)))
            for t in np.linspace(0, 1, n)]


def chain(c, points, kind="plain", width=1.7, ends=True, color=None):
    """One chain in its pattern, with a dot at each of its two ends."""
    color = color or {"plain": PROTEIN, "dashed": DARK, "beads": "#DB6A84"}[kind]
    c.path(points, color=color, width=width, dash="dashed" if kind == "dashed" else "solid")
    if kind == "beads":
        way_, last = 0.0, points[0]
        for p in points[1:]:
            way_ += math.dist(p, last)
            last = p
            if way_ > 0.2:
                c.circle(p, 0.045, color=color, fill=color, width=0.4)
                way_ = 0.0
    if ends:
        for p in (points[0], points[-1]):
            c.circle(p, 0.075, color=INK, fill=INK, width=0.4)


def fold(x, y, r, turn=0.0):
    """The points of one chain that is folded to a ball with its middle at (x, y). Its two ends come out at the rim."""
    out = []
    for t in np.linspace(0.41, 5.62, 150):
        u, v = r * 0.86 * math.sin(3 * t + 0.35), r * 0.86 * math.sin(2 * t)
        out.append((x + u * math.cos(turn) - v * math.sin(turn), y + u * math.sin(turn) + v * math.cos(turn)))
    return out


def ball(c, x, y, r, kind="plain", turn=0.0, width=1.5):
    """A folded ball: a pale round and the chain in it."""
    c.circle((x, y), r, color=None, fill=FILL["protein"], layer=FILL_LAYER)
    chain(c, fold(x, y, r, turn), kind, width)


def folded_plain(c, x, y, r):
    """A folded ball seen from far away: a round with a small hook in it."""
    c.circle((x, y), r, color=PROTEIN, fill=FILL["protein"], width=1.0)
    c.path([(x + r * 0.5 * math.cos(a), y + r * 0.5 * math.sin(a)) for a in np.linspace(0.6, 5.2, 14)], color=PROTEIN, width=0.7)


def honey(x0, y0, x1, y1, side, seed=1, jitter=0.18, drop=0.0):
    """The threads of a flat net in a box: pairs of points of a honeycomb, each moved a little and cut at the box."""
    rng = random.Random(seed)
    knots = {}

    def knot(i, j):
        if (i, j) not in knots:
            row = 1.5 * side * j
            up = 0.25 * side * (1 if (i + j) % 2 else -1)
            knots[i, j] = (x0 + i * side * math.sqrt(3) / 2 + rng.uniform(-jitter, jitter) * side, y0 + row + up + rng.uniform(-jitter, jitter) * side)
        return knots[i, j]
    pairs = []
    ni, nj = int((x1 - x0) / side / 0.866) + 3, int((y1 - y0) / side / 1.5) + 3
    for j in range(-1, nj):
        for i in range(-1, ni):
            pairs.append((knot(i, j), knot(i + 1, j)))
            if (i + j) % 2:
                pairs.append((knot(i, j), knot(i, j + 1)))
    out = []
    for p, q in pairs:
        s = cut(p, q, (x0, y0, x1, y1))
        if s and math.dist(*s) > 0.02 and rng.random() >= drop:
            out.append(s)
    return out


def cut(p, q, box):
    """The part of the segment from p to q that lies in the box, or None."""
    x0, y0, x1, y1 = box
    a, b = 0.0, 1.0
    for v, d, low, high in ((p[0], q[0] - p[0], x0, x1), (p[1], q[1] - p[1], y0, y1)):
        if abs(d) < 1e-9:
            if not low <= v <= high:
                return None
            continue
        s, t = sorted(((low - v) / d, (high - v) / d))
        a, b = max(a, s), min(b, t)
    if a >= b:
        return None
    return tuple((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])) for t in (a, b))


def net(c, box, side, width, color=PROTEIN, seed=1, jitter=0.18, drop=0.0):
    """A net of threads in a box. It gives back the length of all threads in cm."""
    threads = honey(*box, side, seed, jitter, drop)
    for p, q in threads:
        c.path(wave(p, q, 0.05 * side, 0.6, 7 * p[0], 9), color=color, width=width)
    return sum(math.dist(p, q) for p, q in threads)


def mask(c, box, wide=0.2):
    """A white margin around a box that hides what sticks out of it."""
    x0, y0, x1, y1 = box
    for a, b, d, e in ((x0 - wide, y0 - wide, x0, y1 + wide), (x1, y0 - wide, x1 + wide, y1 + wide), (x0, y0 - wide, x1, y0), (x0, y1, x1, y1 + wide)):
        c.polygon([(a, b), (d, b), (d, e), (a, e)], color=None, fill="white")


def heads(c, places, r=0.13, color=PROTEIN, fill=None, width=0.8):
    for x, y in places:
        c.circle((x, y), r, n=24, color=color, fill=fill or FILL["protein"], width=width)


def lattice(columns, rows, keep, r=0.13, seed=3, jitter=0.12):
    """Balls that touch: the places (i, j) of a lattice of triangles for which keep(i, j) says yes."""
    rng = random.Random(seed)
    return [(2 * r * (i + 0.5 * (j % 2)) + rng.uniform(-jitter, jitter) * r, 1.732 * r * j + rng.uniform(-jitter, jitter) * r)
            for j in range(rows) for i in range(columns) if keep(i, j)]

def micelle(c, x, y, r, hair="up", n=18, long=0.2, charge=False):
    """A casein micelle with its hair of kappa-casein. hair: "up" with charges, "flat" on the ball, "cut" away."""
    c.circle((x, y), r, n=40, color=PROTEIN, fill=FILL["protein"], width=1.1)
    for k in range(n):
        a = 2 * math.pi * (k + 0.5) / n
        if hair == "up":
            c.path([(x + (r + long * t) * math.cos(a + 0.1 * math.sin(4 * t)), y + (r + long * t) * math.sin(a + 0.1 * math.sin(4 * t))) for t in np.linspace(0, 1, 6)], color=DARK, width=1.0)
            if charge and k % 3 == 0:
                c.text((x + (r + long + 0.17) * math.cos(a), y + (r + long + 0.17) * math.sin(a)), "$-$", size=FINE)
        if hair == "flat":
            c.path([(x + (r + 0.035) * math.cos(a + 0.9 * t / n * 5), y + (r + 0.035) * math.sin(a + 0.9 * t / n * 5)) for t in np.linspace(0, 1, 5)], color=DARK, width=1.2)


def cross(c, x, y, r=0.28, width=3.0):
    c.segment((x - r, y - r), (x + r, y + r), color=WRONG, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=WRONG, width=width)


def hook(c, x, y, r=0.28, width=3.0):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + 1.1 * r, y + 0.95 * r)], color=RIGHT, width=width)


def glass(c, x, y, w, h, level, fill):
    """A glass with its middle on (x, y), filled to the share `level` of its height."""
    a, b = x - w / 2, x + w / 2
    c.polygon([(a + 0.1, y + 0.07), (b - 0.1, y + 0.07), (b, y + level * h), (a, y + level * h)], fill=fill, color=None, layer=FILL_LAYER)
    c.path([(a - 0.05, y + h), (a + 0.08, y), (b - 0.08, y), (b + 0.05, y + h)], color=INK, width=1.4)
    c.segment((a, y + level * h), (b, y + level * h), color=GREY, width=0.8)


def bond_ss(c, x, y, up=0.3):
    """A bridge of two sulfur atoms between the heights y - up and y + up."""
    c.segment((x, y - up), (x, y + up), color="#854D0E", width=2.0)
    for s in (-1, 1):
        c.circle((x, y + s * 0.42 * up), 0.1, color="#854D0E", fill="#FACC15", width=0.8)


def slab(time, d, start, bath, place=0.5, a=ALPHA):
    """The temperature at the depth place * d in a flat piece of thickness d (m) after a time (s). Its skin has the temperature of the bath at once."""
    if time <= 0:
        return start
    s = sum(4 / math.pi / m * math.sin(m * math.pi * place) * math.exp(-(m * math.pi / d) ** 2 * a * time) for m in range(1, 400, 2))
    return bath - (bath - start) * s


# three chains that are open and tied to each other at four places, in a box 4 cm wide and 6 cm high
NET = ([(0.4, 5.2), (0.95, 4.2), (1.7, 3.3), (2.4, 4.0), (3.0, 5.1), (3.6, 4.7)],
       [(0.4, 1.4), (0.8, 2.4), (1.0, 4.15), (1.9, 5.2), (2.95, 5.1), (3.6, 3.6)],
       [(0.45, 3.0), (0.85, 2.45), (1.75, 3.25), (2.3, 1.9), (3.0, 1.3), (3.55, 2.2)])
TIES = ((0.97, 4.17), (2.97, 5.1), (0.83, 2.45), (1.72, 3.27))


def joined(c, x, y, kx=1.0, ky=1.0, width=1.9, ring=0.22):
    """The three chains of NET with a ring at each tie; (x, y) is the lower left corner of their box."""
    for k in range(3):
        chain(c, spline([(x + kx * u, y + ky * v) for u, v in NET[k]]), KINDS[k], width)
    for u, v in TIES:
        c.circle((x + kx * u, y + ky * v), ring, color=INK, width=1.1)


SETS = {"yolk": (2.72e50, 344300), "white": (4.85e60, 418500)}


def set_time(what, t):
    """The time in s in which 95 percent of the protein sets at t degrees C, from the rates of dilorenzo2025."""
    a, e = SETS[what]
    return 3 / (a * math.exp(-e / (8.314 * (t + 273.15))))


FAT_DARK = "#A16207"
MARKS = ((1 / 6, "10 s"), (1, "1 min"), (10, "10 min"), (60, "1 h"), (600, "10 h"), (1440, "1 d"))


def egg_map(c, height, points=()):
    """Time against temperature, with a line for the yolk and one for the white at which 95 percent has set."""
    page(c, FULL, height)
    p = Plot(c, (1.5, 1.15, 12.9, 2.54 * height - 0.75), (math.log10(1 / 6), math.log10(6000)), (58, 82))
    t = np.linspace(58, 82, 121)
    line = {w: [math.log10(set_time(w, u) / 60) for u in t] for w in ("yolk", "white")}
    high = p.xs[1]
    mid = [(min(a, high), u) for a, u in zip(line["yolk"], t, strict=True) if a >= p.xs[0]]
    right = [(min(a, high), u) for a, u in zip(line["white"], t, strict=True)]
    c.polygon([p.at(*q) for q in mid] + [p.at(p.xs[0], 82)] + [p.at(*q) for q in right[::-1]], color=None, fill=tint("#FDE68A", 0.35), layer=FILL_LAYER)
    c.polygon([p.at(*q) for q in right] + [p.at(high, 82)], color=None, fill=tint(PROTEIN, 0.8), layer=FILL_LAYER)
    p.axes((), range(60, 82, 5), ylabel="temperature / °C")
    for m, name in MARKS:
        u = p.at(math.log10(m), 58)
        c.segment(u, (u[0], u[1] - 0.09), color="ink", width=0.6)
        c.text((u[0], u[1] - 0.32), "\\strut " + name, size="footnotesize", tick=True)
    c.text((7.2, 0.37), "\\strut time at this temperature")
    for w, color, dash in (("yolk", FAT_DARK, "solid"), ("white", PROTEIN, "dashed")):
        q = [(a, u) for a, u in zip(line[w], t, strict=True) if p.xs[0] <= a <= high]
        p.points([a for a, _ in q], [u for _, u in q], color, 2.4, dash)
    for name, m, u in points:
        c.point(p.at(math.log10(m), u), color=INK, r=3.4)
        p.text(math.log10(m) + 0.09, u + 0.1, name, pos="right")
    return p


def table(folder, name):
    with open(f"data/E3/{folder}/extract/{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


FILL_LAYER = PLATE

__all__ = ["AIR", "ALPHA", "BACK", "COMPUTED", "DARK", "FAT", "FAT_LIGHT", "FILL", "FINE", "FULL", "GREY", "INK", "INVENTED", "KINDS", "MEASURED", "PALE", "PLATE", "PROTEIN", "Plot", "RIGHT",
           "WATER", "WRONG", "ball", "bond_ss", "bowl", "card", "chain", "cross", "cut", "egg_map", "figure", "fold", "folded_plain", "glass", "heads", "honey", "hook", "jar", "joined", "lattice", "lines", "mask", "math", "micelle",
           "net", "np", "page", "random", "set_time", "slab", "spline", "table", "tint", "wave", "way", "words"]
