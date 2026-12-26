"""Shared by the figures of M1, Chapter 2: the two pictures of a giant, the clump and the chain, and the samples of the Nobel lecture of 1953.

    snake(c, 1, 4, 60, 12)            sixty units tied to one chain, twelve in a row, with red ends if ends=True
    clump(c, 3, 3, 19)                nineteen small rings that only touch, round the place (3, 3)
    hexa(c, 2, 2, 0.3)                one ring with six corners
    SHORT and LONG                    Tables 5 and 6 of the lecture, as typed in data/M1/staudinger-1953
    pressure(10, 225_000)             the osmotic pressure in pascal of 10 g/L at 25 degrees Celsius, and height() the column of water in metres

In all pictures of this chapter orange is the clump of small molecules, blue the chain, and red the end of a chain.
"""

import csv
import math
import os
import random

from _m1_03 import FULL, GREY, GRID, INK, LIQUID, MASS, NUM, SOFT, W, Graph, bold, cross, figure, frame, hook, page, places, rect, say, says, table, tint
from _m1_03 import RIGHT, WRONG

SMALL, CHAIN, END = MASS, NUM, WRONG

_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M1", "staudinger-1953", "extract")


def _table(name):
    with open(os.path.join(_DATA, name), encoding="utf-8") as f:
        return [tuple(float(v) for v in row) for row in list(csv.reader(f))[1:]]


SHORT = [(r[0], r[2], r[4]) for r in _table("table5.csv")]                # molar mass from the pressure, from the ends, and the units
LONG = [(r[0], r[1], 1000 * r[2] / 100, r[3] / 10) for r in _table("table6.csv")]      # molar mass, units, viscosity number and constant in mL/g
ODD = next(r for r in LONG if r[1] == 145)
assert len(SHORT) == 5 and len(LONG) == 8 and round(LONG[-1][2]) == 521 and round(ODD[2], 1) == 66.5


def pressure(rho, molar, kelvin=298.15):
    """The osmotic pressure in pascal of rho grams in a litre."""
    return rho * 1000 * 8.314462618 * kelvin / molar


def height(rho, molar):
    """The height in metres of the column of water that holds this pressure."""
    return pressure(rho, molar) / (997 * 9.80665)


assert round(height(10, 225_000), 4) == 0.0113 and round(height(10, 22_800), 3) == 0.111 and round(height(10, 342.3), 1) == 7.4


def hexa(c, x, y, r=0.2, color=SMALL, light=0.75, width=1.0, turn=30):
    """A ring with six corners. turn=0 has a corner at the right."""
    c.polygon([(x + r * math.cos(math.radians(turn + 60 * k)), y + r * math.sin(math.radians(turn + 60 * k))) for k in range(6)], color=color,
              fill=tint(color, light), width=width)


def _nest(n, step):
    """n places in a close packing round (0, 0), the nearest first."""
    spots = [(step * (i + j / 2), step * j * math.sqrt(3) / 2) for i in range(-6, 7) for j in range(-6, 7)]
    return sorted(spots, key=lambda p: (round(math.hypot(*p), 6), math.atan2(p[1], p[0])))[:n]


def clump(c, x, y, n=19, r=0.16, step=0.36, color=SMALL):
    """A crowd of n small rings that touch and are not tied."""
    for a, b in _nest(n, step):
        hexa(c, x + a, y + b, r, color)


def way(x, y, n, across, step=0.3, drop=0.42):
    """The places of n units of a chain that goes to and fro, `across` units in a row, from the upper left corner (x, y)."""
    out = []
    for k in range(n):
        line, i = divmod(k, across)
        out.append((x + step * (i if line % 2 == 0 else across - 1 - i), y - drop * line))
    return out


def snake(c, x, y, n, across, step=0.3, drop=0.42, r=0.09, ends=False, color=CHAIN, light=0.6, width=1.2):
    """A chain of n units on the places of `way`."""
    spots = way(x, y, n, across, step, drop)
    tied(c, spots, r, ends, color, light, width)
    return spots


