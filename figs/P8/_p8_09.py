"""The numbers of P8, Chapter 9, and the shapes, small pictures and maps of its figures.

Each printed number of the chapter that a figure shows is computed here, and an `assert` compares it with the text. Lengths are in
nanometres, energies in units of kT at 25 °C, where kT is 4.1e-21 J as in the text. The maps come from data/P8/soap-maps. In two
rows of the map of sodium dodecyl sulfate, at 26 and 28 °C, the file leaves the state open; they are drawn as crystals with
something else, because the rows below and above are of this kind.
"""

import math
import random

from _p8 import ball
from _p8_08 import (BACK, EDGE, FILL, FULL, GLASS, GRAIN, GREY, HEAD, LABEL, MAIN, MARK, METAL, OIL, OILEDGE, REPEL, RIGHT, SEAT, STRUT, TAIL, WATER, WRONG,
                    bend_of, chain, cross, curve, cut, dot, figure, head, hook, mark, page, panel, plot, polar, poly, pool, rect, says, sign, smooth,
                    soap, table, tail, tint, words)

KT = 4.1e-21
KBEND = 20.0                                 # bending stiffness, our round number, in kT
LINE = 40e-12 * 1e-9 / KT                    # price of an edge, 40 pN, in kT for each nanometre


# ------------------------------------------------------------------------------------------------------ the numbers
def volume(n, tails=1):
    return tails * (0.0274 + 0.0269 * n)


def length(n):
    return 0.15 + 0.1265 * n


V, L = volume(12), length(12)


def packing(a, n=12, tails=1):
    return volume(n, tails) / (a * length(n))


def shape(p):
    """The smallest shape that is allowed."""
    return "ball" if p <= 1 / 3 else "rod" if p <= 0.5 else "sheet" if p <= 1 else "inside out"


def filled(n):
    """The number of tails with n carbons in a full round ball."""
    return 4 / 3 * math.pi * length(n) ** 3 / volume(n)


assert (round(V, 3), round(L, 2)) == (0.350, 1.67)
assert [round(k * V / L, 2) for k in (3, 2, 1)] == [0.63, 0.42, 0.21]
assert [round(filled(n)) for n in (8, 12, 16)] == [27, 56, 94]
assert [round(packing(0.60, tails=k), 2) for k in (1, 2)] == [0.35, 0.70]

FOUR = {"A": (1, 0.75), "B": (1, 0.48), "C": (2, 0.60), "D": (2, 1.00)}                         # tails, head area: the check of 9.1
assert [round(packing(a, tails=t), 2) for t, a in FOUR.values()] == [0.28, 0.44, 0.70, 0.42]
THREE = {"P": (10, 1, 0.70), "Q": (16, 1, 0.45), "R": (14, 2, 0.62)}                            # carbons, tails, head area: the first problem
assert [round(packing(a, n, t), 2) for n, t, a in THREE.values()] == [0.30, 0.47, 0.68]

R1 = 4 * KBEND / LINE


def way(radius, x, edge=LINE):
    """Energy of a disc of this radius that is bent as far as x, from 0 for flat to 1 for closed."""
    return 8 * math.pi * KBEND * x + 2 * math.pi * radius * edge * math.sqrt(max(0.0, 1 - x))


assert round(R1, 1) == 8.2 and round(way(R1, 1)) == 503
assert abs(max(way(R1, i / 1000) for i in range(1001)) - way(R1, 0) - 126) < 1


def layers(r, thick=4.0, area=0.65):
    """Lipids in the outer and in the inner layer of a bag."""
    return 4 * math.pi * r ** 2 / area, 4 * math.pi * (r - thick) ** 2 / area


assert [round(v, -2) for v in layers(50)] == [48300, 40900]


# ------------------------------------------------------------------------------------------------------ the maps
KIND = {"L1": "liquid", "H1": "rods", "La": "sheets", "La1": "sheets", "La2": "sheets", "La1+La2": "sheets"}
LAND = {"liquid": tint(WATER, 0.78), "rods": tint(SEAT, 0.66), "sheets": tint(OIL, 0.5), "between": tint(REPEL, 0.72), "mixed": tint(GREY, 0.82),
        "crystals": tint(GREY, 0.5)}


def kind(state):
    if state in KIND:
        return KIND[state]
    if state == "U" or ("X" in state and "+" in state):
        return "mixed"
    return "crystals" if state[0] == "X" else "between"


MAPS = {}
for _r in table("P8", "soap-maps", "extract", "maps.csv"):
    MAPS.setdefault(_r["soap"], {}).setdefault(int(_r["temperature_C"]), []).append((int(_r["from_wt_percent"]), int(_r["to_wt_percent"]), _r["state"]))


def state_at(name, t, w):
    return next(s for a, b, s in MAPS[name][t] if a <= w <= b)


