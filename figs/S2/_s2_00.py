"""Shared by the pictures of the first and the last pages of S2: a card with a sign, a drop with a face, and one small picture for each chapter and for each word."""

import math

import numpy as np
from _s2 import (
    CM,
    INK,
    WATER,
    WATER_EDGE,
    Art,
    apple,
    away,
    box,
    card,
    cloud,
    drop,
    page,
    pool,
    rim,
    spline,
)
from _s2_02 import plate
from _s2_04 import SEA, berg
from _s2_06 import dewy_grass
from _s2_07 import rainbox
from _s2_08 import corners, grown
from _s2_08 import flake as crystal
from _s2_09 import drops_hill
from _s2_11 import globe
from _s2_can import can, onto
from _s2_ice import block
from _s2_steam import DRIFT, SPOUT, kettle, whitecloud

from chb.figlib import FULL

YES, NO, EDGE = "#E9F4E4", "#FBE6E2", "#C9B99C"
BLUE, DEEP = "#8CC8E8", "#1F557D"


class _Pen:
    """A page that only looks how large a picture gets."""

    def __init__(self):
        self.pts = []

    def path(self, pts, **_):
        self.pts.append(np.atleast_2d(np.asarray(pts, float)))

    def circle(self, p, r, **_):
        self.pts.append(np.array([(p[0] - r, p[1] - r), (p[0] + r, p[1] + r)]))

    def text(self, *_, **__):
        """A word does not count."""


def fit(c, b, draw, foot=False):
    """Draws `draw(a)` as large as it can be in the box b, in its middle, or with `foot` on its lower edge."""
    pen = _Pen()
    draw(Art(pen))
    p = np.concatenate(pen.pts)
    (x0, y0), (x1, y1) = p.min(axis=0), p.max(axis=0)
    s = min((b[2] - b[0]) / (x1 - x0), (b[3] - b[1]) / (y1 - y0))
    y = b[1] - s * y0 if foot else (b[1] + b[3]) / 2 - s * (y0 + y1) / 2
    a = Art(c, ((b[0] + b[2]) / 2 - s * (x0 + x1) / 2, y), s)
    draw(a)
    return a


def tick(a):
    """A green tick, 1 unit wide, with its middle at (0, 0)."""
    a.stroke([(-0.5, 0.0), (-0.15, -0.38), (0.5, 0.45)], "#2E7D43", 5, soft=False)


def cross(a):
    """A red cross, 0.8 units wide, with its middle at (0, 0)."""
    for s in (-1, 1):
        a.stroke([(-0.4, -0.4 * s), (0.4, 0.4 * s)], "#C0392B", 6, soft=False)


def grid(c, n, per, height, gap=0.16, words=(), fills=None):
    """n cards, `per` in a row, that fill a page FULL wide and this many inches high. Gives for each card its box."""
    page(c, FULL, height)
    rows = -(-n // per)
    w, h = (CM * FULL - 0.1 - gap * (per - 1)) / per, (CM * height - 0.1 - gap * (rows - 1)) / rows
    out = []
    for k in range(n):
        x, y = 0.05 + (w + gap) * (k % per), 0.05 + (h + gap) * (rows - 1 - k // per)
        card(c, x, y, x + w, y + h, words[k] if words else "", fill=fills[k] if fills else "#FFFFFF")
        out.append((x, y, x + w, y + h))
    return out


def dashed(a, pts, color=WATER_EDGE, width=1.8, on=4, step=6):
    """A closed line of short pieces: something is there, and nobody can see it."""
    p = spline(pts)
    for k in range(0, len(p), step):
        a.stroke(p[k:k + on], color, width, soft=False)


def droplet(a, r=1.0, seen=True):
    """The drop of the book, with two eyes and a smile. When it is in the air (`seen` is False), it has a dashed line only."""
    if seen:
        drop(a, (0, 0), r, BLUE, DEEP)
    else:
        q = [(0, 1.9), (0.75, 0.3), (0.6, -0.65), (0, -1.0), (-0.6, -0.65), (-0.75, 0.3)]
        dashed(a, [(r * x, r * y) for x, y in q])
    for x in (-0.28, 0.28):
        a.dot((x * r, -0.02 * r), 0.09 * r, DEEP)
    a.stroke([(-0.25 * r, -0.38 * r), (0, -0.52 * r), (0.25 * r, -0.38 * r)], DEEP, 1.3)


def arrows_round(a, r=1.0, color="#C2562E", width=3.0):
    """Four bent arrows that make a ring."""
    for k in range(4):
        t = np.radians(np.linspace(90 * k + 112, 90 * k + 158, 12))
        p = np.stack([r * np.cos(t), r * np.sin(t)], axis=1)
        a.stroke(p, color, width, soft=False)
        e, u = math.radians(90 * k + 170), math.radians(90 * k + 156)
        a.shape([(r * math.cos(e), r * math.sin(e)), ((r + 0.15) * math.cos(u), (r + 0.15) * math.sin(u)), ((r - 0.15) * math.cos(u), (r - 0.15) * math.sin(u))], color, color, 0.8)


def _puddle(a):
    pool(a, rim(1.0))


def _evaporate(a):
    pool(a, rim(0.8))
    for x in (-0.55, 0.0, 0.55):
        away(a, (x, 0.3), 1.3)


def _iceberg(a):
    a.shape(box(-5.4, -5.2, 5.4, 0.0, 0.1), SEA, None)
    berg(a)


def _steam(a):
    kettle(a)
    whitecloud(a.sub((SPOUT[0] + 0.85, SPOUT[1] + 0.55), 0.7), DRIFT[:7])


def _condense(a):
    can(a, 1.0)
    for d in (-1, 1):
        onto(a, (2.2 * d, 1.7), (1.05 * d, 1.25))


def _hexagon(a):
    for r, f in ((1.0, "#D9EEF8"), (0.62, "#EEF8FD")):
        a.shape(corners(r), f, "#4F87B0", 1.4)
    for x, y in corners(1.0):
        a.stroke([(0.62 * x, 0.62 * y), (x, y)], "#4F87B0", 1.0, soft=False)


def _round(a):
    globe(a.sub(s=0.72))
    arrows_round(a, 1.12)


SMALL = {
    "puddle": _puddle,
    "evaporate": _evaporate,
    "melt": lambda a: block(a, 0.35),
    "iceberg": _iceberg,
    "steam": _steam,
    "cloud": lambda a: cloud(a, "#FFFFFF", "#7F8894"),
    "condense": _condense,
    "dew": lambda a: dewy_grass(a, -1.5, 1.5),
    "crystal": _hexagon,
    "snowflake": lambda a: crystal(a, grown((1, 0, 1)), plate=0.28),
    "cycle": _round,
    "rain": lambda a: rainbox(a, drops=((-0.9, 0.16), (0.1, 0.18), (0.95, 0.15)), falling=((-0.4, 1.1, 0.13), (0.6, 1.3, 0.13))),
    "hill": lambda a: drops_hill(a, 5, 0.2, 0.3),
    "apple": apple,
}


def small(c, b, name, foot=False):
    """The small picture `name`, as large as it can be in the box b."""
    return fit(c, b, SMALL[name], foot)


def dish(a, w=1.0):
    """A white plate."""
    plate(a, w)


__all__ = ["BLUE", "CM", "DEEP", "EDGE", "INK", "NO", "WATER", "WATER_EDGE", "YES", "Art", "arrows_round", "cross", "dashed", "dish", "droplet", "fit", "grid", "small", "tick"]
