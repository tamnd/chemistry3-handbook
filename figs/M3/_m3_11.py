"""Chapter 11 of M3: the pictures of the data lab, round grains with necks, pots, and the net of a gel."""

import csv
import math
from functools import lru_cache
from pathlib import Path

from _m3 import CERAMIC, LINE, rect, words
from _micro import cells, grains, rows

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


__all__ = ["CERAMIC", "SOLID", "VOID", "bar", "field", "oval", "picture", "rows", "shares", "tint", "twins", "warm"]