assert [(a, b) for a, b, s in MAPS["SDS"][70] if s in ("L1", "H1", "La")] == [(0, 39), (42, 63), (72, 87)]
assert [kind(state_at("SDS", t, w)) for w, t in ((50, 60), (78, 64), (60, 14), (20, 40))] == ["rods", "sheets", "mixed", "liquid"]


def runs(name, t, join=None):
    """The kinds of one row of a map, joined: (from, to, kind) with borders half way between two percents. join puts kinds together."""
    out = []
    for a, b, s in sorted(MAPS[name][t]):
        k = (join or {}).get(kind(s), kind(s))
        a, b = max(0.0, a - 0.5), min(100.0, b + 0.5)
        if out and out[-1][2] == k:
            out[-1] = (out[-1][0], b, k)
        else:
            out.append((a, b, k))
    return out


def lands(c, at, name, t0, t1, lines=True, colour=True, join=None):
    """The map of one soap from t0 to t1 °C as steps of 2 degrees, each land in its colour, with a dark line on each border."""
    rows = [t for t in MAPS[name] if t0 <= t <= t1]
    last = None
    for t in rows:
        lo, hi = max(t0, t - 1), min(t1, t + 1)
        here = runs(name, t, join)
        for a, b, k in here:
            if colour:
                c.path([at(a, lo), at(b, lo), at(b, hi), at(a, hi)], closed=True, color=None, fill=LAND[k], layer=BACK)
            if lines and a > 0:
                c.segment(at(a, lo), at(a, hi), color=GREY, width=0.7, layer=FILL)
        if lines and last:
            cuts = sorted({v for r in (here, last) for a, b, _ in r for v in (a, b)})
            of = lambda r, m: next(k for a, b, k in r if a <= m <= b)  # noqa: E731
            for a, b in zip(cuts, cuts[1:], strict=False):
                if of(here, (a + b) / 2) != of(last, (a + b) / 2):
                    c.segment(at(a, lo), at(b, lo), color=GREY, width=0.7, layer=FILL)
        last = here


# ------------------------------------------------------------------------------------------------------ shapes of molecules
def turn(p, angle, u, v):
    """The point (u, v) of a small frame with its zero at p, turned by the angle."""
    s, k = math.sin(math.radians(angle)), math.cos(math.radians(angle))
    return p[0] + u * k - v * s, p[1] + u * s + v * k


def bilayer(c, x0, x1, y, n, charge=-1, tall=0.8, r=0.13, gap=0.04, bend=18.0, width=1.0, angle=0.0):
    """Two layers of molecules, tail to tail, n in each, with the heads above and below. Gives half the thickness with the heads."""
    q, p = tall + 0.9 * r + gap, ((x0 + x1) / 2, y)
    for k in range(n):
        u = (x1 - x0) * ((k + 0.5) / n - 0.5)
        soap(c, turn(p, angle, u, q), angle - 90, charge, tall, r, bend=bend_of(k, bend), width=width)
        soap(c, turn(p, angle, u, -q), angle + 90, charge, tall, r, bend=bend_of(k + 5, bend), width=width)
    return q + r


def capsule(c, p, half, n, caps=5, charge=-1, tall=0.7, r=0.12, angle=0.0, bend=18.0, width=0.9, ink=HEAD, cap=None):
    """A rod cut along its axis: a middle part of the length 2 half with n molecules on each side, and two half balls with `caps`
    molecules each. cap is the colour of the heads there. Gives the radius with the heads."""
    q = tall + 0.9 * r + 0.05
    for k in range(n):
        u = 2 * half * ((k + 0.5) / n - 0.5)
        soap(c, turn(p, angle, u, q), angle - 90, charge, tall, r, bend=bend_of(k, bend), width=width, ink=ink)
        soap(c, turn(p, angle, u, -q), angle + 90, charge, tall, r, bend=bend_of(k + 5, bend), width=width, ink=ink)
    for s in (0, 180):
        o = turn(p, angle, half if s == 0 else -half, 0)
        for k in range(caps):
            a = angle + s - 90 + 180 * (k + 0.5) / caps
            soap(c, polar(o, a, q), a + 180, charge, tall * (0.75 if k % 2 else 1), r, bend=bend_of(k, bend), width=width, ink=cap or ink)
    return q + r


def cone(c, tip, angle, tall, small, wide, colour=TAIL, light=0.72, r=0.14, charge=-1, dash="solid", heads=True, layer=MAIN):
    """The room of a molecule in the plane: a piece with the width `small` at the end of the tail (at tip) and `wide` at the head."""
    pts = [turn(tip, angle, 0, small / 2), turn(tip, angle, tall, wide / 2), turn(tip, angle, tall, -wide / 2), turn(tip, angle, 0, -small / 2)]
    c.path(pts, closed=True, color=colour, width=0.9, fill=tint(colour, light), layer=layer, dash=dash)
    if heads:
        head(c, turn(tip, angle, tall + 0.2 * r, 0), r, charge)


