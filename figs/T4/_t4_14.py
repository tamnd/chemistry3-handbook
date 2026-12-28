"""The shared numbers and shapes of the figures of T4, Chapter 14 (living beside a plant). The numbers of the text come from here as well.

No figure of this chapter shows how far a cloud goes, what was in a tank that failed, or a person who is hurt. The zones on the invented map have
round widths that an invented law gives, and nothing computes them.
"""

import csv
import math
from pathlib import Path

from _t4 import BACK, ENERGY, FILL, GONE, GREY, LINE, MARK, MASS, RIGHT, ROUND, WRONG, arrow, cross, hook, page, says, tint, words

from chb.figlib import FULL, figure
from chb.figlib import particles as pt
from chb.figlib import physics as ph

__all__ = ["AIR", "BACK", "ENERGY", "FENCE", "FILL", "FULL", "GONE", "GREEN", "GREY", "HOUSE", "LAW", "LINE", "MARK", "MASS", "RATE", "RIGHT", "RINGS", "ROUND", "ROSE", "SCHOOL", "WATER", "WRONG",
           "arrow", "chain", "chance", "cross", "decades", "figure", "fridge", "graph", "hook", "house", "land", "layer", "lot", "math", "node", "none", "page", "paper", "peg", "place", "plant", "pt", "rect",
           "rings", "rose", "row", "says", "school", "siren", "table", "tint", "towns", "truck", "words", "years"]

HOUSE, SCHOOL, GREEN, WATER, AIR = "#A16207", "#6D28D9", "#2F7D32", "#1F6FB8", "#0EA5C6"
HERE = Path(__file__).resolve().parents[2]


# ------------------------------------------------------------------------------------------ rare events
RATE = {"with deaths": 0.23, "all": 39 / 107}                       # large accidents with ammonium nitrate in a year, sin2026: 25 with deaths, 39 in all, 1916 to 2022


def none(rate, years):
    """The chance that nothing happens in so many years."""
    return math.exp(-rate * years)


def chance(k, mean):
    """The chance of exactly k events when the mean is known (F5)."""
    return math.exp(-mean) * mean ** k / math.factorial(k)


assert round(none(0.23, 10), 2) == 0.10 and round(none(0.23, 20), 2) == 0.01 and round(none(RATE["all"], 10), 3) == 0.026
assert round(1 - sum(chance(k, 5) for k in range(9)), 3) == 0.068 and round(math.sqrt(17), 1) == 4.1 and round(100 * 17 / 7031, 2) == 0.24
assert round(3 / 0.23) == 13 and round(16 / 0.23) == 70


def years():
    """The years and places of data/T4/accidents-by-year."""
    with open(HERE / "data/T4/accidents-by-year/extract/accidents.csv", encoding="utf-8") as f:
        return [(int(r["year"]), r["place"], r["where"]) for r in csv.DictReader(f)]


def decades():
    """How many of them each decade had, from 1921 to 1930 up to 2011 to 2020."""
    return [sum(a <= y < a + 10 for y, _, _ in years()) for a in range(1921, 2021, 10)]


assert decades() == [3, 0, 3, 1, 1, 1, 0, 3, 5, 3]


def towns(mean=5.0, draw=1, n=100):
    """The cases of a hundred equal towns in one year, by chance alone. interactive/rtk-hundred-towns draws the same numbers."""
    s, out = 7919 * draw + 104729, []
    for _ in range(n):
        s = s * 16807 % 2147483647
        u, k, p = s / 2147483647, 0, math.exp(-mean)
        total = p
        while u > total and k < 60:
            k += 1
            p *= mean / k
            total += p
        out.append(k)
    return out


# ------------------------------------------------------------------------------------------ the invented law and the invented town
RINGS = ((500, "inner", "no homes"), (1000, "middle", "few homes, no school"), (2000, "outer", "all, with a plan"))     # metres, given by an invented law
ROSE = {"N": 8, "NE": 6, "E": 7, "SE": 9, "S": 12, "SW": 27, "W": 20, "NW": 11}                                      # percent of the hours of a year, invented
assert sum(ROSE.values()) == 100
LAW = (((1974, "Flixborough"), (1976, "Seveso"), 1982, "directive of the European Community"), ((1984, "Bhopal"), (1985, "Institute"), 1986, "right-to-know act, United States"), ((2013, "West"), None, 2015, "law of Texas"))


# ------------------------------------------------------------------------------------------ plain shapes
def rect(c, x0, y0, x1, y1, colour="ink", fill=None, k=0.85, width=1.0, layer=FILL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(fill, k) if fill else None, color=colour, width=width, layer=layer)


