"""Shared by the figures of P7, Chapter 9: the partner of the chapter, the profile after a step, the row of boxes, the disc that turns,
the foil with a closed back, the two tables of measured currents, and a table."""

import math
import random

from _p7 import GREY, METAL, REDUCED, STRUT, WATER, tint
from _p7_01 import names, rows
from _p7_numbers import F, cottrell, heat

from chb.figlib import BACK, MARK

PARTNER = REDUCED                                  # the partner gives its electron away, so it is the reduced form
RUST = "#9A3412"                                   # hydrogen in palladium is a ring in this colour
GOOD, BAD = "#0F6B5C", "#B3123B"                   # right and wrong, always with a mark beside the colour
D, NU = 7e-10, 0.89e-6                             # m^2/s: the partner of the chapter, and water at 25 degrees Celsius


# ------------------------------------------------------------------------------------------ after a step
def layer(t, d=D):
    """The thickness of the diffusion layer in metres after t seconds in still liquid."""
    return math.sqrt(math.pi * d * t)


def profile(x, t, d=D):
    """The concentration at x metres from the metal, as a part of the full one."""
    return math.erf(x / math.sqrt(4 * d * t))


def current(t):
    """The current density of the partner in mA/cm^2 after t seconds, for 1 mmol/L."""
    return 0.1 * cottrell(t, 1.0, D)


assert [round(1e6 * layer(t), 1) for t in (0.01, 1, 100)] == [4.7, 46.9, 468.9] and round(1000 * current(1)) == 144


def walk(steps, boxes=40):
    """The rows of the pencil grid, the metal in place 0: each box becomes the mean of its two neighbours."""
    row = [0.0] + [1.0] * boxes
    out = [row]
    for _ in range(steps):
        row = [0.0] + [(row[k - 1] + row[k + 1]) / 2 for k in range(1, boxes)] + [1.0]
        out.append(row)
    return out


# ------------------------------------------------------------------------------------------ flow
def disc_limit(turns):
    """The limiting current density in mA/cm^2 of a disc with this many turns in a minute."""
    return 0.1 * 0.620 * F * D ** (2 / 3) * NU ** (-1 / 6) * math.sqrt(2 * math.pi * turns / 60)


def disc_layer(turns):
    """The still layer in metres that belongs to it."""
    return 0.1 * F * D / disc_limit(turns)


assert [round(disc_limit(n), 3) for n in (400, 900, 1600, 2500)] == [0.311, 0.467, 0.622, 0.778]
assert [round(1e6 * disc_layer(n), 1) for n in (400, 900, 1600, 2500)] == [21.7, 14.5, 10.9, 8.7]
SPEEDS = (400, 625, 900, 1225, 1600, 2025, 2500)


def oxygen(name, **where):
    """The seven current densities in mA/cm^2 of the first row of the table `name` in which the columns have the values of `where`."""
    for r in rows("rotating-disc-oxygen", name):
        if all(r[k] == v for k, v in where.items()):
            return [float(r[f"j_{n}rpm"]) for n in SPEEDS]
    raise ValueError(f"no row {where} in {name}")


# ------------------------------------------------------------------------------------------ the foil
PALLADIUM = 2.2e-11                                # m^2/s, hydrogen in the foil


def foil(um, step):
    """The measured current of a foil: (seconds, mA without the sign)."""
    return [(float(r["t_s"]), abs(float(r["I_mA"]))) for r in rows("palladium-step", "currents") if r["foil_um"] == str(um) and r["step"] == str(step)]


def closed_back(t, thickness, d=PALLADIUM):
    """The current of a foil with a closed back, as a part of what the root of the time gives."""
    y = thickness**2 / (d * t)
    return 1 + 2 * sum((-1) ** n * math.exp(-n * n * y) for n in range(1, 80))


def power(p, q):
    """The power of the time between two points (time, current)."""
    return math.log(q[1] / p[1]) / math.log(q[0] / p[0])


def nearest(series, t):
    return min(series, key=lambda p: abs(math.log(p[0] / t)))


TIMES = (0.6, 1, 2, 5, 10, 20, 50, 100, 200, 500)
_OUT = [nearest(foil(55, 2), t) for t in TIMES]
assert [round(power(p, q), 2) for p, q in zip(_OUT, _OUT[1:], strict=False)] == [-0.34, -0.44, -0.47, -0.46, -0.48, -0.77, -1.38, -1.8, -1.96]


# ------------------------------------------------------------------------------------------ drawing
def partner(c, x, y, r=0.11):
    """One particle of the partner: a filled dot."""
    c.circle((x, y), r, color=PARTNER, width=0.5, fill=PARTNER, layer=MARK)