def worm(c, pts, thick=0.2, edge=HEAD, inside=OIL, layer=MAIN, ends=True):
    """A worm seen from far: a red skin of heads with yellow inside, `thick` centimetres wide."""
    pt = 28.35 * thick
    c.path(pts, color=edge, width=pt, layer=layer)
    if ends:
        for p in (pts[0], pts[-1]):
            c.circle(p, thick / 2, color=None, fill=edge, layer=layer)
    c.path(pts, color=tint(inside, 0.35), width=0.55 * pt, layer=layer)
    if ends:
        for p in (pts[0], pts[-1]):
            c.circle(p, 0.275 * thick, color=None, fill=tint(inside, 0.35), layer=layer)


def bead(c, p, r=0.12, layer=MAIN):
    """A ball or the end of a rod, seen from far."""
    c.circle(p, r, color=HEAD, width=max(0.8, 7 * r), fill=tint(OIL, 0.35), layer=layer)


def icon(c, what, x, y, s=1.0, frame=True):
    """A small picture of a state in the square with the middle (x, y) and the side s: liquid, rods, sheets, crystals or mixed."""
    h = s / 2
    if frame:
        rect(c, x - h, y - h, x + h, y + h, GREY, 0.8, tint(WATER, 0.86) if what != "crystals" else tint(GREY, 0.88), MAIN)
    if what == "liquid":
        for u, v in ((-0.27, 0.24), (0.24, 0.3), (0.02, -0.04), (-0.3, -0.27), (0.29, -0.25)):
            bead(c, (x + u * s, y + v * s), 0.085 * s)
    elif what == "rods":
        for j in range(4):
            for i in range(4 if j % 2 else 3):
                bead(c, (x + s * 0.235 * (i - (1.5 if j % 2 else 1)), y + s * 0.2035 * (j - 1.5)), 0.088 * s)
    elif what == "sheets":
        for j in range(4):
            v = y + s * 0.23 * (j - 1.5)
            c.path([(x - 0.46 * s, v), (x + 0.46 * s, v)], color=HEAD, width=28.35 * 0.13 * s)
            c.path([(x - 0.46 * s, v), (x + 0.46 * s, v)], color=tint(OIL, 0.35), width=28.35 * 0.075 * s)
    elif what == "crystals":
        for j in range(4):
            for i in range(4):
                u, v = x + s * 0.22 * (i - 1.5), y + s * 0.22 * (j - 1.5)
                rect(c, u - 0.08 * s, v - 0.08 * s, u + 0.08 * s, v + 0.08 * s, "ink", 0.6, tint(GREY, 0.4))
    elif what == "mixed":
        for j in range(3):
            for i in range(2):
                u, v = x + s * (0.12 + 0.2 * i), y + s * 0.2 * (j - 1.6)
                rect(c, u - 0.08 * s, v - 0.08 * s, u + 0.08 * s, v + 0.08 * s, "ink", 0.6, tint(GREY, 0.4))
        for u, v in ((-0.3, 0.27), (-0.3, -0.1), (0.05, 0.33)):
            bead(c, (x + u * s, y + v * s), 0.08 * s)
    else:
        raise ValueError(what)


def ring(c, p, r, n, tall=0.5, size=0.1, start=0.0, bend=18.0, width=0.8, inner=None):
    """A closed bag cut open: an outer layer of n molecules with the heads at r, and an inner one with fewer, tail to tail."""
    q = r - 2 * (tall + 0.9 * size) - 0.05
    m = inner or max(5, round(n * q / r))
    for k in range(n):
        a = start + 360 * k / n
        soap(c, polar(p, a, r), a + 180, -1, tall, size, bend=bend_of(k, bend), width=width)
    for k in range(m):
        a = start + 360 * (k + 0.5) / m
        soap(c, polar(p, a, q), a, -1, tall, size, bend=bend_of(k, bend), width=width)
    return q


__all__ = ["BACK", "EDGE", "FILL", "FOUR", "FULL", "GLASS", "GRAIN", "GREY", "HEAD", "KBEND", "KT", "L", "LABEL", "LAND", "LINE", "MAIN", "MAPS", "MARK", "METAL", "OIL",
           "OILEDGE", "R1", "REPEL", "RIGHT", "SEAT", "STRUT", "TAIL", "THREE", "V", "WATER", "WRONG", "ball", "bead", "bend_of", "bilayer", "capsule", "chain", "cone",
           "cross", "curve", "cut", "dot", "figure", "filled", "head", "hook", "icon", "kind", "lands", "layers", "length", "mark", "math", "packing", "page",
           "panel", "plot", "polar", "poly", "pool", "random", "rect", "ring", "runs", "says", "shape", "sign", "smooth", "soap", "state_at", "table", "tail", "tint",
           "turn", "volume", "way", "words", "worm"]