def tied(c, spots, r=0.09, ends=False, color=CHAIN, light=0.6, width=1.2):
    """Units at these places, tied to one chain. With ends=True the two ends are red and larger."""
    c.path(spots, color=color, width=width)
    for k, p in enumerate(spots):
        last = ends and k in (0, len(spots) - 1)
        c.circle(p, r * 1.5 if last else r, n=16, color=END if last else color, fill=END if last else tint(color, light), width=0.7)


def tube(c, x, base, top, level, wide=0.4, ink=GREY):
    """A narrow tube that is open at its upper end, with liquid up to the height level."""
    rect(c, x - wide / 2, base, x + wide / 2, level, None, "#A9CFE6", 0)
    c.segment((x - wide / 2, base), (x - wide / 2, top), color=ink, width=1.3)
    c.segment((x + wide / 2, base), (x + wide / 2, top), color=ink, width=1.3)


def logs(g, side="x", names=None, low=0.33):
    """Ticks at the powers of ten on an axis that carries the logarithm. names gives the word for each power."""
    a, b = g.xs if side == "x" else g.ys
    for n in range(math.floor(a), math.ceil(b)):
        for k in range(2, 10):
            v = n + math.log10(k)
            if a <= v <= b:
                if side == "x":
                    g.c.segment((g.x(v), g.r[1] - 0.05), (g.x(v), g.r[1]), color=GREY, width=0.6)
                else:
                    g.c.segment((g.r[0] - 0.05, g.y(v)), (g.r[0], g.y(v)), color=GREY, width=0.6)
    ticks = [(n, w) for n, w in names.items() if a <= n <= b]
    if side == "x":
        g.frame((), ticks, low=low)
    else:
        g.frame(ticks, ())


def dot(c, x, y, r=0.1, ink=CHAIN, full=True, width=1.4):
    c.circle((x, y), r, n=24, color=ink, fill=ink if full else "white", width=width)


def thread_of(c, x, y, n):
    """n units as a thread round (x, y), with 0.035 cm for each unit, so that four chains can be compared by eye."""
    long, wide = 0.035 * n, 1.9
    rows = max(1, math.ceil(long / wide))
    points = []
    for k in range(rows):
        part = min(wide, long - k * wide)
        side = [(x - (wide if rows > 1 else part) / 2 + part * j / 12, y + 0.17 * (rows - 1) / 2 - 0.17 * k + 0.03 * (-1) ** j) for j in range(13)]
        points += side if k % 2 == 0 else [(2 * x - a, b) for a, b in side]
    c.path(points, color=CHAIN, width=1.6)


def osmosis_axes(c):
    """The axes of the problem with four pressures, with a fine grid and the four points."""
    g = Graph(c, (1.3, 1.05, 13.1, 6.3), (0, 9), (20, 40))
    for k in range(1, 45):
        c.segment((g.x(0.2 * k), g.r[1]), (g.x(0.2 * k), g.r[3]), color="#EEF0F3", width=0.5)
    for v in range(21, 41):
        c.segment((g.r[0], g.y(v)), (g.r[2], g.y(v)), color="#EEF0F3" if v % 5 else GRID, width=0.5)
    g.frame((20, 25, 30, 35, 40), range(10))
    g.names("grams of polymer in a litre", "$\\Pi/\\rho$ in Pa m³/kg")
    for rho, v in ((2, 27.3), (4, 29.7), (6, 32.2), (8, 34.7)):
        dot(c, g.x(rho), g.y(v), 0.11, INK)
    return g


__all__ = ["CHAIN", "END", "FULL", "GREY", "GRID", "Graph", "INK", "LIQUID", "LONG", "ODD", "RIGHT", "SHORT", "SMALL", "SOFT", "W", "WRONG", "bold", "clump", "cross", "dot",
           "figure", "frame", "height", "hexa", "hook", "logs", "math", "osmosis_axes", "page", "places", "pressure", "random", "rect", "say", "says", "snake", "table", "thread_of", "tied", "tint", "tube", "way"]
