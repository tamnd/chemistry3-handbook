"""Shared by the figures of T3, Chapter 2: bottles and their labels, dots of vapour, rooms, people, a graph with its words, and the
air of a room with a leak.

Each number is computed here, and an `assert` compares it with the text.
"""

import math
import random

from _t3 import GONE, GREY, MASS, WATER, WRONG, words
from chb.figlib import BACK, FILL, LABEL, MAIN, MARK, tint
from chb.figlib import physics as ph

WALL = "#475569"


# ---------------------------------------------------------------------------------------------- numbers of the text
def conc(t, leak=1000.0, volume=50.0, change=2.0):
    """Milligrams in a cubic metre after t hours, from clean air. leak in mg/h, volume in m³, change in 1/h."""
    return leak / (change * volume) * (1 - math.exp(-change * t))


assert abs(conc(60) - 10) < 1e-9 and abs(conc(60, change=1) - 20) < 1e-9
assert round(math.log(10) / 2, 2) == 1.15 and round(math.log(10), 1) == 2.3
LIQUIDS = [("A", 200, 500, 400), ("B", 2, 10, 200), ("C", 0.02, 1, 20)]          # mbar, limit in ppm, quotient over the liquid
for _, _p, _l, _q in LIQUIDS:
    assert abs(_p * 1000 / _l - _q) < 1e-9
assert abs(0.95 * 0.001 + 0.05 - 0.051) < 1e-4
assert round(1000 / 110, 1) == 9.1 and 15 * 110 == 1650


def fall(d, way=1.5, rho=1000.0, mu=1.8e-5):
    """Seconds that a small ball of the diameter d in metres needs for `way` metres in still air."""
    return way / (rho * 9.81 * d * d / 18 / mu)


assert 480 < fall(1e-5) < 510 and 13.5 < fall(1e-6) / 3600 < 14.5 and round(math.sqrt(3 / 9.81), 2) == 0.55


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


def axis(c, x0, x1, y, marks):
    """One lying axis with an arrow. marks is a list of (place, words)."""
    c.arrow((x0, y), (x1, y), color="ink", width=1.0)
    for x, t in marks:
        c.segment((x, y - 0.07), (x, y + 0.07), color="ink", width=0.9)
        if t:
            words(c, x, y - 0.35, t, size="footnotesize")


def rect(c, x0, y0, x1, y1, colour="ink", fill=None, k=0.85, width=1.0, layer=FILL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(fill, k) if fill else None, color=colour, width=width, layer=layer)


def liquid_map(c, where):
    """The map of the liquids: the limit to the right, the vapour pressure upwards, both in steps of ten."""
    return graph(c, where, (0, 4), (-2, 3), range(5), range(-2, 4), "limit in the air, ppm", "vapour pressure, mbar",
                 xticklabels=["1", "10", "100", "1000", "10{,}000"], yticklabels=["0.01", "0.1", "1", "10", "100", "1000"])


def same_quotient(c, f, q, colour, dash="solid", width=1.1):
    """The line of one quotient over the liquid on the map. Gives its right or upper end in the drawing."""
    def y(x):
        return x + math.log10(q) - 3

    x0, x1 = max(0, -2 - math.log10(q) + 3), min(4, 3 - math.log10(q) + 3)
    f.curve(((x0, x1), (y(x0), y(x1))), color=colour, dash=dash, width=width)
    return f(x1, y(x1))


# ---------------------------------------------------------------------------------------------- people, labels, bottles
def person(c, x, y, h=0.8, colour="ink", mask=False, arms=0.45):
    """Somebody who stands; (x, y) is the place of the feet and h the height."""
    kw = {"color": colour, "width": 1.6 if h > 0.6 else 1.1}
    c.circle((x, y + 0.88 * h), 0.12 * h, fill=colour, layer=MARK, **kw)
    c.segment((x, y + 0.76 * h), (x, y + 0.40 * h), **kw)
    for s in (1, -1):
        c.segment((x, y + 0.40 * h), (x + s * 0.16 * h, y), **kw)
        c.segment((x, y + 0.68 * h), (x + s * 0.20 * h, y + arms * h), **kw)
    if mask:
        rect(c, x - 0.09 * h, y + 0.79 * h, x + 0.09 * h, y + 0.88 * h, colour, "#FFFFFF", 0.0, 0.9, layer=LABEL)


def rhomb(c, x, y, r, layer=MARK):
    """The empty picture of a label: a white square on its corner with a red edge."""
    c.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill="#FFFFFF", color=WRONG, width=1.5, layer=layer)


def skull(c, x, y, r):
    rhomb(c, x, y, r)
    c.circle((x, y + 0.18 * r), 0.27 * r, fill="ink", color="ink", width=0.5, layer=LABEL)
    rect(c, x - 0.13 * r, y - 0.2 * r, x + 0.13 * r, y, "ink", "#111827", 0.0, 0.5, layer=LABEL)
    for s in (1, -1):
        c.circle((x + s * 0.11 * r, y + 0.18 * r), 0.065 * r, fill="#FFFFFF", color="#FFFFFF", width=0.3, layer=LABEL)
        c.segment((x - s * 0.36 * r, y - 0.48 * r), (x + s * 0.36 * r, y - 0.26 * r), color="ink", width=1.1, layer=LABEL)


