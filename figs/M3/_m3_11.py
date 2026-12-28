"""Chapter 11 of M3: the pictures of the data lab, grains that grow from a wall, round grains with necks, a cup and a chip."""

import csv
import math
import random
from functools import lru_cache
from pathlib import Path

from _m3 import CERAMIC, LINE, rect, words
from _micro import BORDER, SHADES, cells, clip, grains, rows, starts

from chb.figlib import MAIN, MARK, tint

DATA = Path(__file__).resolve().parents[2] / "data" / "M3" / "four-routes-model" / "extract"
WARM = ("#F6E3C8", "#EFD3AC", "#FAEFDD", "#EAC899", "#F3DBBB", "#F8E8D2", "#EDCDA2")      # the greys of _micro.py as warm shades: a ceramic
SOLID, VOID = "#F3DBBB", "#FFFFFF"


def warm(i):
    return WARM[i % len(WARM)]


@lru_cache
def picture(name):
    """The starts and the pores of one picture of the data lab."""
    with open(DATA / "starts.csv", encoding="utf-8") as f:
        seeds = [(float(r["x_um"]), float(r["y_um"])) for r in csv.DictReader(f) if r["picture"] == name]
    with open(DATA / "pores.csv", encoding="utf-8") as f:
        pores = [tuple(float(r[k]) for k in ("x_um", "y_um", "half_width_um", "half_height_um")) for r in csv.DictReader(f) if r["picture"] == name]
    return seeds, pores


def oval(c, x, y, a, b, fill=VOID, color=LINE, width=0.8, layer=MAIN, n=28, **kw):
    c.path([(x + a * math.cos(2 * math.pi * k / n), y + b * math.sin(2 * math.pi * k / n)) for k in range(n)], closed=True, color=color, width=width, fill=fill, layer=layer, **kw)


def bar(c, x, y, length, word):
    """A scale bar with its word above it."""
    c.segment((x, y), (x + length, y), width=2.4, layer=MARK)
    words(c, x + length / 2, y + 0.24, word)


def shares(name, columns):
    """One row of counts.csv as numbers."""
    with open(DATA / "counts.csv", encoding="utf-8") as f:
        row = next(r for r in csv.DictReader(f) if r["picture"] == name)
    return [float(row[k]) for k in columns]


def twins(c, x, y, r, neck, inside=0.0, color=CERAMIC, width=1.4, fill=SOLID, border=True, layer=MAIN):
    """Two round grains of the radius r side by side, joined by a neck of the half width neck, their middles nearer by inside. Gives the middles."""
    d = r - inside
    left, right = (x - d, y), (x + d, y)
    # the fillet between the circles: a small circle that touches both and passes through (x, y + neck)
    s = (d * d + neck * neck - r * r) / (2 * (r - neck)) if neck < r else 0.0
    if neck <= 0 or s <= 0:
        for q in (left, right):
            c.circle(q, r, fill=fill, color=color, width=width, layer=layer)
        return left, right
    top = y + neck + s
    a = math.atan2(neck + s, d)                                         # the direction from the middle of a grain to the middle of the fillet
    pts = [(right[0] + r * math.cos(t), y + r * math.sin(t)) for t in _steps(-math.pi + a, math.pi - a)]
    pts += [(x + s * math.cos(t), top + s * math.sin(t)) for t in _steps(-a, -math.pi + a)]
    pts += [(left[0] + r * math.cos(t), y + r * math.sin(t)) for t in _steps(a, 2 * math.pi - a)]
    pts += [(x + s * math.cos(t), y - neck - s + s * math.sin(t)) for t in _steps(math.pi - a, a)]
    c.path(pts, closed=True, color=color, width=width, fill=fill, layer=layer)
    if border:
        c.segment((x, y - neck), (x, y + neck), color=LINE, width=1.4, layer=layer)
    return left, right


def _steps(a, b, n=40):
    return [a + (b - a) * k / n for k in range(n + 1)]


def field(c, name, x0, y0, s, lines=False, net=False):
    """One picture of the data lab, s centimetres for a micrometre."""
    seeds, pores = picture(name)
    grains(c, cells(seeds, 60.0, 32.0), x0, y0, s, fill=warm, width=0.8, frame=False)
    for x, y, a, b in pores:
        oval(c, x0 + s * x, y0 + s * y, s * a, s * b)
    if lines:
        for y in (10.0, 21.0):
            c.segment((x0, y0 + s * y), (x0 + 60 * s, y0 + s * y), color="#1D4ED8", width=0.9, layer=MARK)
        for x in (10.0, 20.0, 30.0, 40.0, 50.0):
            c.segment((x0 + s * x, y0), (x0 + s * x, y0 + 32 * s), color="#1D4ED8", width=0.9, dash="dashed", layer=MARK)
    if net:
        for j in range(10):
            for i in range(10):
                x, y = x0 + s * (3 + 6 * i), y0 + s * (1.6 + 3.2 * j)
                c.circle((x, y), 0.028, fill="#BE123C", color="#BE123C", width=0.3, layer=MARK)
    rect(c, x0, y0, x0 + 60 * s, y0 + 32 * s, width=1.3, layer=MARK)


