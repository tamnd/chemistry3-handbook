"""Shared by the figures of T4, Chapter 11 "Aromatics, Dyes and Intermediates": rings that lie on their side, bottle, shirt and tablet,
fibres, and the numbers of the text with an `assert` for each printed one.

No figure of this chapter gives a temperature, a pressure or a recipe of a catalyst, and none shows a way to one half of a dye
(docs/plan/volumes/T4.md, section 7). A temperature in a graph is a property of a pure substance.
"""

import math

from _t4 import *
from _t4 import __all__ as _all
from _t4_01 import person, plot, rect
from _t4_10 import band, bead, f, graph, molecule
from _t4_numbers import molar

from chb.figlib import FULL, figure

RING, OXY, NITRO, SULF, INK = "#0F6868", "#B91C1C", "#2F6FB0", "#A16207", "#3F4650"   # the ring, oxygen, nitrogen, sulfur, carbon
PARA, META, ORTHO, ETHYL = "#0F6868", "#B45309", "#6D28D9", "#6B7280"                 # the four molecules C8H10
WOOL, COTTON, POLY = "#A9793F", "#4F7F34", "#2F4B8F"                                  # the three fibres
R = 8.314

# ---------------------------------------------------------------------------------------------- the numbers of the text
BENZ, CUM, PHE, PRO, PENE, O2 = molar("C6H6"), molar("C9H12"), molar("C6H6O"), molar("C3H6O"), molar("C3H6"), molar("O2")
XYL, ACID, GLY, UNIT, H2O, ENE = molar("C8H10"), molar("C8H6O4"), molar("C2H6O2"), molar("C10H8O4"), molar("H2O"), molar("C2H4")
BPA, CAPRO = molar("C15H16O2"), molar("C6H11NO")

assert [round(v / PHE, 2) for v in (PRO, CUM, BENZ, PENE, O2)] == [0.62, 1.28, 0.83, 0.45, 0.34]
assert abs((CUM + O2 - PHE - PRO) / PHE) < 1e-6
assert [round(v / BPA, 3) for v in (2 * PHE, PRO)] == [0.825, 0.254]
assert [round(25 * v / UNIT, 1) for v in (ACID, GLY, 2 * H2O, XYL, ENE)] == [21.6, 8.1, 4.7, 13.8, 3.6]
assert [round(v / ACID, 2) for v in (XYL, 3 * O2, 3 * O2 / 0.2314, 2 * H2O)] == [0.64, 0.58, 2.50, 0.22]
assert round(BENZ / CAPRO, 2) == 0.69


def out_after(n, share):
    """The part of the first xylenes that is out as para-xylene after n rounds, when each round takes the share."""
    return 1 - (1 - share) ** n


assert [round(100 * out_after(n, 0.24)) for n in (1, 2, 3, 4, 5, 8, 9, 10)] == [24, 42, 56, 67, 75, 89, 92, 94]

HEAT, ENTROPY = {"ortho": 19.0, "meta": 17.2, "para": 17.9}, {"ortho": 353.6, "meta": 358.2, "para": 358.2 - R * math.log(2)}


def shares(t):
    """The shares of the three xylenes at equilibrium as gases at t kelvins."""
    w = {k: math.exp(-1000 * HEAT[k] / (R * t) + ENTROPY[k] / R) for k in HEAT}
    s = sum(w.values())
    return {k: v / s for k, v in w.items()}


assert [round(100 * shares(t)["para"]) for t in (298, 500, 800)] == [23, 24, 24]
BOIL = {"ethyl": 136.2, "para": 138.3, "meta": 139.2, "ortho": 143.9}                 # degrees Celsius, linstrom2026
MELT = {"ethyl": -94.2, "para": 13.2, "meta": -48, "ortho": -25.4}
WIDTH = {"para": 6.6, "ethyl": 6.6, "meta": 7.3, "ortho": 7.3}                        # angstroms, li2026xylene

LB = 0.45359                                                                           # thousand million pounds in million tonnes
USA = {k: v * LB for k, v in {"benzene": 14.9, "ethylbenzene": 13.9, "cumene": 5.8, "cyclohexane": 2.2, "styrene": 11.4, "polystyrene": 6.4, "phenol": 4.4,
                               "propanone": 2.9, "caprolactam": 1.7, "adipic": 2.0, "toluene": 8.3, "para": 7.9, "ortho": 1.1, "acid": 10.0}.items()}
