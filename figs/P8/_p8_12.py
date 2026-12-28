"""The chains, films, bubbles and numbers of the figures of P8, Chapters 12 and 13.

A coat of chains is green, water is blue, oil is yellow, the head of a soap is red, soot is dark. Lengths of a drawing are in
centimetres of the page, gaps in nm, energies in units of kT at 25 °C, pressures in Pa. Each number of the chapter that a figure
shows is computed here or in the figure, and an `assert` compares it with the text.
"""

import math
import random

from _p8 import OIL, OILEDGE, smooth
from _p8_11 import (BACK, EPS, FILL, GRAIN, KT, LABEL, MAIN, MARK, MUD, NA, STRUT, WATER, E, Paper, arrow, cross, debye, dot, grain, hook, page, pull, push, rows,
                    says, seen, tint, vessel, words)
from _p8_ball import bend_of, head, polar, soap, sodium

from chb.figlib import figure

COAT, SOOT, RED, EDGE, GREY = "#15803D", "#374151", "#B91C1C", "#174F86", "#6B7280"
BLUE, ORANGE, HEAD = "#1D4ED8", "#C2410C", "#BE123C"
FULL = 5.3
WIDTH = 2.54 * FULL


# ------------------------------------------------------------------------------------------------------ the numbers
def coat_push(h, r=100.0, thick=10.0, share=0.1, chi=0.45):
    """The energy of two coats in kT, for the gap h, the radius and the coat in nm."""
    return 4 * math.pi * r * share ** 2 / 0.030 * (0.5 - chi) * max(0.0, thick - h / 2) ** 2


assert [round(coat_push(h)) for h in (19, 18, 15)] == [5, 21, 131]


# ------------------------------------------------------------------------------------------------------ chains
def strand(p, angle, length, rnd, wander=38.0, steps=9, home=0.18):
    """A loose chain from p that starts in the direction `angle` and wanders by chance."""
    pts, a, q = [p], angle, p
    for _ in range(steps):
        a += rnd.gauss(0, wander) - home * (a - angle)
        q = polar(q, a, length / steps)
        pts.append(q)
    return smooth(pts, 6)


def hairs(c, x, y, r, n, length, seed=1, colour=COAT, width=1.1, wander=38.0, only=None, start=0.0, layer=MAIN):
    """n chains that stand on a grain at (x, y). only=(a, b) keeps those between two angles."""
    rnd = random.Random(seed)
    for k in range(n):
        a = start + 360 * k / n
        way = strand(polar((x, y), a, r), a, length * rnd.uniform(0.85, 1.15), rnd, wander)
        if only is None or only[0] <= (a - only[0]) % 360 + only[0] <= only[1]:
            c.path(way, color=colour, width=width, layer=layer)


def coil(c, x, y, r, seed=1, colour=COAT, width=1.0, rim=True, n=26, light=0.85, layer=MAIN):
    """A free coil: one chain that wanders about in a ball of the radius r."""
    rnd = random.Random(seed)
    if rim:
        c.circle((x, y), r, color=None, fill=tint(colour, light), layer=FILL)
    pts, q, a = [], (0.0, 0.0), rnd.uniform(0, 360)
    while len(pts) < n:
        a += rnd.gauss(0, 60)
        t = polar(q, a, 0.42 * r)
        if math.hypot(*t) > 0.9 * r:
            a += 95
            continue
        q = t
        pts.append((x + q[0], y + q[1]))
    c.path(smooth(pts, 5), color=colour, width=width, layer=layer)


def soot(c, x, y, r=0.2, colour=SOOT, light=0.3, **kw):
    grain(c, x, y, r, colour, light, 0.7, **kw)


# ------------------------------------------------------------------------------------------------------ foam
def clip(poly, nx, ny, d):
    """The part of a convex polygon on which nx x + ny y <= d."""
    out = []
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1], strict=True):
        a, b = nx * x0 + ny * y0 - d, nx * x1 + ny * y1 - d
        if a <= 0:
            out.append((x0, y0))
        if (a < 0 < b) or (b < 0 < a):
            t = a / (a - b)
            out.append((x0 + t * (x1 - x0), y0 + t * (y1 - y0)))
    return out


def centre(poly):
    s = x = y = 0.0
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1], strict=True):
        w = x0 * y1 - x1 * y0
        s, x, y = s + w, x + (x0 + x1) * w, y + (y0 + y1) * w
    return x / (3 * s), y / (3 * s), s / 2


def cells(sites, box, relax=0, weights=None):
    """The rooms round the sites in the box (x0, y0, x1, y1). With weights the rooms get different sizes (power diagram)."""
    x0, y0, x1, y1 = box
    for step in range(relax + 1):
        out = []
        for i, (x, y) in enumerate(sites):
            p = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
            for j, (u, v) in enumerate(sites):
                if j == i or not p:
                    continue
                w = (weights[i] - weights[j]) if weights else 0.0
                p = clip(p, u - x, v - y, (u * u + v * v - x * x - y * y + w) / 2)
            out.append(p)
        if step < relax:
            sites = [centre(p)[:2] if len(p) > 2 else s for p, s in zip(out, sites, strict=True)]
    return [p for p in out if len(p) > 2 and centre(p)[2] > 1e-6]


