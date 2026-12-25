"""Shared by the figures of T1, Chapter 10: the axes of a graph, curves and the area between them, a tank with its water, a tap,
a stirrer, and the colours of the chapter: what goes in is blue-grey and solid, what goes out is ochre and dashed, the content is
blue. All in centimetres."""

import math

from _t1 import BACK, ENERGY, FILL, GONE, GREY, LINE, MAIN, MARK, MASS, ROUND, WATER, arrow, dotted_box, page, tint, words

from chb.figlib import FULL, figure

IN, OUT = MASS, GONE                          # the two flows of a graph: in solid, out dashed
PALE = tint(WATER, 0.72)
METAL = "#9AA3AF"
SALT = "#9D174D"                              # salt, or a dye: the thing that is counted


def rect(c, x0, y0, x1, y1, colour="ink", width=1.0, fill=None, layer=MAIN, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, layer=layer, dash=dash)


def plot(c, box, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=False, tick=str, ytick=str, drop=0.78, log=False):
    """The axes of a graph in the box (x0, y0, x1, y1). xs and ys are the ranges. Gives the function from numbers to the page."""
    x0, y0, x1, y1 = box
    up = math.log10 if log else float

    def at(u, v):
        return x0 + (x1 - x0) * (u - xs[0]) / (xs[1] - xs[0]), y0 + (y1 - y0) * (up(v) - up(ys[0])) / (up(ys[1]) - up(ys[0]))

    for v in yticks:
        p = at(xs[0], v)
        if grid and p[1] > y0 + 0.01:
            c.segment(p, (x1, p[1]), color="light", width=0.6, layer=BACK)
        c.segment((x0 - 0.08, p[1]), (x0, p[1]), width=0.8)
        words(c, x0 - 0.1, p[1], ytick(v), pos="left", gap=1.5)
    for u in xticks:
        p = at(u, ys[0])
        if grid and p[0] > x0 + 0.01:
            c.segment(p, (p[0], y1), color="light", width=0.6, layer=BACK)
        c.segment((p[0], y0 - 0.08), (p[0], y0), width=0.8)
        words(c, p[0], y0 - 0.32, tick(u))
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - drop, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.25, y1 + 0.55, ylabel, pos="right", colour="mutedtext")
    return at


def curve(c, at, f, u0, u1, colour="ink", width=1.6, dash="solid", n=80, layer=MAIN):
    """The curve of f from u0 to u1."""
    c.path([at(u0 + (u1 - u0) * i / n, f(u0 + (u1 - u0) * i / n)) for i in range(n + 1)], color=colour, width=width, dash=dash, layer=layer)


def poly(c, at, pts, colour="ink", width=1.6, dash="solid", layer=MAIN):
    """A line through points that are given in numbers."""
    c.path([at(*p) for p in pts], color=colour, width=width, dash=dash, layer=layer)


def between(c, at, f, g, u0, u1, colour, share=0.72, n=60):
    """The area between two curves."""
    us = [u0 + (u1 - u0) * i / n for i in range(n + 1)]
    c.path([at(u, f(u)) for u in us] + [at(u, g(u)) for u in reversed(us)], closed=True, color=None, fill=tint(colour, share), layer=BACK)


def dot(c, p, colour="ink", r=0.09, fill=None):
    c.circle(p, r, color=colour, width=1.0, fill=fill or colour, layer=MARK)


def panel(c, x0, y0, x1, y1, title=None, colour=GREY, share=0.94):
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=0.9, fill=tint(colour, share), layer=BACK)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.32, title)


def cross(c, x0, y0, x1, y1, width=1.8):
    """The mark of a wrong idea: two grey strokes."""
    c.segment((x0, y0), (x1, y1), color=GREY, width=width, layer=MARK)
    c.segment((x0, y1), (x1, y0), color=GREY, width=width, layer=MARK)