def node(c, x, y, lines, w=3.0, h=0.95, colour=GREY, k=0.9):
    """One thing in a tree, with its middle at (x, y)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=colour, width=1.1, fill=tint(colour, k), layer=FILL)
    words(c, x, y, lines)
    return x, y, w, h


def chain(c, a, b, colour="ink"):
    """An arrow from the node a to the node b, from edge to edge, to the right."""
    c.path([(a[0] + a[2] / 2, a[1]), (b[0] - b[2] / 2 - 0.03, b[1])], color=colour, width=1.1, arrow="->")


def paper(c, x0, y0, x1, y1, colour=GREY, title=None):
    """A sheet of paper with a title."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="#FFFFFF", color=colour, width=1.1, layer=FILL)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.35, title)
        c.segment((x0 + 0.2, y1 - 0.65), (x1 - 0.2, y1 - 0.65), color=colour, width=0.7)


def table(c, x, y, widths, rows, h=0.62, head=MASS, heads=None):
    """Rows of words with the upper left corner at (x, y). The first row is the head. heads are the lines of the head cells."""
    top = y
    for i, cells in enumerate(rows):
        high = h * max(1, max(len(t) if isinstance(t, (list, tuple)) else 1 for t in cells) * 0.72)
        rect(c, x, top - high, x + sum(widths), top, colour=GREY, fill=head if i == 0 else GREY, k=0.82 if i == 0 else (0.97 if i % 2 else 0.92), width=0.6, layer=BACK)
        at = x
        for t, w in zip(cells, widths, strict=True):
            words(c, at + 0.12, top - high / 2, t, pos="right", gap=0)
            at += w
        top -= high
    return top


# ------------------------------------------------------------------------------------------ things
def house(c, x, y, s=0.5, colour=HOUSE, k=0.7):
    """A house that stands at (x, y), s wide."""
    c.path([(x - s / 2, y), (x + s / 2, y), (x + s / 2, y + 0.55 * s), (x, y + s), (x - s / 2, y + 0.55 * s)], closed=True, color=colour, width=0.9, fill=tint(colour, k), layer=MARK)


def school(c, x, y, s=0.9, colour=SCHOOL):
    """A long house with a flag."""
    rect(c, x - s / 2, y, x + s / 2, y + 0.45 * s, colour=colour, fill=colour, k=0.75, width=1.0, layer=MARK)
    c.segment((x, y + 0.45 * s), (x, y + 1.0 * s), color=colour, width=1.0)
    c.polygon([(x, y + s), (x + 0.35 * s, y + 0.88 * s), (x, y + 0.76 * s)], fill=colour, color=colour, width=0.6, layer=MARK)


def plant(c, x, y, s=1.0, colour=MASS):
    """A tank, a hall and a chimney that stand at (x, y), 1.7 s wide."""
    rect(c, x - 0.1 * s, y, x + 0.8 * s, y + 0.5 * s, colour=colour, fill=colour, k=0.7, layer=MARK)
    rect(c, x + 0.5 * s, y + 0.5 * s, x + 0.66 * s, y + 1.25 * s, colour=colour, fill=colour, k=0.5, layer=MARK)
    c.path([(x - 0.85 * s, y), (x - 0.25 * s, y), (x - 0.25 * s, y + 0.55 * s), (x - 0.4 * s, y + 0.72 * s), (x - 0.7 * s, y + 0.72 * s), (x - 0.85 * s, y + 0.55 * s)], closed=True, color=colour, width=1.0,
           fill=tint(colour, 0.8), layer=MARK)


def FENCE(c, x0, x1, y, h=0.6, step=0.28):
    """A fence from x0 to x1 that stands at y."""
    n = round((x1 - x0) / step)
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        c.segment((x, y), (x, y + h), color=GREY, width=0.9, layer=MARK)
    for a in (0.3, 0.85):
        c.segment((x0, y + a * h), (x1, y + a * h), color=GREY, width=0.9, layer=MARK)


def fridge(c, x, y, w=2.4, h=4.6):
    """A fridge with two doors that stands at (x, y)."""
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.18, color="ink", width=1.2, fill=tint(GREY, 0.93), layer=BACK)
    c.segment((x - w / 2, y + 0.3 * h), (x + w / 2, y + 0.3 * h), color="ink", width=1.0)
    for a in (0.16, 0.42):
        c.segment((x - w / 2 + 0.2, y + a * h), (x - w / 2 + 0.2, y + (a + 0.09) * h), color="ink", width=2.2)


def siren(c, x, y, s=0.6, colour=ENERGY):
    """A horn on a mast that stands at (x, y)."""
    c.segment((x, y), (x, y + 1.5 * s), color="ink", width=1.4)
    c.polygon([(x - 0.15 * s, y + 1.35 * s), (x + 0.75 * s, y + 1.05 * s), (x + 0.75 * s, y + 1.95 * s), (x - 0.15 * s, y + 1.65 * s)], fill=tint(colour, 0.6), color=colour, width=1.1, layer=MARK)
    for r in (0.35, 0.65):
        a = [math.radians(t) for t in range(-35, 36, 7)]
        c.path([(x + 0.75 * s + r * s * math.cos(t), y + 1.5 * s + r * s * math.sin(t)) for t in a], color=colour, width=1.0)


