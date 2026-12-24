"""Shared by the figures of T1, Chapter 8: axes, the kettle, the thermometer, the valve, the pump, the pan with its jacket, and
the two labels of a stream (kilograms in blue-grey, kilojoules in red). All in centimetres."""

import math
import random

from _t1 import BACK, ENERGY, FILL, GREY, MAIN, MARK, MASS, WATER, tint, words

from chb.figlib import particles as pt

METAL = "#9AA3AF"
HOT, COLD = "#C2255C", WATER                  # a warm stream and a cold one
ICE = "#0E7490"
PALE = tint(WATER, 0.72)


def rect(c, x0, y0, x1, y1, colour="ink", width=1.0, fill=None, layer=MAIN, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, layer=layer, dash=dash)


def plot(c, box, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=False, tick=str, ytick=str, drop=0.78):
    """The axes of a graph in the box (x0, y0, x1, y1). xs and ys are the ranges. Gives the function from numbers to the page."""
    x0, y0, x1, y1 = box

    def at(u, v):
        return x0 + (x1 - x0) * (u - xs[0]) / (xs[1] - xs[0]), y0 + (y1 - y0) * (v - ys[0]) / (ys[1] - ys[0])

    for v in yticks:
        p = at(xs[0], v)
        if grid:
            c.segment(p, (x1, p[1]), color="light", width=0.6, layer=BACK)
        c.segment((x0 - 0.08, p[1]), (x0, p[1]), width=0.8)
        words(c, x0 - 0.1, p[1], ytick(v), pos="left", gap=1.5)
    for u in xticks:
        p = at(u, ys[0])
        c.segment((p[0], y0 - 0.08), (p[0], y0), width=0.8)
        words(c, p[0], y0 - 0.32, tick(u))
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - drop, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.25, y1 + 0.55, ylabel, pos="right", colour="mutedtext")
    return at


def dot(c, p, colour="ink", r=0.09, fill=None):
    c.circle(p, r, color=colour, width=1.0, fill=fill or colour, layer=MARK)


def two(c, x, y, mass, energy, pos="center", line=0.4):
    """The two labels of a stream: kilograms above, kilojoules below."""
    words(c, x, y + line / 2, mass, pos=pos, colour=MASS)
    words(c, x, y - line / 2, energy, pos=pos, colour=ENERGY)


def panel(c, x0, y0, x1, y1, title=None, colour=GREY, share=0.94):
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=0.9, fill=tint(colour, share), layer=BACK)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.32, title)


def cross(c, x0, y0, x1, y1, width=1.8):
    """The mark of a wrong idea: two grey strokes."""
    c.segment((x0, y0), (x1, y1), color=GREY, width=width, layer=MARK)
    c.segment((x0, y1), (x1, y0), color=GREY, width=width, layer=MARK)


def kettle(c, x, y, s=1.0, level=0.6, inside=False):
    """A kettle of about 1.9 s by 2.1 s with the lower left corner of its body at (x, y). inside shows the water in it."""
    w, h = 1.35 * s, 1.55 * s
    k = 0.12 * s
    body = [(x, y), (x + w, y), (x + w - k, y + h), (x + k, y + h)]
    c.path(body, closed=True, width=1.1, fill="white" if inside else tint(METAL, 0.45))
    if inside and level:
        a, top = k * level, y + h * level
        c.path([(x + 0.03, y + 0.03), (x + w - 0.03, y + 0.03), (x + w - a - 0.02, top), (x + a + 0.02, top)], closed=True, color=None, fill=PALE, layer=MAIN)
        c.segment((x + a, top), (x + w - a, top), color=WATER, width=1.0)
    c.path([(x + 0.04 * s, y + 0.62 * h), (x - 0.42 * s, y + 0.93 * h), (x - 0.3 * s, y + 0.99 * h), (x + k, y + 0.86 * h)], width=1.1,
           closed=True, fill="white" if inside else tint(METAL, 0.45))
    c.path([(x + w - k, y + 0.93 * h), (x + w + 0.42 * s, y + 0.93 * h), (x + w + 0.42 * s, y + 0.2 * h), (x + w - 0.03 * s, y + 0.2 * h)], width=1.6)
    c.path([(x + k + 0.05 * s, y + h), (x + k + 0.2 * s, y + 1.1 * h), (x + w - k - 0.2 * s, y + 1.1 * h), (x + w - k - 0.05 * s, y + h)], width=1.1,
           closed=True, fill=tint(METAL, 0.3))
    c.circle((x + w / 2, y + 1.15 * h), 0.07 * s, width=1.0, fill=tint(METAL, 0.3))


def cable(c, p, q, bend=0.35):
    """A cable from the wall at p to a thing at q, with a plug at p."""
    pts = [(p[0] + (q[0] - p[0]) * i / 30, p[1] + (q[1] - p[1]) * i / 30 - bend * math.sin(math.pi * i / 30)) for i in range(31)]
    c.path(pts, width=1.6, color="ink")
    c.path([(p[0] - 0.16, p[1] - 0.13), (p[0] + 0.1, p[1] - 0.13), (p[0] + 0.1, p[1] + 0.13), (p[0] - 0.16, p[1] + 0.13)], closed=True, width=1.0,
           fill=tint(GREY, 0.4))
    for d in (-0.07, 0.07):
        c.segment((p[0] - 0.34, p[1] + d), (p[0] - 0.16, p[1] + d), width=1.2)


def steam(c, x, y, h=0.9, n=3, gap=0.3, colour=GREY):
    """Wisps of steam that rise from (x, y)."""
    for k in range(n):
        x0 = x + gap * (k - (n - 1) / 2)
        c.path([(x0 + 0.08 * math.sin(2 * math.pi * i / 16), y + h * i / 24) for i in range(25)], color=colour, width=1.0)


