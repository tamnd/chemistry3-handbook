"""Shared by the figures of Chapter 7 of P10: a page in centimetres, words, cards, axes, the atoms of the clocks and the real curve IntCal20.

A mother is a full disc and a daughter an open one. Beta is blue, alpha yellow, capture violet, always with a letter or a word.
A measured point is a filled dot, an invented one an open ring, and a curve from an equation carries the word "model".
The curve is read from data/P10/intcal20, and the chances of the years come from the same functions that check the numbers of the text.
"""

import importlib.util
import math
import pathlib

from chb.figlib import BACK, FILL, MAIN, MARK, tint

INK, GREY, LINE, PALE = "#1F2328", "#6B7280", "#374151", "#D1D5DB"
BETA, ALPHA, CAPTURE = "#1D4ED8", "#A16207", "#7C3AED"
CARBON, LEAD, ARGON = "#0F6868", "#8A4B08", "#B45309"
CURVE, COUNT, SAND, WOOD = "#C2410C", "#1D4ED8", "#D9A441", "#B98A5A"
RIGHT, WRONG = "#0F6868", "#BE123C"
STRUT = r"\strut "
FIRST = ("measured", "computed", "invented", "counted", "model", "drawn", "our", "simulated", "not")
MEAN, TRUE_MEAN = 8033, 5700 / math.log(2)                 # years: the rule of the laboratories, and the half-life of today