def peg(c, x, y, s=1.0, colour=GREY):
    """A game piece that stands for a person."""
    c.path([(x - 0.28 * s, y), (x + 0.28 * s, y), (x + 0.12 * s, y + 0.62 * s), (x - 0.12 * s, y + 0.62 * s)], closed=True, color=colour, width=1.0, fill=tint(colour, 0.6), layer=MARK)
    c.circle((x, y + 0.78 * s), 0.19 * s, color=colour, width=1.0, fill=tint(colour, 0.6), layer=MARK)


def truck(c, x, y, h=0.6, colour=GREY):
    rect(c, x, y + 0.18 * h, x + 1.9 * h, y + 0.95 * h, colour=colour, fill=colour, k=0.75, width=0.9)
    c.path([(x + 1.95 * h, y + 0.18 * h), (x + 2.6 * h, y + 0.18 * h), (x + 2.6 * h, y + 0.55 * h), (x + 2.35 * h, y + 0.8 * h), (x + 1.95 * h, y + 0.8 * h)], closed=True, color=colour, width=0.9,
           fill=tint(colour, 0.5), layer=FILL)
    for a in (0.4, 1.4, 2.25):
        c.circle((x + a * h, y + 0.15 * h), 0.15 * h, color="ink", width=0.9, fill="#FFFFFF", layer=MARK)


def layer(c, x, holes, y0=1.2, y1=5.6, colour=RIGHT, slant=0.7, w=0.16):
    """A slice that is seen a little from the side, with holes at the given heights (0 at the bottom, 1 at the top)."""
    c.path([(x, y0), (x + slant, y0 + 0.55), (x + slant, y1 + 0.55), (x, y1)], closed=True, color=colour, width=1.1, fill=tint(colour, 0.8), layer=FILL)
    for a in holes:
        y = y0 + 0.275 + a * (y1 - y0)
        c.path([(x + slant / 2 + w * math.cos(t / 12 * math.pi), y + 1.7 * w * math.sin(t / 12 * math.pi) + 0.6 * w * math.cos(t / 12 * math.pi)) for t in range(24)], closed=True, color=colour, width=1.0,
               fill="#FFFFFF", layer=MARK)
    return x + slant / 2


# ------------------------------------------------------------------------------------------ the map
def land(c, x0, y0, x1, y1, river=True):
    """The ground of the invented town, with a river on the right side."""
    rect(c, x0, y0, x1, y1, colour=GREY, fill=GREEN, k=0.94, width=1.0, layer=BACK)
    if river:
        n = 40
        pts = [(x1 - 0.95 + 0.22 * math.sin(4.5 * i / n), y0 + (y1 - y0) * i / n) for i in range(n + 1)]
        c.path([*pts, *[(x + 0.32, y) for x, y in reversed(pts)]], closed=True, color=None, fill=tint(WATER, 0.6), layer=BACK)


def rings(c, x, y, scale, names=True, colours=(WRONG, GONE, RIGHT), fill=True):
    """The three zones round (x, y). scale is centimetres for 1000 m."""
    for (r, name, _), col in reversed(list(zip(RINGS, colours, strict=True))):
        c.circle((x, y), scale * r / 1000, color=col, width=1.4, fill=tint(col, 0.86) if fill else None, layer=BACK)
        if names:
            words(c, x, y - scale * r / 1000 + 0.26, name, colour=col)


def rose(c, x, y, scale, colour=AIR):
    """The winds of a year at (x, y): each petal points to where the wind comes from."""
    for i, name in enumerate(("N", "NE", "E", "SE", "S", "SW", "W", "NW")):
        a, r = math.radians(90 - 45 * i), scale * ROSE[name]
        c.path([(x, y), (x + r * math.cos(a - 0.3), y + r * math.sin(a - 0.3)), (x + 1.04 * r * math.cos(a), y + 1.04 * r * math.sin(a)), (x + r * math.cos(a + 0.3), y + r * math.sin(a + 0.3))], closed=True,
               color=colour, width=1.0, fill=tint(colour, 0.6), layer=MARK)


def place(c, x, y, name, colour="ink", r=0.24):
    """A letter in a circle, for a place on the map."""
    c.circle((x, y), r, color=colour, width=1.2, fill="#FFFFFF", layer=MARK)
    c.text((x, y), name, pos="center", color=colour, gap=0)


def lot(c, xs, ys, s=0.3):
    """Houses at all the crossings."""
    for x in xs:
        for y in ys:
            house(c, x, y, s)


# ------------------------------------------------------------------------------------------ graphs
def graph(c, where, xr, yr, xt, yt, xname="", yname="", over=0.18, low=0.78, high=0.42, **kw):
    """A frame with its axes. The name of the upright axis stands over it, the other one under the middle of the graph."""
    f = ph.Frame(c, xr, yr, box=where)
    f.axes("", "", xticks=xt, yticks=yt, over=over, **kw)
    if xname:
        words(c, (where[0] + where[2]) / 2, where[1] - low, xname)
    if yname:
        words(c, where[0] - 0.35, where[3] + high, yname, pos="right")
    return f


def row(c, x0, x1, y, colour=GREY):
    """A thin level line."""
    c.segment((x0, y), (x1, y), color=colour, width=0.7)