def casting(w, h, left=True, right=True, ball=0.0, pitch=0.3, seed=1):
    """The grains of a bar between two walls, as (starts, grain of each start, zone of each grain): a skin of small grains at a cold wall, long grains inwards, and round ones
    in a middle of the width ball. A long grain is a chain of starts, so that its cell is long."""
    r, seeds, grain, zone = random.Random(seed), [], [], []

    def add(points, kind):
        seeds.extend(points)
        grain.extend([len(zone)] * len(points))
        zone.append(kind)

    lo, hi = (0.0, (w - ball) / 2) if left and right else (0.0, w - ball)
    for on, turn in ((left, 1), (right, -1)):
        if not on:
            continue
        d = 0.55 * pitch                                                    # the width of a grain of the skin
        for col in range(2):
            for k in range(round(h / d)):
                x, y = (col + 0.5) * d + r.uniform(-0.2, 0.2) * d, (k + 0.5) * d + r.uniform(-0.25, 0.25) * d
                add([(x if turn > 0 else w - x, y)], "skin")
        n = round(h / pitch)
        for k in range(n):
            y, slope = (k + 0.5) * pitch * h / (n * pitch) + r.uniform(-0.1, 0.1) * pitch, r.uniform(-0.03, 0.03)
            end = hi - 0.25 * pitch if k % 3 != 1 else lo + (hi - lo) * r.uniform(0.3, 0.6)
            xs, x = [], 2.45 * d
            while x < end:
                xs.append(x)
                x += 0.28 * pitch
            add([(x if turn > 0 else w - x, y + slope * x) for x in xs], "long")
    if ball > 0:
        x0 = (w - ball) / 2 if left and right else w - ball
        for x, y in starts(round(1.15 * ball * h / (2.1 * pitch) ** 2), ball - 0.7 * pitch, h, seed=seed + 7, near=0.72):
            add([(x0 + 0.35 * pitch + x, y)], "round")
    return seeds, grain, zone


def wholes(c, seeds, grain, w, h, x0, y0, s, fill=None, cut=None, width=1.0, color=BORDER):
    """The grains of which some have many starts: borders only between two grains. cut(i, polygon) gives the part of the cell i that is solid."""
    polys = cells(seeds, w, h)
    lines = []
    for i, p in enumerate(polys):
        q = cut(i, p) if cut else p
        if not q or len(q) < 3:
            continue
        colour = SHADES[grain[i] % len(SHADES)] if fill is None else fill(grain[i])
        c.path([(x0 + s * x, y0 + s * y) for x, y in q], closed=True, color=colour, width=0.7, fill=colour)
        for a, b in zip(q, q[1:] + q[:1]):
            m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            if min(m[0], w - m[0], m[1], h - m[1]) < 1e-6 or math.dist(a, b) < 1e-6:
                continue
            own = math.dist(m, seeds[i])
            near = [j for j in range(len(seeds)) if j != i and math.dist(m, seeds[j]) < own + 1e-6]
            if not any(grain[j] == grain[i] for j in near):
                lines.append((a, b))
    for a, b in lines:
        c.segment((x0 + s * a[0], y0 + s * a[1]), (x0 + s * b[0], y0 + s * b[1]), color=color, width=width)


def ball(p, x, y, r, n=48):
    """The part of a polygon in the circle round (x, y)."""
    for k in range(n):
        a = 2 * math.pi * k / n
        p = clip(p, math.cos(a), math.sin(a), r + x * math.cos(a) + y * math.sin(a)) if p else p
    return p


def cup(c, x, y, w, h, wall, colour=LINE, fill="#FFFFFF", width=1.3):
    """A cup cut through its middle, w wide outside, with its foot at y and its middle at x."""
    a, b = w / 2, w / 2 - wall
    c.path([(x - a, y + h), (x - a, y), (x + a, y), (x + a, y + h), (x + b, y + h), (x + b, y + wall), (x - b, y + wall), (x - b, y + h)], closed=True, color=colour, width=width, fill=fill)


