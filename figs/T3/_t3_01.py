"""Shared by the figures of T3, Chapter 1: a graph with its words, people, houses, a cut through the ground, the store with a hole
and the chances of the barriers.

Each number is computed here, and an `assert` compares it with the text.
"""

import math
import random

from _t3 import GONE, GREY, WATER, words
from chb.figlib import BACK, FILL, MAIN, MARK, tint
from chb.figlib import physics as ph

EARTH, GRASS = "#7A5C3E", "#5E7D3A"
VOICE = "#475569"
LEAD = [(1975, 189), (1980, 128), (1985, 46), (1990, 16)]            # thousand tonnes in petrol for transport, data/T3/lead-in-petrol
SHORT_TON = 0.90718474
assert round(200 * SHORT_TON) == 181


# ---------------------------------------------------------------------------------------------- a graph
def graph(c, where, xr, yr, xt, yt, xname="", yname="", over=0.18, low=0.78, high=0.42, **kw):
    """A frame with its axes. The name of the upright axis stands over it, the other one under the middle of the graph."""
    f = ph.Frame(c, xr, yr, box=where)
    f.axes("", "", xticks=xt, yticks=yt, over=over, **kw)
    if xname:
        words(c, (where[0] + where[2]) / 2, where[1] - low, xname)
    if yname:
        words(c, where[0] - 0.35, where[3] + high, yname, pos="right")
    return f


def rect(c, x0, y0, x1, y1, colour="ink", fill=None, k=0.85, width=1.0, layer=FILL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(fill, k) if fill else None, color=colour, width=width, layer=layer)


# ---------------------------------------------------------------------------------------------- people and houses
def person(c, x, y, h=0.8, colour="ink"):
    """Somebody who stands; (x, y) is the place of the feet and h the height."""
    kw = {"color": colour, "width": 1.6 if h > 0.6 else 1.1}
    c.circle((x, y + 0.88 * h), 0.12 * h, fill=colour, layer=MARK, **kw)
    c.segment((x, y + 0.76 * h), (x, y + 0.40 * h), **kw)
    for s in (1, -1):
        c.segment((x, y + 0.40 * h), (x + s * 0.16 * h, y), **kw)
        c.segment((x, y + 0.68 * h), (x + s * 0.20 * h, y + 0.45 * h), **kw)


def house(c, x, y, w=0.7, h=0.45, colour="ink", fill=GREY, cellar=0.0):
    """A house with a roof; (x, y) is the left end of its floor on the ground. With `cellar` it has a room under the ground."""
    rect(c, x, y, x + w, y + h, colour, fill, 0.8, 0.9)
    c.polygon([(x - 0.08, y + h), (x + w + 0.08, y + h), (x + w / 2, y + h + 0.42 * w)], fill=tint(fill, 0.55), color=colour, width=0.9)
    if cellar:
        rect(c, x, y - cellar, x + w, y, colour, "#FFFFFF", 0.0, 0.9)


def school(c, x, y, w=1.7, h=0.62, colour="ink"):
    """A long house with a row of windows and a flag."""
    rect(c, x, y, x + w, y + h, colour, "#C8A46B", 0.6, 0.9)
    n = max(int(w / 0.34), 2)
    for i in range(n):
        a = x + w * (i + 0.5) / n
        rect(c, a - 0.08, y + 0.28, a + 0.08, y + 0.48, colour, "#FFFFFF", 0.0, 0.5, layer=MAIN)
    c.segment((x + w / 2, y + h), (x + w / 2, y + h + 0.45), color=colour, width=0.9)
    c.polygon([(x + w / 2, y + h + 0.45), (x + w / 2 + 0.3, y + h + 0.35), (x + w / 2, y + h + 0.24)], fill=colour, color=colour, width=0.5)


def fence(c, x0, x1, y, h=0.45, step=0.28, colour=GREY):
    n = round((x1 - x0) / step)
    for i in range(n + 1):
        a = x0 + (x1 - x0) * i / n
        c.segment((a, y), (a, y + h), color=colour, width=1.0, layer=MARK)
    for t in (0.35, 0.8):
        c.segment((x0, y + t * h), (x1, y + t * h), color=colour, width=0.8, layer=MARK)


