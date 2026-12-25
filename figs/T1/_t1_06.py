"""Shared by the figures of T1, Chapter 6: the numbers of moist air, axes, the chart of moist air, a glass, a drop, a crowd of
molecules. All in centimetres. The vapour pressure comes from _t1_numbers.p_star, and everything about moist air from it."""

import math
import random

from _t1 import BACK, ENERGY, FILL, GREY, MAIN, MARK, WATER, tint, words
from _t1_numbers import AIR_MOLAR, MOLAR, p_star

from chb.figlib import particles as pt

METAL = "#9AA3AF"
WARM = "#C2255C"
AIR = GREY
PALE = tint(WATER, 0.72)
P = 101.325                                   # kPa, the whole pressure of the chapter
RATIO = MOLAR["H2O"] / AIR_MOLAR
assert round(RATIO, 3) == 0.622


def omega(p_water, whole=P):
    """The humidity ratio in grams of water for each kilogram of dry air. p_water in kPa."""
    return 1000 * RATIO * p_water / (whole - p_water)


def at_percent(t, percent):
    """The humidity ratio in g/kg of air with the temperature t and a relative humidity in percent."""
    return omega(percent / 100 * p_star(t))


def dew(p_water):
    """The dew point in degrees Celsius for a partial pressure of water between 0.62 and 100 kPa."""
    lo, hi = 0.0, 100.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if p_star(mid) < p_water else (lo, mid)
    return lo


assert [round(at_percent(t, 100), 1) for t in (0, 10, 20, 30, 40)] == [3.8, 7.6, 14.7, 27.2, 48.9]
assert round(dew(0.6 * p_star(25)), 1) == 16.7


def rect(c, x0, y0, x1, y1, colour="ink", width=1.0, fill=None, layer=MAIN, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, layer=layer, dash=dash)


def plot(c, box, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=False, tick=str, ytick=str, drop=0.8, over=0.25):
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
        if grid:
            c.segment(p, (p[0], y1), color="light", width=0.6, layer=BACK)
        c.segment((p[0], y0 - 0.08), (p[0], y0), width=0.8)
        if tick(u):
            words(c, p[0], y0 - 0.32, tick(u))
    c.path([(x0, y0), (x1 + over, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + over)], arrow="->", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - drop, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.25, y1 + over + 0.3, ylabel, pos="right", colour="mutedtext")
    return at


def water_line(c, at, t0, t1, colour=WATER, width=1.6, top=None, **kw):
    """The vapour pressure of water in kPa on the axes `at`, from t0 to t1 degrees Celsius, cut at the pressure top."""
    pts = [(t0 + (t1 - t0) * k / 120, p_star(t0 + (t1 - t0) * k / 120)) for k in range(121)]
    c.curve([at(*p) for p in pts if top is None or p[1] <= top], color=colour, width=width, **kw)


def curve_of(percent, t0, t1, top):
    """The points (temperature, g/kg) of one relative humidity, from t0 until t1 or until the height `top`."""
    out = []
    for k in range(241):
        t = t0 + (t1 - t0) * k / 240
        w = at_percent(t, percent)
        if w > top:
            lo, hi = out[-1][0], t
            for _ in range(40):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if at_percent(mid, percent) < top else (lo, mid)
            return [*out, (lo, top)]
        out.append((t, w))
    return out