def tank(c, x0, y0, x1, y1, level, fill=PALE, width=1.2, colour="ink"):
    """An open tank with its walls from (x0, y0) to (x1, y1). level is the height of the water above the floor, in centimetres."""
    if level > 0:
        rect(c, x0, y0, x1, y0 + level, colour=None, fill=fill, layer=FILL)
        c.segment((x0, y0 + level), (x1, y0 + level), color=WATER, width=1.0)
    c.path([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], width=width, color=colour)


def tap(c, x, y, s=0.4, side=-1):
    """A tap whose mouth is at (x, y). Its pipe comes from the left when side is -1, and from the right when it is 1."""
    d = side * s
    c.path([(x + 3.0 * d, y + 1.35 * s), (x + 0.3 * d, y + 1.35 * s), (x - 0.4 * d, y + 0.75 * s), (x - 0.4 * d, y), (x + 0.4 * d, y),
            (x + 0.4 * d, y + 0.6 * s), (x + 3.0 * d, y + 0.6 * s)], width=1.0, fill=tint(METAL, 0.45), closed=True)
    c.segment((x + 1.3 * d, y + 1.35 * s), (x + 1.3 * d, y + 1.8 * s), width=1.4)
    c.segment((x + 0.7 * d, y + 1.8 * s), (x + 1.9 * d, y + 1.8 * s), width=2.0)


def stream(c, x, y0, y1, w=0.12):
    """Water that falls from y1 down to y0."""
    rect(c, x - w / 2, y0, x + w / 2, y1, colour=None, fill=tint(WATER, 0.35))


def stirrer(c, x, y, top, r=0.45):
    """A stirrer whose blade is at (x, y) and whose shaft goes up to top."""
    c.segment((x, y), (x, top), width=1.2, layer=MARK)
    for d in (-1, 1):
        c.path([(x, y), (x + d * r, y + 0.13), (x + d * r, y - 0.13)], closed=True, width=1.0, fill=tint(METAL, 0.3), layer=MARK)


def dial(c, x, y, share, r=1.1, colour="ink"):
    """A round gauge with its pointer. share goes from 0 to 1."""
    c.circle((x, y), r, width=1.3, fill="white")
    for k in range(11):
        a = math.radians(225 - 27 * k)
        a0 = 0.8 if k % 5 == 0 else 0.88
        c.segment((x + a0 * r * math.cos(a), y + a0 * r * math.sin(a)), (x + 0.94 * r * math.cos(a), y + 0.94 * r * math.sin(a)), width=0.9)
    a = math.radians(225 - 270 * share)
    c.segment((x - 0.15 * r * math.cos(a), y - 0.15 * r * math.sin(a)), (x + 0.72 * r * math.cos(a), y + 0.72 * r * math.sin(a)), color=colour, width=2.0, layer=MARK)
    c.circle((x, y), 0.08, width=1.0, fill="ink", layer=MARK)


def spread(x0, y0, x1, y1, n, seed=1):
    """n places that fill a box evenly and still look like chance."""
    a, b = 0.7548776662466927, 0.5698402909980532
    return [(x0 + (x1 - x0) * ((0.5 + a * (k + seed)) % 1), y0 + (y1 - y0) * ((0.5 + b * (k + seed)) % 1)) for k in range(n)]


def grains(c, box, n, colour=SALT, r=0.055, seed=1):
    """Dots that stand for salt or dye in a box of water."""
    for p in spread(*box, n, seed):
        c.circle(p, r, color=colour, width=0.6, fill=colour)


__all__ = ["BACK", "ENERGY", "FILL", "FULL", "GONE", "GREY", "IN", "LINE", "MAIN", "MARK", "MASS", "METAL", "OUT", "PALE", "ROUND", "SALT", "WATER",
           "arrow", "between", "cross", "curve", "dial", "dot", "dotted_box", "figure", "grains", "math", "page", "panel", "plot", "poly", "rect",
           "spread", "stirrer", "stream", "tank", "tap", "tint", "words"]