def flame(c, x, y, r):
    rhomb(c, x, y, r)
    p = [(-0.18, -0.38), (-0.32, -0.12), (-0.2, 0.12), (-0.12, -0.02), (0.02, 0.5), (0.16, 0.16), (0.3, 0.02), (0.27, -0.2), (0.14, -0.38)]
    c.polygon([(x + a * r, y + b * r) for a, b in p], fill="ink", color="ink", width=0.4, layer=LABEL)


def bottle(c, x, y, w=1.0, h=2.0, level=0.55, colour=WATER, lid=True, label=True):
    """A bottle with its floor at y and its middle at x. Gives the middle of its label."""
    a, n, s = w / 2, 0.17 * w, 0.62 * h
    outline = [(x - a, y), (x + a, y), (x + a, y + s), (x + n, y + 0.8 * h), (x + n, y + 0.92 * h), (x - n, y + 0.92 * h), (x - n, y + 0.8 * h), (x - a, y + s)]
    rect(c, x - a, y, x + a, y + level * h, None, colour, 0.7, 0, layer=BACK)
    c.polygon(outline, fill=None, color="ink", width=1.2, layer=MAIN)
    if lid:
        rect(c, x - 1.35 * n, y + 0.92 * h, x + 1.35 * n, y + h, "ink", WALL, 0.3, 0.9, layer=MAIN)
    m = (x, y + 0.31 * h)
    if label:
        rect(c, x - 0.82 * a, m[1] - 0.24 * h, x + 0.82 * a, m[1] + 0.24 * h, GREY, "#FFFFFF", 0.0, 0.8, layer=MAIN)
    return m


def lines_of_text(c, x, y, w, n=3, step=0.13):
    """Grey lines in place of small print, around (x, y)."""
    for i in range(n):
        yy = y + step * ((n - 1) / 2 - i)
        c.segment((x - w / 2, yy), (x + w / 2 * (1 if i < n - 1 else 0.3), yy), color=GREY, width=0.8, layer=MARK)


# ---------------------------------------------------------------------------------------------- vapour, rooms, vessels
def specks(c, x0, y0, x1, y1, n, seed=1, colour=GONE, r=0.045, keep=None, apart=2.6, layer=MAIN):
    """n dots at places by chance with a fixed seed, never one on the other. keep(x, y) says where a dot may be."""
    rng, done, tries = random.Random(seed), [], 0
    while len(done) < n:
        tries += 1
        if tries > 60000:
            raise ValueError(f"only {len(done)} of {n} dots find a place")
        p = (rng.uniform(x0, x1), rng.uniform(y0, y1))
        if (keep is None or keep(*p)) and all(math.hypot(p[0] - q[0], p[1] - q[1]) > apart * r for q in done):
            done.append(p)
            c.circle(p, r, fill=colour, color=None, layer=layer)
    return done


def room(c, x0, y0, x1, y1, fill=None):
    """The walls of a room in section."""
    if fill:
        rect(c, x0, y0, x1, y1, None, fill, 0.9, 0, layer=BACK)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=WALL, width=2.0, closed=True)


def table(c, x0, x1, y, h=0.7):
    c.segment((x0, y), (x1, y), color="ink", width=1.8)
    for x in (x0 + 0.12, x1 - 0.12):
        c.segment((x, y), (x, y - h), color="ink", width=1.2)


def tub(c, x, y, w=1.2, h=0.6, colour=WATER, level=0.65):
    """An open tub with a liquid, with the middle of its floor at (x, y)."""
    a = w / 2
    rect(c, x - a, y, x + a, y + level * h, None, colour, 0.65, 0, layer=BACK)
    c.path([(x - a, y + h), (x - a, y), (x + a, y), (x + a, y + h)], color="ink", width=1.3)
    c.segment((x - a, y + level * h), (x + a, y + level * h), color=colour, width=0.9)


def clock(c, x, y, r, h0=8, h1=16):
    """A clock with the hours from h0 to h1 as a grey part of its face."""
    def p(h, s=1.0):
        a = math.radians(90 - 30 * h)
        return x + s * r * math.cos(a), y + s * r * math.sin(a)

    c.circle((x, y), r, fill="#FFFFFF", color="ink", width=1.3, layer=FILL)
    n = 40
    c.polygon([(x, y)] + [p(h0 + (h1 - h0) * i / n, 0.8) for i in range(n + 1)], fill=tint(MASS, 0.6), color=None, layer=MAIN)
    for h in range(12):
        c.segment(p(h, 0.86), p(h), color="ink", width=0.8)
    c.segment((x, y), p(h0, 0.55), color="ink", width=1.6, layer=MARK)
    c.segment((x, y), p(12, 0.75), color="ink", width=1.0, layer=MARK)


__all__ = ["BACK", "FILL", "LABEL", "LIQUIDS", "MAIN", "MARK", "WALL", "axis", "bottle", "clock", "conc", "fall", "flame", "graph", "lines_of_text", "liquid_map", "person",
           "rect", "rhomb", "room", "same_quotient", "skull", "specks", "table", "tub"]