def page(c, width, height):
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, lines, pos="center", colour="ink", line=0.4, **kw):
    """One line or a list of lines, with the middle of the block at (x, y). A line that starts with $ is math."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    kw.setdefault("gap", 0)
    for k, t in enumerate(lines):
        c.text((x, y + line * ((len(lines) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t, pos=pos, color=colour, **kw)


def says(c, x, y, what, pos="left"):
    """Where the numbers of a figure come from, with the right end of the words at (x, y)."""
    if what.split()[0].rstrip(",:") not in FIRST:
        raise ValueError(f"{what}: the first word is one of {', '.join(FIRST)}")
    c.text((x, y), STRUT + what, pos=pos, color="mutedtext", gap=0)


def rect(c, x0, y0, x1, y1, colour="ink", width=1.0, fill=None, layer=MAIN, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, layer=layer, dash=dash)


def card(c, x0, y0, x1, y1, title=None, colour=GREY, share=0.94):
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=0.9, fill=tint(colour, share), layer=BACK)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.32, title)


def soft(pts, closed=False, times=3):
    """The same line with its corners cut off."""
    for _ in range(times):
        out = [] if closed else [pts[0]]
        for i in range(len(pts) if closed else len(pts) - 1):
            (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % len(pts)]
            out += [(0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1), (0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1)]
        pts = out if closed else [*out, pts[-1]]
    return pts


def blob(c, pts, colour=LINE, width=1.0, fill=None, layer=MAIN):
    c.path(soft(pts, closed=True), closed=True, color=colour, width=width, fill=fill, layer=layer)


def cross(c, x, y, r=0.16, colour=WRONG, width=1.8):
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=2.0):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


# ------------------------------------------------------------------------------------------ atoms
def mother(c, x, y, r=0.13, colour=CARBON, layer=MARK):
    c.circle((x, y), r, fill=colour, color=colour, width=0.8, layer=layer)


def daughter(c, x, y, r=0.13, colour=CARBON, layer=MARK):
    c.circle((x, y), r, fill="#ffffff", color=colour, width=1.4, layer=layer)


# ------------------------------------------------------------------------------------------ axes, points
def plot(c, box, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=False, tick=str, ytick=str, drop=0.8, head=True):
    """The axes of a graph in the box (x0, y0, x1, y1). xs and ys are the ranges, also from large to small."""
    x0, y0, x1, y1 = box

    def at(u, v):
        return x0 + (x1 - x0) * (u - xs[0]) / (xs[1] - xs[0]), y0 + (y1 - y0) * (v - ys[0]) / (ys[1] - ys[0])

    for v in yticks:
        p = at(xs[0], v)
        if grid:
            c.segment(p, (x1, p[1]), color="light", width=0.6, layer=BACK)
        c.segment((x0 - 0.08, p[1]), (x0, p[1]), width=0.8)
        words(c, x0 - 0.16, p[1], ytick(v), pos="left")
    for u in xticks:
        p = at(u, ys[0])
        if grid:
            c.segment(p, (p[0], y1), color="light", width=0.6, layer=BACK)
        c.segment((p[0], y0 - 0.08), (p[0], y0), width=0.8)
        words(c, p[0], y0 - 0.32, tick(u))
    over = 0.25 if head else 0
    c.path([(x0, y0), (x1 + over, y0)], arrow="->" if head else "", width=1.0)
    c.path([(x0, y0), (x0, y1 + over)], arrow="->" if head else "", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - drop, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.25, y1 + 0.5, ylabel, pos="right", colour="mutedtext")
    return at


def curve(c, at, f, u0, u1, colour=CURVE, width=1.8, dash="solid", n=160, layer=MAIN):
    c.path([at(u0 + (u1 - u0) * i / n, f(u0 + (u1 - u0) * i / n)) for i in range(n + 1)], color=colour, width=width, dash=dash, layer=layer)


def ring(c, x, y, colour="ink", r=0.09):
    """An invented point."""
    c.circle((x, y), r, fill="#ffffff", color=colour, width=1.4, layer=MARK)


def dot(c, x, y, colour="ink", r=0.09):
    """A measured point."""
    c.circle((x, y), r, fill=colour, color=colour, width=0.6, layer=MARK)


# ------------------------------------------------------------------------------------------ the real curve
def _load():
    path = pathlib.Path(__file__).resolve().parents[2] / "data" / "P10" / "intcal20" / "fetch.py"
    spec = importlib.util.spec_from_file_location("intcal20_fetch", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


intcal = _load()
CAL = intcal.curve()


def bp(year):
    """The place of a year on the scale cal BP. A year BC is a negative number here, and there is no year zero."""
    return 1950 - year if year > 0 else 1949 - year


def name(year):
    return f"{-year} BC" if year < 0 else f"AD {year}"


def height(year):
    """The curve in a year: radiocarbon age and standard uncertainty."""
    return intcal.at(CAL, bp(year))


def years(first, last, step=1):
    """The years from first to last without a year zero."""
    return [y for y in range(first, last + 1, step) if y != 0]


def draw_curve(c, at, first, last, step=5, band=1, colour=CURVE, width=1.8):
    """The curve between two years, with its own doubt as a pale band."""
    ys = years(first, last, step)
    if band:
        up = [at(y, height(y)[0] + band * height(y)[1]) for y in ys]
        down = [at(y, height(y)[0] - band * height(y)[1]) for y in ys]
        c.path(up + down[::-1], closed=True, color=None, width=0, fill=tint(colour, 0.72), layer=FILL)
    c.path([at(y, height(y)[0]) for y in ys], color=colour, width=width)


def chances(age, u, first, last):
    """The chance of each year for a count: a dictionary from years to parts of one."""
    p = intcal.chances(CAL, age, u, bp(last), bp(first))
    return {(1950 - k if k < 1950 else 1949 - k): v for k, v in p.items()}


def ranges(age, u, first, last, share=0.9545):
    """The ranges of years that hold the share: first year, last year, percent."""
    return [(-a if a > 0 else 1 - a, -b if b > 0 else 1 - b, w) for a, b, w in intcal.ranges(intcal.chances(CAL, age, u, bp(last), bp(first)), share)]


def bell(x, m, u):
    return math.exp(-((x - m) ** 2) / (2 * u * u))


def hill(c, at, p, first, last, top, held=(), colour=COUNT, up=True):
    """The chances of the years as an area. at(year, 0) is its floor and at(year, 1) its top. The held ranges are dark."""
    ys = years(first, last)
    c.path([at(ys[0], 0), *(at(y, p[y] / top) for y in ys), at(ys[-1], 0)], closed=True, color=None, width=0, fill=tint(colour, 0.8), layer=FILL)
    for a, b, *_ in held:
        a, b = max(a, first), min(b, last)
        c.path([at(a, 0), *(at(y, p[y] / top) for y in years(a, b)), at(b, 0)], closed=True, color=None, width=0, fill=tint(colour, 0.35), layer=FILL)
    c.path([at(y, p[y] / top) for y in ys], color=colour, width=1.2)


__all__ = ["ALPHA", "ARGON", "BETA", "CAPTURE", "INK", "LEAD", "PALE", "SAND", "WOOD"]