def goods(c, k, x, y, s=1.0):
    """The four things of the first page, each about 2 cm wide, standing at y with the middle x: 0 cup, 1 clear plate, 2 powder, 3 chip."""
    if k == 0:
        c.path([(x - 0.75 * s, y + 1.35 * s), (x - 0.6 * s, y + 0.12 * s), (x - 0.45 * s, y), (x + 0.45 * s, y), (x + 0.6 * s, y + 0.12 * s), (x + 0.75 * s, y + 1.35 * s)], closed=True, color=LINE, width=1.3, fill="#FBFAF7")
        oval(c, x, y + 1.35 * s, 0.75 * s, 0.17 * s, fill="#ECE8E0", width=1.2)
    elif k == 1:
        c.path([(x - 0.8 * s, y + 0.1 * s), (x + 0.45 * s, y), (x + 0.8 * s, y + 1.15 * s), (x - 0.45 * s, y + 1.25 * s)], closed=True, color=LINE, width=1.3, fill="#E6F1F6")
        for d in (0.0, 0.22):
            c.segment((x - 0.35 * s + d * s, y + 0.35 * s), (x + 0.05 * s + d * s, y + 0.9 * s), color="#FFFFFF", width=2.2)
    elif k == 2:
        pts = [(x - 0.95 * s, y), (x - 0.6 * s, y + 0.2 * s), (x - 0.25 * s, y + 0.62 * s), (x, y + 0.75 * s), (x + 0.3 * s, y + 0.55 * s), (x + 0.6 * s, y + 0.2 * s), (x + 0.95 * s, y)]
        c.path(pts, closed=True, color=LINE, width=1.2, fill="#FBFAF7")
        r = random.Random(4)
        for _ in range(46):
            u = r.uniform(-0.8, 0.8)
            v = r.uniform(0.04, max(0.06, 0.62 * (1 - abs(u) / 0.86)))
            c.circle((x + u * s, y + v * s), 0.022, fill="#A8A29A", color="#A8A29A", width=0.2)
    else:
        c.path([(x - 0.8 * s, y + 0.1 * s), (x + 0.4 * s, y), (x + 0.8 * s, y + 0.6 * s), (x - 0.4 * s, y + 0.7 * s)], closed=True, color=LINE, width=1.3, fill="#6B7A90")
        c.path([(x - 0.8 * s, y + 0.1 * s), (x + 0.4 * s, y), (x + 0.4 * s, y - 0.12 * s), (x - 0.8 * s, y - 0.02 * s)], closed=True, color=LINE, width=1.0, fill="#4A566A")
        c.path([(x + 0.4 * s, y), (x + 0.8 * s, y + 0.6 * s), (x + 0.8 * s, y + 0.48 * s), (x + 0.4 * s, y - 0.12 * s)], closed=True, color=LINE, width=1.0, fill="#4A566A")


def crowd(w, h, n, seed, holes=0.16, spread=0.35, near=0.72):
    """Grains with pores at the places where three of them meet: (starts, pores as (x, y, radius)). holes is the largest radius."""
    r = random.Random(seed)
    seeds = starts(n, w, h, seed=seed, near=near)
    corners = []
    for p in cells(seeds, w, h):
        for x, y in p:
            if 0.02 * w < x < 0.98 * w and 0.03 * h < y < 0.97 * h and all(math.dist((x, y), q[:2]) > 1e-3 for q in corners):
                corners.append((x, y, holes * r.uniform(1 - spread, 1)))
    return seeds, corners


SENT = [(5 * n + 6 * ((n * n) % 29) + 13 * ((n * n * n) % 41)) % 30 for n in range(150)]      # the place that each of 150 molecules tries, one of 30


def used(n):
    """The places that are taken after n molecules were sent."""
    return set(SENT[:n])


def settled(w, h, sizes, seed, turns=260):
    """Balls of the given radii that were pushed apart in a box until they hardly overlap: (x, y, radius) for each."""
    r = random.Random(seed)
    at = [[r.uniform(q, w - q), r.uniform(q, h - q)] for q in sizes]
    side = 2 * max(sizes)
    for _ in range(turns):
        near = {}
        for i, (x, y) in enumerate(at):
            near.setdefault((int(x / side), int(y / side)), []).append(i)
        for (a, b), some in near.items():
            for i in some:
                for u in (-1, 0, 1):
                    for v in (-1, 0, 1):
                        for j in near.get((a + u, b + v), ()):
                            if j > i:
                                dx, dy = at[j][0] - at[i][0], at[j][1] - at[i][1]
                                d = math.hypot(dx, dy) or 1e-6
                                gap = sizes[i] + sizes[j] - d
                                if gap > 0:
                                    push = 0.5 * gap / d
                                    at[i][0] -= push * dx
                                    at[i][1] -= push * dy
                                    at[j][0] += push * dx
                                    at[j][1] += push * dy
        for i, q in enumerate(sizes):
            at[i][0] = min(w - q, max(q, at[i][0]))
            at[i][1] = min(h - q, max(q, at[i][1]))
    return [(x, y, q) for (x, y), q in zip(at, sizes)]


__all__ = ["CERAMIC", "SENT", "SOLID", "VOID", "ball", "bar", "casting", "crowd", "cup", "field", "goods", "oval", "picture", "rows", "settled", "shares", "tint", "twins", "used", "warm", "wholes"]