assert [round(USA[k], 1) for k in ("benzene", "toluene", "para", "ortho", "acid", "styrene", "phenol", "propanone")] == [6.8, 3.8, 3.6, 0.5, 4.5, 5.2, 2.0, 1.3]
INTO = {"ethylbenzene": USA["ethylbenzene"] * BENZ / molar("C8H10"), "cumene": USA["cumene"] * BENZ / CUM, "cyclohexane": USA["cyclohexane"] * BENZ / molar("C6H12")}
assert [round(v, 1) for v in INTO.values()] == [4.6, 1.7, 0.9]


# ---------------------------------------------------------------------------------------------- rings that may be turned
def hexa(c, x, y, r=0.55, groups=(), turn=0, colour="ink", width=1.2, fill=None, stub=0.4, layer=MAIN, inner=True):
    """A benzene ring with a corner at the angle turn. groups is a list of (angle, words, colour); empty words give a line only. Gives a
    function from an angle and a length after the corner to the point."""
    def at(a, more=0.0):
        t = math.radians(a)
        return x + (r + more) * math.cos(t), y + (r + more) * math.sin(t)

    p = [at(turn + 60 * k) for k in range(6)]
    c.path(p, closed=True, color=colour, width=width, fill=fill, layer=layer)
    if inner:
        for k in inner if isinstance(inner, tuple) else (0, 2, 4):
            a, b = p[k], p[(k + 1) % 6]
            s, e = [(x + 0.77 * (q[0] - x), y + 0.77 * (q[1] - y)) for q in (a, b)]
            c.segment((s[0] + 0.1 * (e[0] - s[0]), s[1] + 0.1 * (e[1] - s[1])), (e[0] - 0.1 * (e[0] - s[0]), e[1] - 0.1 * (e[1] - s[1])), color=colour, width=width, layer=layer)
    for a, what, ink in groups:
        c.segment(at(a), at(a, stub), color=ink if not what else colour, width=width, layer=layer)
        if what:
            u = math.cos(math.radians(a))
            if abs(u) < 0.3:
                c.text(at(a, stub + 0.2), what, pos="center", color=ink, gap=0)
            else:
                c.text(at(a, stub + 0.02), what, pos="right" if u > 0 else "left", color=ink, gap=1.2)
    return at


def bond(c, p, q, order=1, colour="ink", width=1.2, cut=(0, 0)):
    """A line between two points for a bond, two lines for a double bond; cut leaves room for the letters at the ends."""
    d = math.dist(p, q)
    u, v = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    a, b = (p[0] + cut[0] * u, p[1] + cut[0] * v), (q[0] - cut[1] * u, q[1] - cut[1] * v)
    for t in ((0,) if order == 1 else (-0.05, 0.05)):
        c.segment((a[0] - t * v, a[1] + t * u), (b[0] - t * v, b[1] + t * u), color=colour, width=width)


def azo(c, p, q, colour=NITRO, letter="N"):
    """The bridge N=N between the points p and q, which are corners of two rings: up at the first, down at the second."""
    d = math.dist(p, q)
    u, v = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    m = [(p[0] + s * d * u - t * v, p[1] + s * d * v + t * u) for s, t in ((0.31, 0.2), (0.69, -0.2))]
    bond(c, p, m[0], cut=(0, 0.17))
    bond(c, m[0], m[1], 2, colour=colour, cut=(0.17, 0.17), width=1.5)
    bond(c, m[1], q, cut=(0.17, 0))
    for z in m:
        c.text(z, f(letter), pos="center", color=colour, gap=0)
    return m


# ---------------------------------------------------------------------------------------------- things
def bottle(c, x, y, h=2.6, colour="#2F6FB0", share=0.0, line="ink", width=1.1):
    """A drink bottle with its foot at (x, y), filled to a share of its height."""
    w = 0.17 * h
    half = [(w * 0.9, 0), (w, 0.03 * h), (w, 0.3 * h), (0.86 * w, 0.36 * h), (0.86 * w, 0.48 * h), (w, 0.54 * h), (w, 0.66 * h), (0.75 * w, 0.78 * h), (0.36 * w, 0.88 * h), (0.36 * w, 0.95 * h)]
    out = [(x + u, y + v) for u, v in half] + [(x - u, y + v) for u, v in reversed(half)]
    c.path(out, closed=True, color=line, width=width, fill=tint(colour, 0.82))
    if share:
        low = [(u, v) for u, v in half if v <= share * h]
        a, b = [q for q in half if q[1] <= share * h][-1], [q for q in half if q[1] > share * h][0]
        t = (share * h - a[1]) / (b[1] - a[1])
        low.append((a[0] + t * (b[0] - a[0]), share * h))
        c.path([(x + 0.9 * u, y + v + 0.02) for u, v in low] + [(x - 0.9 * u, y + v + 0.02) for u, v in reversed(low)], closed=True, color=None, width=0, fill=tint(colour, 0.45))
    c.path([(x - 0.42 * w, y + 0.95 * h), (x + 0.42 * w, y + 0.95 * h), (x + 0.42 * w, y + h), (x - 0.42 * w, y + h)], closed=True, color=line, width=width, fill=colour)


