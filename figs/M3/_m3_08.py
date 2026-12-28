"""Shared by the figures of M3, Chapter 8: the two directions, blocks with one direction, loops, the order in the model, and the field round a piece.

Up is blue and down is brown, and every block has an arrow too, so nobody needs the colours. A loop is J = Js tanh((H +- Hc) / w), as in data/M3/loops-model.
"""

import csv
import math
from pathlib import Path

from _m3 import CERAMIC, GREY, LINE, METAL, PULL, words

from chb.figlib import FILL, MAIN, MARK, tint

UP, DOWN = PULL, CERAMIC
MU0 = 1.25663706e-6                                      # T m/A
KB = 1.380649e-23
NEO, IRON, FERRITE, COBALT = "#7C3AED", METAL, "#7C4A21", "#0E7490"         # the four rivals
RIVALS = {"iron": (2.15, 0.16), "ferrite": (0.47, 175.0), "SmCo5": (1.07, 2000.0), "Nd2Fe14B": (1.61, 960.0)}      # saturation in T, coercivity in kA/m
CURIE = {"iron": 1043.0, "SmCo5": 1020.0, "ferrite": 742.0, "nickel": 631.0, "Nd2Fe14B": 585.0}      # K


def limit(b):
    """The largest energy product of a remanence, kJ/m3."""
    return b * b / 4 / MU0 / 1e3


def order(t):
    """The share of order in the model, at the share t of the Curie temperature."""
    if t >= 1:
        return 0.0
    if t <= 0:
        return 1.0
    a, b = 1e-12, 1.0
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if math.tanh(m / t) > m else (a, m)
    return (a + b) / 2


def moment(c, x, y, angle=90.0, length=0.6, colour=UP, width=2.0, layer=MARK):
    """An arrow with its middle at (x, y). 90 degrees is up."""
    u, v = length / 2 * math.cos(math.radians(angle)), length / 2 * math.sin(math.radians(angle))
    c.path([(x - u, y - v), (x + u, y + v)], arrow="->", color=colour, width=width, layer=layer)


def slabs(c, x0, y0, y1, widths, first=1, length=0.9, arrows=True, edge=LINE, every=99.0):
    """A piece cut into upright blocks, up and down in turn. widths in centimetres. Gives the places of the walls."""
    x, s, out = x0, first, []
    for w in widths:
        colour = UP if s > 0 else DOWN
        c.path([(x, y0), (x + w, y0), (x + w, y1), (x, y1)], closed=True, color=None, width=0, fill=tint(colour, 0.78), layer=FILL)
        if arrows and w > 0.2:
            n = max(1, round(w / every))
            for k in range(n):
                moment(c, x + w * (k + 0.5) / n, (y0 + y1) / 2, 90 if s > 0 else -90, min(length, 0.8 * (y1 - y0)), colour, 2.0)
        x, s = x + w, -s
        out.append(x)
    for v in out[:-1]:
        c.segment((v, y0), (v, y1), color=edge, width=1.1)
    c.path([(x0, y0), (x, y0), (x, y1), (x0, y1)], closed=True, color=edge, width=1.4, layer=MAIN)
    return out[:-1]


def loop(name):
    """The points of a loop of the data set: fields, way down, way up."""
    with open(Path(__file__).parents[2] / "data/M3/loops-model/extract/loops.csv", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["loop"] == name]
    return [float(r["field_A_m"]) for r in rows], [float(r["down_T"]) for r in rows], [float(r["up_T"]) for r in rows]


def ways(js, hc, w, end, n=120):
    """The two ways of a loop as lists of pairs, from -end to end."""
    hs = [-end + 2 * end * i / n for i in range(n + 1)]
    return [(h, js * math.tanh((h + hc) / w)) for h in hs], [(h, js * math.tanh((h - hc) / w)) for h in hs]