def grass(c, x0, x1, y, step=0.16, h=0.13, seed=1):
    rng = random.Random(seed)
    a = x0
    while a < x1:
        c.segment((a, y), (a + rng.uniform(-0.05, 0.05), y + h * rng.uniform(0.6, 1.2)), color=GRASS, width=0.8)
        a += step


def drum(c, x, y, w=0.3, h=0.38, colour=GONE, lean=0.0):
    """A drum of steel with its lower left corner at (x, y)."""
    co, si = math.cos(math.radians(lean)), math.sin(math.radians(lean))

    def p(a, b):
        return x + co * a - si * b, y + si * a + co * b

    c.polygon([p(0, 0), p(w, 0), p(w, h), p(0, h)], fill=tint(colour, 0.6), color=colour, width=0.8, layer=MAIN)
    for t in (0.33, 0.67):
        c.segment(p(0, t * h), p(w, t * h), color=colour, width=0.6, layer=MARK)


def tub(x0, x1, y, deep, slope=0.35):
    """The corners of a ditch with slanted sides, from its left upper edge over the floor to the right one."""
    return [(x0, y), (x0 + slope, y - deep), (x1 - slope, y - deep), (x1, y)]


def rain(c, x0, x1, y0, y1, n, seed=3, colour=WATER):
    rng = random.Random(seed)
    for i in range(n):
        a, b = x0 + (x1 - x0) * (i + rng.uniform(0.2, 0.8)) / n, rng.uniform(y0 + 0.2, y1)
        c.segment((a, b), (a - 0.07, b - 0.22), color=colour, width=0.9)


def cloud(c, x, y, s=1.0, colour=GREY):
    for dx, dy, r in ((-0.42, 0, 0.24), (0, 0.13, 0.34), (0.42, 0, 0.26)):
        c.circle((x + s * dx, y + s * dy), s * r, fill=tint(colour, 0.75), color=None, layer=FILL)
    rect(c, x - 0.42 * s, y - 0.24 * s, x + 0.42 * s, y + 0.05 * s, None, colour, 0.75, 0)


def speech(c, x0, y0, x1, y1, tip, colour=VOICE):
    """An empty speech box; the tip points to where the question should have come from."""
    c.rounded_rect(x0, y0, x1, y1, 0.18, color=colour, width=1.1, fill="#FFFFFF", dash="dashed")
    c.segment((x0, (y0 + y1) / 2 + 0.12), tip, color=colour, width=0.9)
    c.segment((x0, (y0 + y1) / 2 - 0.12), tip, color=colour, width=0.9)


# ---------------------------------------------------------------------------------------------- the store with a hole
def store(a, k, last, end):
    """What the store holds at the end of each year, and what escapes in each year. Filled up to and including the year `last`."""
    s, out, held = 0.0, [], [0.0]
    for n in range(1, end + 1):
        out.append(k * s)
        s = (1 - k) * s + (a if n <= last else 0)
        held.append(s)
    return held, out


HELD, LOST = store(1000, 0.03, 30, 100)
assert round(HELD[30]) == 19966 and round(max(LOST)) == 599 and LOST.index(max(LOST)) == 30
assert round(math.log(2) / -math.log(0.97), 1) == 22.8


# ---------------------------------------------------------------------------------------------- the barriers
def all_fail(n, p=1e-2, common=0.0):
    """The chance that n barriers fail in the same year, with a common cause that breaks all of them."""
    return common + (1 - common) * p**n


assert abs(all_fail(3) - 1e-6) < 1e-12 and 1.0e-3 < all_fail(3, common=1e-3) < 1.01e-3 and 0.0109 < all_fail(1, common=1e-3) < 0.0111


# ---------------------------------------------------------------------------------------------- a use that grows, invented
def in_use(t):
    """Thousand tonnes in use in the year t: an S-shaped curve that ends at 80."""
    return 80 / (1 + math.exp(-(t - 24) / 5.46))


assert abs(in_use(30) - 60) < 0.1 and in_use(10) < 6


__all__ = ["BACK", "EARTH", "FILL", "GRASS", "HELD", "LEAD", "LOST", "MAIN", "MARK", "SHORT_TON", "VOICE", "all_fail", "cloud", "drum", "fence", "graph", "grass",
           "house", "in_use", "person", "rain", "rect", "school", "speech", "store", "tub"]