def used(c, x, y, r=0.11):
    """The same particle after it has reacted: an open ring."""
    c.circle((x, y), r, color=PARTNER, width=1.0, fill="white", layer=MARK)


def metal(c, x0, y0, x1, y1):
    """The metal of an electrode in a drawing of particles."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=0.7, fill=tint(METAL, 0.45))


def water(c, x0, y0, x1, y1, k=0.88):
    """A piece of the liquid, without a surface."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(WATER, k), layer=BACK)


def crowd(n, x0, y0, x1, y1, gap, seed, full, taken=()):
    """n places in a box, none nearer than gap to another. full(part) is the chance of a place at this part of the width."""
    rng, out = random.Random(seed), []
    for _ in range(400000):
        if len(out) == n:
            return out
        p = (rng.uniform(x0, x1), rng.uniform(y0, y1))
        if rng.random() < full((p[0] - x0) / (x1 - x0)) and all(math.hypot(p[0] - q[0], p[1] - q[1]) >= gap for q in (*out, *taken)):
            out.append(p)
    raise ValueError("no room for so many particles")


def shade(level):
    """The fill of a box that holds this part of the full amount."""
    return "white" if level <= 0 else tint(PARTNER, 1 - 0.55 * level)


def cells(c, x, y, w, h, values, words=None, size=None):
    """A row of boxes from the lower left corner (x, y). The first one is the metal. words are drawn in the boxes; an empty string stays free."""
    for k, v in enumerate(values):
        a = x + w * k
        c.path([(a, y), (a + w, y), (a + w, y + h), (a, y + h)], closed=True, color="ink", width=0.7, fill=v if isinstance(v, str) else shade(v))
        if words and words[k]:
            c.text((a + w / 2, y + h / 2), STRUT + words[k], size=size) if size else c.text((a + w / 2, y + h / 2), STRUT + words[k])


def powers(f, x=(), y=()):
    """Thin lines at 2 to 9 times each power of ten in x and y, for a frame that holds logarithms."""
    for axis, span in ((0, x), (1, y)):
        for p in span:
            for k in range(2, 10):
                v = p + math.log10(k)
                lo, hi = (f.xr, f.yr)[axis]
                if lo < v < hi:
                    a, b = ((f(v, f.yr[0]), f(v, f.yr[1])), (f(f.xr[0], v), f(f.xr[1], v)))[axis]
                    f.c.segment(a, b, color="light", width=0.3, layer=BACK)


def square(c, x, y, r=0.085, colour="ink", full=True):
    c.path([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], closed=True, color=colour, width=0.8, fill=colour if full else "white", layer=MARK)


def tick(c, x, y, s=0.16, colour=GOOD):
    c.path([(x - s, y), (x - 0.25 * s, y - 0.8 * s), (x + 1.1 * s, y + s)], color=colour, width=1.8)


def cross(c, x, y, s=0.15, colour=BAD):
    c.segment((x - s, y - s), (x + s, y + s), color=colour, width=1.8)
    c.segment((x - s, y + s), (x + s, y - s), color=colour, width=1.8)


def grid(c, x, y, widths, table, h=0.72, head=True, left=1):
    """A table drawn from its upper left corner (x, y): widths are those of the columns, table is a list of rows of words. The first `left`
    columns stand at their left ends, the others in the middle. An empty string is a free place for the reader."""
    right, low = x + sum(widths), y - h * len(table)
    for k in range(len(table) + 1):
        strong = k in (0, len(table)) or (head and k == 1)
        c.segment((x, y - h * k), (right, y - h * k), color="ink" if strong else "light", width=0.9 if strong else 0.5)
    for k, row in enumerate(table):
        at = x
        for m, (w, words) in enumerate(zip(widths, row, strict=True)):
            if words:
                p = (at + (0.12 if m < left else w / 2), y - h * (k + 0.5))
                c.text(p, STRUT + (r"\textbf{" + words + "}" if head and k == 0 else words), pos="right" if m < left else "center", gap=0)
            at += w
    return low


def key(c, x, y, words, colour="accent", width=2.0, dash="solid", long=0.65):
    """A short line and what it stands for."""
    c.segment((x, y), (x + long, y), color=colour, width=width, dash=dash)
    c.text((x + long + 0.15, y), STRUT + words, pos="right", gap=0)


__all__ = ["BACK", "BAD", "D", "F", "GOOD", "GREY", "MARK", "NU", "PALLADIUM", "PARTNER", "RUST", "SPEEDS", "TIMES", "cells", "closed_back", "cross",
           "crowd", "current", "disc_layer", "disc_limit", "foil", "grid", "heat", "key", "layer", "metal", "names", "nearest", "oxygen", "partner",
           "power", "powers", "profile", "shade", "square", "tick", "used", "walk", "water"]