def draw_loop(c, at, down, up, colour=NEO, share=0.86, width=2.0, fill=True):
    if fill:
        c.path([at(*p) for p in down + up[::-1]], closed=True, color=None, width=0, fill=tint(colour, share), layer=FILL)
    c.path([at(*p) for p in down], color=colour, width=width)
    c.path([at(*p) for p in up], color=colour, width=width)


def axes(c, box, xs, ys, xword="", yword="", ticks=(), yticks=(), tick=str, ytick=str, drop=0.72):
    """A cross of two axes through zero, with the words of the scale at the edge of the box."""
    x0, y0, x1, y1 = box

    def at(u, v):
        return x0 + (x1 - x0) * (u - xs[0]) / (xs[1] - xs[0]), y0 + (y1 - y0) * (v - ys[0]) / (ys[1] - ys[0])

    c.segment(at(xs[0], 0), at(xs[1], 0), color=GREY, width=0.9)
    c.segment(at(0, ys[0]), at(0, ys[1]), color=GREY, width=0.9)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=GREY, width=0.8)
    for u in ticks:
        p = at(u, ys[0])
        c.segment(p, (p[0], p[1] - 0.08), width=0.8)
        words(c, p[0], y0 - 0.32, tick(u))
    for v in yticks:
        p = at(xs[0], v)
        c.segment(p, (p[0] - 0.08, p[1]), width=0.8)
        words(c, x0 - 0.1, p[1], ytick(v), pos="left", gap=1.5)
    if xword:
        words(c, (x0 + x1) / 2, y0 - drop, xword, colour="mutedtext")
    if yword:
        words(c, x0, y1 + 0.3, yword, pos="right", colour="mutedtext", gap=0)
    return at


def pull(x, y, strips):
    """The field of flat strips of surplus: (x0, x1, y, sign) each. Two dimensions, computed exactly."""
    hx = hy = 0.0
    for a, b, h, s in strips:
        hx += s * 0.5 * math.log(((x - a) ** 2 + (y - h) ** 2 + 1e-9) / ((x - b) ** 2 + (y - h) ** 2 + 1e-9))
        hy += s * (math.atan2(x - a, y - h) - math.atan2(x - b, y - h)) if y > h else -s * (math.atan2(x - a, h - y) - math.atan2(x - b, h - y))
    return hx, hy


def follow(x, y, strips, box, inside, step=0.02, most=4000):
    """A line of the field from a place just outside the piece until it enters the piece again or leaves the box."""
    pts = [(x, y)]
    for _ in range(most):
        u, v = pull(x, y, strips)
        d = math.hypot(u, v)
        u, v = pull(x + step / 2 * u / d, y + step / 2 * v / d, strips)
        d = math.hypot(u, v)
        x, y = x + step * u / d, y + step * v / d
        pts.append((x, y))
        if inside(x, y) or not (box[0] < x < box[2] and box[1] < y < box[3]):
            break
    return pts


def round_field(c, x0, y0, y1, widths, box, gap, first=1, colour=GREY, width=0.9):
    """The lines of the field round a piece with upright blocks. A line starts every gap centimetres on each end that points out."""
    ends, x, s = [], x0, first
    for w in widths:
        ends += [(x, x + w, y1, s), (x, x + w, y0, -s)]
        x, s = x + w, -s
    right = x
    for a, b, h, s in ends:
        if s < 0:
            continue
        n = max(1, round((b - a) / gap))
        for k in range(n):
            p = (a + (b - a) * (k + 0.5) / n, h + (0.03 if h == y1 else -0.03))
            pts = follow(*p, ends, box, lambda u, v: x0 <= u <= right and y0 <= v <= y1)
            c.path(pts[::4] + pts[-1:], color=colour, width=width)
            if len(pts) > 30:
                m = len(pts) // 2 if x0 < pts[-1][0] < right else min(60, len(pts) // 2)
                (u0, v0), (u1, v1) = pts[m - 3], pts[m + 3]
                c.path([(u0, v0), (u1, v1)], arrow="->", color=colour, width=width)
