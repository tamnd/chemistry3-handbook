"""Shared by the figures of P10 Chapter 6: the page in centimetres, words, axes, curves and marks, a person, a stone, a ray, and the numbers of the chapter.

    page(c, FULL, 3.0)
    at = plot(c, (1.4, 1.2, 9.0, 6.4), (0, 12), (0, 20), (0, 4, 8, 12), (0, 10, 20), "hours", "dose in each hour")
    person(c, 3.0, 1.0, 2.4)          a standing person of the height 2.4 with the feet at (3.0, 1.0)
    grid(c, 0.4, 5.0, widths, rows)   a table with ruled lines; gives the height of its lower edge

The axes and marks are those of figs/M3/_m3.py. A measured point is a filled dot, an invented one an open ring, a computed one a small square, and
points from our program carry the word "simulated". The words of a figure go through TeX, so a percent sign has a backslash before it, in a raw string.
"""

import csv
import math
import os
import random

from chb.figlib import BACK, FILL, FULL, LABEL, MAIN, MARK, figure, tint  # noqa: F401

ALPHA, BETA, GAMMA, CAPTURE = "#A16207", "#1D4ED8", "#15803D", "#7C3AED"      # the rays of the volume, always with their letter
COUNT, SAMPLE, STONE = "#0F6868", "#B45309", "#8B7E66"                       # a count or a chance, what the sample gives, a stone
METAL, PULL = "#4B5563", "#1D4ED8"
GREY, LINE, STEEL = "#6B7280", "#374151", "#9AA3AF"
RIGHT, WRONG = "#0F6868", "#BE123C"
STRUT = r"\strut "                                       # keeps the words of a row on one line
FIRST = ("measured", "computed", "invented", "counted", "model", "drawn", "our", "simulated", "not")


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, lines, pos="center", colour="ink", line=0.4, **kw):
    """One line or a list of lines, with the middle of the block at (x, y). A line that starts with $ is math."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    for k, t in enumerate(lines):
        c.text((x, y + line * ((len(lines) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t, pos=pos, color=colour, **kw)


def says(c, x, y, what, pos="left"):
    """Where the numbers of a figure come from, with the right end of the words at (x, y)."""
    if what.split()[0].rstrip(",;:") not in FIRST:
        raise ValueError(f"{what}: the first word is one of {', '.join(FIRST)}")
    c.text((x, y), STRUT + what, pos=pos, color="mutedtext", gap=0)


def rect(c, x0, y0, x1, y1, colour="ink", width=1.0, fill=None, layer=MAIN, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, layer=layer, dash=dash)


def panel(c, x0, y0, x1, y1, title=None, colour=GREY, share=0.94):
    """A pale card with round corners, and its title at the top."""
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=0.9, fill=tint(colour, share), layer=BACK)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.32, title)


def soft(pts, closed=False, times=3):
    """The same line with its corners cut off, for shores and streams."""
    for _ in range(times):
        out = [] if closed else [pts[0]]
        for i in range(len(pts) if closed else len(pts) - 1):
            (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % len(pts)]
            out += [(0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1), (0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1)]
        pts = out if closed else [*out, pts[-1]]
    return pts


def cross(c, x, y, r=0.16, colour=WRONG, width=1.8):
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=2.0):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)



# ------------------------------------------------------------------------------------------ axes, curves, areas
def plot(c, box, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=False, tick=str, ytick=str, drop=0.8):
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
        words(c, p[0], y0 - 0.32, tick(u))
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - drop, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.25, y1 + 0.58, ylabel, pos="right", colour="mutedtext")
    return at


def curve(c, at, f, u0, u1, colour=METAL, width=1.8, dash="solid", n=120, layer=MAIN):
    """The curve of f from u0 to u1."""
    c.path([at(u0 + (u1 - u0) * i / n, f(u0 + (u1 - u0) * i / n)) for i in range(n + 1)], color=colour, width=width, dash=dash, layer=layer)


def under(c, at, f, u0, u1, colour, share=0.72, n=80):
    """The area between the curve of f and the axis at zero."""
    pts = [at(u0 + (u1 - u0) * i / n, f(u0 + (u1 - u0) * i / n)) for i in range(n + 1)]
    c.path([at(u0, 0), *pts, at(u1, 0)], closed=True, color=None, width=0, fill=tint(colour, share), layer=FILL)


def block(c, at, u0, u1, v, colour, share=0.72, width=1.2):
    """A rectangle from the axis up to v."""
    (x0, y0), (x1, y1) = at(u0, 0), at(u1, v)
    rect(c, x0, y0, x1, y1, colour=colour, width=width, fill=tint(colour, share), layer=FILL)


def mark(c, x, y, colour="ink", r=0.08):
    """A computed point: a small full square."""
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=colour, color=colour, width=0.6, layer=MARK)


def ring(c, x, y, colour="ink", r=0.09):
    """An invented point: an open ring."""
    c.circle((x, y), r, fill="#ffffff", color=colour, width=1.2, layer=MARK)


def dot(c, x, y, colour="ink", r=0.09):
    """A measured point: a filled dot."""
    c.circle((x, y), r, fill=colour, color=colour, width=0.6, layer=MARK)


def simpson(f, a, b, n=800):
    """The area under f from a to b."""
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + 4 * sum(f(a + (2 * i + 1) * h) for i in range(n // 2)) + 2 * sum(f(a + 2 * i * h) for i in range(1, n // 2)))


def root(f, a, b):
    """The place between a and b where f changes its sign."""
    up = f(a) > 0
    for _ in range(100):
        m = (a + b) / 2
        a, b = (m, b) if (f(m) > 0) == up else (a, m)
    return (a + b) / 2


def powers(c, box, xs, ys, xpowers, ypowers, xlabel="", ylabel="", minor=True, drop=0.8):
    """Axes with powers of ten on both sides. xs and ys are ranges as numbers, xpowers and ypowers the whole powers that get a word."""
    x0, y0, x1, y1 = box
    lx, ly = [math.log10(v) for v in xs], [math.log10(v) for v in ys]

    def at(u, v):
        return x0 + (x1 - x0) * (math.log10(u) - lx[0]) / (lx[1] - lx[0]), y0 + (y1 - y0) * (math.log10(v) - ly[0]) / (ly[1] - ly[0])

    for p, word in xpowers:
        x = at(10**p, ys[0])[0]
        c.segment((x, y0), (x, y1), color="light", width=0.7, layer=BACK)
        words(c, x, y0 - 0.32, word)
    for p, word in ypowers:
        y = at(xs[0], 10**p)[1]
        c.segment((x0, y), (x1, y), color="light", width=0.7, layer=BACK)
        words(c, x0 - 0.1, y, word, pos="left", gap=1.5)
    if minor:
        for p in range(math.floor(lx[0]), math.ceil(lx[1])):
            for k in range(1, 10):
                if xs[0] <= k * 10**p <= xs[1]:
                    x = at(k * 10**p, ys[0])[0]
                    c.segment((x, y0 - (0.1 if k == 1 else 0.05)), (x, y0), width=0.6)
        for p in range(math.floor(ly[0]), math.ceil(ly[1])):
            for k in range(1, 10):
                if ys[0] <= k * 10**p <= ys[1]:
                    y = at(xs[0], k * 10**p)[1]
                    c.segment((x0 - (0.1 if k == 1 else 0.05), y), (x0, y), width=0.6)
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - drop, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.25, y1 + 0.58, ylabel, pos="right", colour="mutedtext")
    return at


def line(c, at, pts, colour=METAL, width=1.8, dash="solid", layer=MAIN):
    """A line through given pairs of numbers, as the readings of a test."""
    c.path([at(u, v) for u, v in pts], color=colour, width=width, dash=dash, layer=layer)


def arrow(c, x0, y0, x1, y1, colour=PULL, width=2.2, layer=MARK):
    c.path([(x0, y0), (x1, y1)], arrow="->", color=colour, width=width, layer=layer)


# ------------------------------------------------------------------------------------------ the numbers of the chapter
W = 2.54 * FULL                                        # the width of the page in cm
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "P10")
YEAR, EV = 3.15576e7, 1.602177e-19                     # seconds in a year, joules in an electronvolt
SHARE = 0.39                                           # the share of people with a cancer without any extra dose
EACH = 1e-4                                            # the extra chance for each millisievert on the straight line


def table(name, folder="year-of-doses"):
    with open(os.path.join(DATA, folder, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def from_activity(a, q, m, t=YEAR):
    """The dose in Gy from a Bq, q MeV that stay from each decay, m kg and the time t in s."""
    return a * t * q * 1e6 * EV / m


def people(dose):
    """The number of people whose count sees the dose in mSv, with the rule of two standard uncertainties."""
    return 4 * SHARE * (1 - SHARE) / (EACH * dose) ** 2


assert round(1e3 * from_activity(4400, 0.893 * 0.560 + 0.107 * 1.461 / 2, 70), 2) == 0.18
assert round(1e3 * from_activity(5000, 0.055, 70), 4) == 0.0199
assert round(people(100)) == 9516 and round(people(50)) == 38064


# ------------------------------------------------------------------------------------------ things that several figures draw
def stone(c, x, y, s=1.0):
    """A piece of stone that stands on the height y, with its middle at x."""
    pts = [(-0.62, 0), (-0.7, 0.35), (-0.42, 0.78), (0.05, 0.9), (0.5, 0.66), (0.68, 0.25), (0.58, 0)]
    c.path([(x + s * u, y + s * v) for u, v in pts], closed=True, color=LINE, width=1.1, fill=tint(STONE, 0.45), layer=FILL)
    for a, b in (((-0.42, 0.78), (-0.15, 0.4)), ((-0.15, 0.4), (0.5, 0.66)), ((-0.15, 0.4), (-0.2, 0))):
        c.segment((x + s * a[0], y + s * a[1]), (x + s * b[0], y + s * b[1]), color=STONE, width=0.8, layer=MAIN)


def wave(c, x0, y0, x1, y1, colour=GAMMA, size=0.09, per=0.32, width=1.3, tip=True, layer=MARK):
    """A gamma ray: a wavy line from one point to the other with a tip."""
    long_ = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / long_, (y1 - y0) / long_
    end = long_ - (0.2 if tip else 0)
    pts = []
    for k in range(int(end / 0.04) + 1):
        t = min(0.04 * k, end)
        w = size * math.sin(2 * math.pi * t / per)
        pts.append((x0 + ux * t - uy * w, y0 + uy * t + ux * w))
    c.path(pts, color=colour, width=width, layer=layer)
    if tip:
        c.path([(x0 + ux * end, y0 + uy * end), (x1, y1)], arrow="->", color=colour, width=width, layer=layer)


def person(c, x, y, h, colour=METAL, share=0.55, sits=False, layer=FILL):
    """A person as a plain sign: a head and a body, with the feet at (x, y) and the height h."""
    r = 0.105 * h
    c.circle((x, y + h - r), r, fill=tint(colour, share), color=colour, width=1.1, layer=layer)
    w, top = 0.15 * h, y + h - 2.3 * r
    pts = [(-w, top), (w, top), (1.15 * w, y + 0.42 * h), (0.62 * w, y + 0.42 * h), (0.62 * w, y), (0.08 * w, y), (0.0, y + 0.38 * h),
           (-0.08 * w, y), (-0.62 * w, y), (-0.62 * w, y + 0.42 * h), (-1.15 * w, y + 0.42 * h)]
    c.path([(x + u, v) for u, v in pts], closed=True, color=colour, width=1.1, fill=tint(colour, share), layer=layer)


def grid(c, x0, y1, widths, rows, height=0.62, head=GREY, left=(0,), bold=True, fills=None):
    """A table with ruled lines from the upper left corner (x0, y1). The first row is the head. left: the columns that begin at the left."""
    xs = [x0]
    for w in widths:
        xs.append(xs[-1] + w)
    hs = height if isinstance(height, (list, tuple)) else [height] * len(rows)
    y = y1
    for i, (row, h) in enumerate(zip(rows, hs)):
        for j, t in enumerate(row):
            fill = tint(head, 0.82) if i == 0 else (fills or {}).get((i, j))
            if fill:
                rect(c, xs[j], y - h, xs[j + 1], y, colour=None, width=0, fill=fill, layer=BACK)
            if t is None:
                continue
            many = [t] if isinstance(t, str) else list(t)
            if i == 0 and bold:
                many = [r"\textbf{" + v + "}" for v in many]
            if j in left:
                words(c, xs[j] + 0.12, y - h / 2, many, pos="right", gap=0)
            else:
                words(c, (xs[j] + xs[j + 1]) / 2, y - h / 2, many)
        y -= h
    b = y1
    for h in [0, *hs]:
        b -= h
        c.segment((xs[0], b), (xs[-1], b), color=LINE, width=0.8)
    for x in xs:
        c.segment((x, y), (x, y1), color=LINE, width=0.8)
    return y