def shirt(c, x, y, w=2.6, colour=POLY, line="ink", pocket=False):
    """A shirt with its middle at (x, y)."""
    half = [(0.13, 0.42), (0.27, 0.36), (0.5, 0.12), (0.37, -0.02), (0.27, 0.1), (0.27, -0.45)]
    c.path([(x + w * u, y + w * v) for u, v in half] + [(x - w * u, y + w * v) for u, v in reversed(half)] + [(x - 0.07 * w, y + 0.34 * w), (x + 0.07 * w, y + 0.34 * w)], closed=True, color=line,
           width=1.1, fill=tint(colour, 0.35))
    if pocket:
        c.path([(x + 0.05 * w, y + 0.13 * w), (x + 0.19 * w, y + 0.13 * w), (x + 0.19 * w, y), (x + 0.05 * w, y)], closed=True, color=line, width=0.8, fill=tint(colour, 0.2))


def tablet(c, x, y, r=0.6, colour="#E5E7EB"):
    """A round tablet, seen a little from above."""
    ell = lambda dy: [(x + r * math.cos(math.radians(a)), y + dy + 0.42 * r * math.sin(math.radians(a))) for a in range(0, 360, 8)]     # noqa: E731
    low, top = ell(-0.32 * r), ell(0)
    c.path(low, closed=True, color="ink", width=1.0, fill=tint(GREY, 0.6))
    c.path([(x - r, y - 0.32 * r), (x + r, y - 0.32 * r), (x + r, y), (x - r, y)], closed=True, color=None, width=0, fill=tint(GREY, 0.6))
    for s in (-1, 1):
        c.segment((x + s * r, y - 0.32 * r), (x + s * r, y), width=1.0)
    c.path(top, closed=True, color="ink", width=1.0, fill=colour)
    c.segment((x - 0.8 * r, y - 0.2 * r), (x + 0.8 * r, y + 0.2 * r), color=GREY, width=1.2)


def strand(c, x0, x1, y, colour, wide=0.3, wave=0.05, turns=2.0):
    """A piece of a fibre as a soft band from x0 to x1."""
    n = 60
    way = [(x0 + (x1 - x0) * k / n, y + wave * math.sin(2 * math.pi * turns * k / n)) for k in range(n + 1)]
    c.path([(u, v + wide / 2) for u, v in way] + [(u, v - wide / 2) for u, v in reversed(way)], closed=True, color=colour, width=1.0, fill=tint(colour, 0.6))


def rod(c, x, y, long=1.0, turn=90.0, colour=PARA, kind="para", s=1.0, layer=FILL):
    """A xylene without a scale: a hexagon with its two groups as balls. kind says where the second ball is."""
    r = 0.24 * s
    t = math.radians(turn)
    at = lambda a, d: (x + d * math.cos(t + math.radians(a)), y + d * math.sin(t + math.radians(a)))     # noqa: E731
    c.path([at(60 * k, r) for k in range(6)], closed=True, color=colour, width=1.0, fill=tint(colour, 0.55), layer=MARK)
    for a in {"para": (0, 180), "meta": (0, 120), "ortho": (0, 60)}[kind]:
        c.segment(at(a, r), at(a, 1.65 * r), color=colour, width=1.4, layer=MARK)
        c.circle(at(a, 1.95 * r), 0.42 * r, n=20, fill=tint(colour, 0.3), color=colour, width=0.8, layer=MARK)


__all__ = [*_all, "ACID", "BENZ", "BOIL", "BPA", "CAPRO", "COTTON", "CUM", "ENE", "ETHYL", "FULL", "GLY", "H2O", "INK", "INTO", "MELT", "META", "NITRO", "O2", "ORTHO", "OXY", "PARA",
           "PENE", "PHE", "POLY", "PRO", "R", "RING", "SULF", "UNIT", "USA", "WIDTH", "WOOL", "XYL", "azo", "band", "bead", "bond", "bottle", "f", "figure", "graph", "hexa", "math",
           "molar", "molecule", "out_after", "person", "plot", "rect", "rod", "shares", "shirt", "strand", "tablet"]