def chart(c, box, percents=(100, 80, 60, 40, 20), t1=40, top=30, names=True, xticks=None, yticks=None, labels=True, fog=True):
    """The chart of moist air: temperature to the right, grams of water upwards, and the lines of equal relative humidity."""
    at = plot(c, box, (0, t1), (0, top), xticks if xticks is not None else range(0, t1 + 1, 10),
              yticks if yticks is not None else range(0, top + 1, 10), "temperature of the air, °C" if labels else "",
              "water, g for 1 kg of dry air" if labels else "")
    for percent in percents:
        pts = curve_of(percent, 0, t1, top)
        full = percent == 100
        c.curve([at(*p) for p in pts], color=WATER if full else GREY, width=1.8 if full else 0.8)
        if full and fog:
            c.path([at(*p) for p in pts] + [at(0, top)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
        if names:
            end = at(*pts[-1])
            if pts[-1][0] >= t1 - 1e-9:
                words(c, end[0] + 0.05, end[1], f"{percent} \\%", pos="right", colour=WATER if full else "mutedtext", gap=1.5)
            else:
                words(c, end[0] - (0.35 if full and 90 in percents else 0), end[1] + 0.22, f"{percent} \\%", colour=WATER if full else "mutedtext")
    return at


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


def drop(c, x, y, s=0.12, colour=WATER, run=False, layer=MAIN):
    """A drop with the middle of its round part at (x, y). run gives it a tail above, as on a wall it runs down."""
    pts = [(x + s * math.cos(math.radians(a)), y + s * math.sin(math.radians(a))) for a in range(150, 391, 15)]
    c.path([*pts, (x, y + (3.2 if run else 2.1) * s)], closed=True, color=colour, width=0.7, fill=tint(colour, 0.55), layer=layer)


def glass(c, x, y, w=1.7, h=2.4, level=0.75, ice=0, wet=False, seed=5):
    """A glass with its lower left corner at (x, y). ice is the number of pieces that float, wet puts drops on the wall."""
    lean = 0.12 * w

    def left(v):
        return x + lean * (1 - v)

    def right(v):
        return x + w - lean * (1 - v)

    top = y + 0.12 + level * (h - 0.12)
    v = (top - y) / h
    c.path([(left(0.05) + 0.06, y + 0.14), (right(0.05) - 0.06, y + 0.14), (right(v) - 0.06, top), (left(v) + 0.06, top)], closed=True,
           color=None, fill=PALE, layer=BACK)
    c.segment((left(v) + 0.06, top), (right(v) - 0.06, top), color=WATER, width=1.0, layer=FILL)
    c.path([(left(1), y + h), (left(0), y), (right(0), y), (right(1), y + h)], width=1.3)
    luck = random.Random(seed)
    for k in range(ice):
        s = 0.2 * w
        mx, my = left(v) + 0.1 + s + (w - 0.5 - 1.2 * s) * (k / max(ice - 1, 1)) * 0.82, top - 0.12 - 0.3 * (k % 2) * s
        a = math.radians(luck.uniform(-25, 25))
        pts = [(mx + s * 0.8 * (i * math.cos(a) - j * math.sin(a)), my + s * 0.8 * (i * math.sin(a) + j * math.cos(a)))
               for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        c.path(pts, closed=True, color=WATER, width=0.9, fill="white")
    if wet:
        for k in range(16):
            u = 0.06 + 0.84 * ((k * 0.618) % 1) * v
            side = left(u) - 0.05 if k % 2 else right(u) + 0.05
            drop(c, side, y + u * h, luck.uniform(0.05, 0.085))
        for k in range(9):
            u = 0.12 + 0.72 * v * ((k * 0.382 + 0.1) % 1)
            drop(c, left(u) + (0.14 + 0.09 * k) * w, y + u * h, luck.uniform(0.045, 0.07))


def thermometer(c, x, y, h=2.0, share=0.5, r=0.13, colour=ENERGY):
    """An upright thermometer with the middle of its bulb at (x, y)."""
    c.path([(x - 0.07, y), (x - 0.07, y + h), (x + 0.07, y + h), (x + 0.07, y)], closed=True, width=0.9, fill="white")
    c.circle((x, y), r, width=0.9, fill=colour)
    c.segment((x, y), (x, y + 0.15 + share * (h - 0.2)), color=colour, width=2.2)


def crowd(c, x0, y0, x1, y1, across, up, r=0.13, seed=3, what="H2O"):
    """Molecules of a liquid that lie close together, in rows that are a little out of order."""
    luck = random.Random(seed)
    a, b = (x1 - x0) / across, (y1 - y0) / up
    for i in range(up):
        for k in range(across - (i % 2)):
            p = (x0 + a * (k + 0.5 + 0.5 * (i % 2)) + luck.uniform(-0.04, 0.04), y0 + b * (i + 0.5) + luck.uniform(-0.04, 0.04))
            pt.molecule(c, p, what, r=r, turn=luck.uniform(0, 360))


def wisps(c, x, y, h=0.9, n=3, gap=0.3, colour=GREY):
    """Wisps of fog that rise from (x, y)."""
    for k in range(n):
        x0 = x + gap * (k - (n - 1) / 2)
        c.path([(x0 + 0.08 * math.sin(2 * math.pi * i / 16), y + h * i / 24) for i in range(25)], color=colour, width=1.0)


def flame(c, x, y, s=0.4):
    """A flame on the point (x, y)."""
    for k, colour, share in ((s, "#D9480F", 0.35), (0.55 * s, "#F59F00", 0.3)):
        pts = [(x + k * u, y + k * v) for u, v in ((0, 0), (-0.38, 0.22), (-0.36, 0.6), (-0.12, 0.85), (-0.02, 1.3), (0.2, 0.95), (0.38, 0.6), (0.34, 0.2))]
        c.path(pts, closed=True, color=colour, width=0.8, fill=tint(colour, share))


__all__ = ["AIR", "BACK", "ENERGY", "FILL", "GREY", "MAIN", "MARK", "METAL", "P", "PALE", "RATIO", "WARM", "WATER", "at_percent", "chart", "cross",
           "crowd", "curve_of", "dew", "dot", "drop", "flame", "glass", "omega", "p_star", "panel", "plot", "rect", "thermometer", "tint", "water_line",
           "wisps", "words"]