def flame(c, x, y, s=0.5):
    """A flame on the point (x, y)."""
    def shape(k, colour, share):
        pts = [(x + k * u, y + k * v) for u, v in ((0, 0), (-0.38, 0.22), (-0.36, 0.6), (-0.12, 0.85), (-0.02, 1.3), (0.2, 0.95), (0.38, 0.6), (0.34, 0.2))]
        c.path(pts, closed=True, color=colour, width=0.8, fill=tint(colour, share))
    shape(s, "#D9480F", 0.35)
    shape(0.55 * s, "#F59F00", 0.3)


def thermometer(c, x, y, h=2.0, share=0.5, r=0.13):
    """An upright thermometer with the middle of its bulb at (x, y)."""
    c.path([(x - 0.07, y), (x - 0.07, y + h), (x + 0.07, y + h), (x + 0.07, y)], closed=True, width=0.9, fill="white")
    c.circle((x, y), r, width=0.9, fill=ENERGY)
    c.segment((x, y), (x, y + 0.15 + share * (h - 0.2)), color=ENERGY, width=2.2)


def crowd(c, x0, y0, x1, y1, across, up, r=0.16, seed=3, what="H2O"):
    """Molecules of a liquid that lie close together, in rows that are a little out of order."""
    luck = random.Random(seed)
    a, b = (x1 - x0) / across, (y1 - y0) / up
    for i in range(up):
        for k in range(across - (i % 2)):
            p = (x0 + a * (k + 0.5 + 0.5 * (i % 2)) + luck.uniform(-0.04, 0.04), y0 + b * (i + 0.5) + luck.uniform(-0.04, 0.04))
            pt.molecule(c, p, what, r=r, turn=luck.uniform(0, 360))


def valve(c, x, y, s=0.32, stem=True):
    """The sign of a valve: two triangles that touch."""
    c.path([(x - s, y - 0.62 * s), (x - s, y + 0.62 * s), (x, y)], closed=True, width=1.2, fill="white", layer=MARK)
    c.path([(x + s, y - 0.62 * s), (x + s, y + 0.62 * s), (x, y)], closed=True, width=1.2, fill="white", layer=MARK)
    if stem:
        c.segment((x, y), (x, y + 0.9 * s), width=1.2, layer=MARK)
        c.segment((x - 0.5 * s, y + 0.9 * s), (x + 0.5 * s, y + 0.9 * s), width=1.6, layer=MARK)


def pump(c, x, y, r=0.42, colour=MASS):
    """The sign of a pump: a circle with a triangle that points to the right."""
    c.circle((x, y), r, width=1.2, fill=tint(colour, 0.8), layer=MARK)
    c.path([(x - 0.5 * r, y + 0.866 * r), (x + r, y), (x - 0.5 * r, y - 0.866 * r)], width=1.2, layer=MARK)


def motor(c, x, y, r=0.38):
    c.circle((x, y), r, width=1.2, fill=tint(ENERGY, 0.85), layer=MARK)
    c.text((x, y), "M", pos="center")


def pan(c, x, y, w=2.0, h=2.0, level=0.55, liquid="#9D174D", closed=True, jacket=True):
    """A pan for boiling with the lower left corner of its jacket at (x, y): a vessel with liquid, a jacket below for the steam, and
    a round lid when it is closed. Gives the points where streams meet it: top, left, right, jacket, drain."""
    j = 0.42 if jacket else 0.0
    x0, x1, y0, y1 = x, x + w, y + j, y + h
    if jacket:
        c.path([(x0, y + 0.53 * h), (x0, y), (x1, y), (x1, y + 0.53 * h)], width=1.1, fill=tint(ENERGY, 0.86))
    a = 0.18 if jacket else 0.0
    wall = [(x0 + a, y1), (x0 + a, y0), (x1 - a, y0), (x1 - a, y1)]
    c.path(wall, color=None, fill="white")
    top = y0 + level * (y1 - y0)
    c.path([(x0 + a, y0), (x1 - a, y0), (x1 - a, top), (x0 + a, top)], closed=True, color=None, fill=tint(liquid, 0.72))
    c.segment((x0 + a, top), (x1 - a, top), color=liquid, width=1.0)
    c.path(wall, width=1.2)
    m = (x0 + x1) / 2
    if closed:
        n = 20
        arc = [(m + (w / 2 - a) * math.cos(math.pi * k / n), y1 + 0.32 * math.sin(math.pi * k / n)) for k in range(n + 1)]
        c.path(arc, width=1.2, fill="white")
        c.path([(m - 0.14, y1 + 0.32), (m - 0.14, y1 + 0.55)], width=1.1)
        c.path([(m + 0.14, y1 + 0.32), (m + 0.14, y1 + 0.55)], width=1.1)
    for k, r in enumerate((0.05, 0.07, 0.045, 0.06, 0.05)):
        c.circle((x0 + a + (w - 2 * a) * (0.15 + 0.17 * k), y0 + (0.2 + 0.17 * ((k * 2) % 4)) * level * (y1 - y0) * 1.1), r, color=liquid, width=0.7, fill="white")
    return {"top": (m, y1 + (0.6 if closed else 0.1)), "left": (x0, y0 + 0.35), "right": (x1, y0 + 0.35), "jacket": (x0, y + 0.2), "drain": (x1, y + 0.2)}


__all__ = ["BACK", "COLD", "ENERGY", "FILL", "GREY", "HOT", "ICE", "MAIN", "MARK", "MASS", "METAL", "PALE", "WATER", "cable", "cross", "crowd", "dot",
           "flame", "kettle", "motor", "pan", "panel", "plot", "pump", "rect", "steam", "thermometer", "tint", "two", "valve", "words"]