def inset(poly, d):
    """A convex polygon (against the clock) with each side moved inwards by d."""
    out = poly
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1], strict=True):
        s = math.hypot(x1 - x0, y1 - y0)
        if s < 1e-9 or len(out) < 3:
            continue
        nx, ny = (y1 - y0) / s, -(x1 - x0) / s
        out = clip(out, nx, ny, nx * x0 + ny * y0 - d)
    return out if len(out) > 2 and centre(out)[2] > 1e-6 else []


def rounded(poly, r, n=8):
    """The outline of all points that are nearer than r to a convex polygon."""
    m = len(poly)
    pts = [poly[k] for k in range(m) if math.dist(poly[k], poly[k - 1]) > 1e-6]
    m = len(pts)
    out = []
    for k in range(m):
        a, b, d = pts[k - 1], pts[k], pts[(k + 1) % m]
        t0 = math.atan2(-(b[0] - a[0]), b[1] - a[1])
        t1 = math.atan2(-(d[0] - b[0]), d[1] - b[1])
        while t1 < t0:
            t1 += 2 * math.pi
        out += [(b[0] + r * math.cos(t0 + (t1 - t0) * i / n), b[1] + r * math.sin(t0 + (t1 - t0) * i / n)) for i in range(n + 1)]
    return out


def bubble(poly, wall=0.02, corner=0.08):
    """The gas of one bubble in its room: half a wall of water on each side, and round corners."""
    while corner > 0.004:
        p = inset(poly, wall + corner)
        if p:
            return rounded(p, corner)
        corner *= 0.93
    return []


def scatter(rnd, n, box, apart, tries=4000):
    """Up to n places in the box that stay apart."""
    x0, y0, x1, y1 = box
    out = []
    for _ in range(tries):
        p = (rnd.uniform(x0, x1), rnd.uniform(y0, y1))
        if all(math.dist(p, q) >= apart for q in out):
            out.append(p)
            if len(out) == n:
                break
    return out


def foam(c, box, sites, wall=0.02, corner=0.08, relax=3, weights=None, skin=EDGE, ground=0.35, width=0.5, keep=None, cut=()):
    """A foam in a box: pale gas, blue water between. wall and corner are numbers or functions of the height. keep(x, y) says
    which bubbles are still there. cut holds lines (nx, ny, d) that no bubble crosses. Gives their rooms."""
    rooms = [p for p in cells(sites, box, relax, weights) if keep is None or keep(*centre(p)[:2])]
    for line in cut:
        rooms = [q for q in (clip(p, *line) for p in rooms) if len(q) > 2 and centre(q)[2] > 0.01]
    for p in rooms:
        c.path(p, closed=True, color=tint(WATER, ground), width=0.6, fill=tint(WATER, ground), layer=BACK)
    for p in rooms:
        h = centre(p)[1]
        q = bubble(p, wall(h) if callable(wall) else wall, corner(h) if callable(corner) else corner)
        if q:
            c.path(q, closed=True, color=skin, width=width, fill="#F4F9FD", layer=FILL)
    return rooms


def tumbler(c, x, y, w, h, colour="#57606B", width=1.6):
    """An open glass with its floor from x to x + w at the height y."""
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], color=colour, width=width, layer=MARK)


# ------------------------------------------------------------------------------------------------------ films with soap
def film(c, x0, x1, top, low, n, length=0.6, r=0.11, light=0.72, upright=False, edges=True, width=0.9):
    """A piece of a soap film: water between the heights low(x) and top(x), with a layer of n soaps on each face, tails in the air (n: a number or a list of places).
    With upright=True x runs along the page's height and the heights go to the right."""
    f = top if callable(top) else (lambda x: top)
    g = low if callable(low) else (lambda x: low)

    def at(u, v):
        return (v, u) if upright else (u, v)

    us = [x0 + (x1 - x0) * k / 60 for k in range(61)]
    c.path([at(u, f(u)) for u in us] + [at(u, g(u)) for u in reversed(us)], closed=True, color=None, fill=tint(WATER, light), layer=BACK)
    places = [x0 + (x1 - x0) * (k + 0.5) / n for k in range(n)] if isinstance(n, int) else n
    for k, u in enumerate(places):
        for s, w in ((1, f), (-1, g)):
            d = (w(u + 1e-3) - w(u - 1e-3)) / 2e-3
            a = math.degrees(math.atan2(s, -s * d))
            if upright:
                a = 90 - a
            soap(c, at(u, w(u) - s * 0.35 * r), a, -1, length, r, bend=bend_of(k + (s > 0), 26), swing=0.035, width=width)


__all__ = ["BACK", "BLUE", "COAT", "E", "EDGE", "EPS", "FILL", "FULL", "GRAIN", "GREY", "HEAD", "KT", "LABEL", "MAIN", "MARK", "MUD", "NA", "OIL", "OILEDGE", "ORANGE", "Paper", "RED", "SOOT",
           "STRUT", "WATER", "WIDTH", "arrow", "bend_of", "bubble", "cells", "centre", "clip", "coat_push", "coil", "cross", "debye", "dot", "figure", "film", "foam", "grain",
           "hairs", "head", "hook", "inset", "math", "page", "polar", "pull", "push", "random", "rounded", "rows", "says", "scatter", "seen", "smooth", "soap", "sodium", "soot", "strand",
           "tint", "tumbler", "vessel", "words"]
