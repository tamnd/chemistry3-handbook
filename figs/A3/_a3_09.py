"""Shared by the figures of A3, Chapter 9 "Gas and Liquid Chromatography": the trace of a detector, its peaks, tubes with grains,
and the guests in them.

    f = plot(c, (1.2, 1.4, 12.9, 6.6), (0, 8), (0, 1.2), range(0, 9), (), x="minutes")
    hills(c, f, (0, 8), [(1.5, 0.06, 0.2, 0, GREY), (5.0, 0.15, 1.0, 0.1, FIRST)])      # time, sigma, height, tail, colour

A peak is the normal curve, or the normal curve with a tail (each part comes later by a waiting time that falls off). The first
guest is a full disc in the blue of the analyte, the second one a pale ochre disc with a ring, the third one a crimson square.
All numbers of the chapter that several figures need stand here.
"""

import csv
import math
import os

import numpy as np
from _a3 import ANALYTE, DISTURB, GREY, RIGHT, STRUT, WRONG, cross, five, hatch, hook, model, page, tint
from chb.figlib import BACK as UNDER
from chb.figlib import MARK
from chb.figlib import physics as pl

FIRST, SECOND, THIRD, EXTRA = ANALYTE, "#A16207", "#BE123C", "#0F6868"
STEEL, GRAIN, STREAM, TRACE = "#64748B", "#C9B48A", "#0E7490", "#111827"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
OPEN = ("0.10", "0.25", "0.50", "1.00")                            # the four standards of F5/liquid-chromatogram, in mg/mL


def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def lines(c, x, y, texts, colour="ink", pos="center", step=0.44):
    """Rows of words with the first one at y."""
    for k, t in enumerate([texts] if isinstance(texts, str) else texts):
        words(c, x, y - step * k, t, colour, pos)


def box(c, x0, y0, x1, y1, colour=GREY, k=None, width=0.8, r=0.12):
    c.rounded_rect(x0, y0, x1, y1, r, color=colour, width=width, fill=None if k is None else tint(colour, k))


def field(c, x0, y0, x1, y1, fill, layer=UNDER):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=None, layer=layer)


# ------------------------------------------------------------------------------- peaks and traces
def peak(t, top, s, h=1.0, tail=0.0):
    """The signal at the time t of a peak with the height h at `top`. tail is the mean waiting time of the late part."""
    if not tail:
        return h * np.exp(-((np.asarray(t, float) - top) / s) ** 2 / 2)
    raw = lambda u: np.array([math.exp(s * s / (2 * tail * tail) - v / tail) * math.erfc((s / tail - v / s) / math.sqrt(2)) for v in np.ravel(u)])
    u = np.linspace(-3 * s, 3 * s + 3 * tail, 4001)
    r = raw(u)
    return h * raw(np.asarray(t, float) - top + u[r.argmax()]) / r.max()


def total(t, peaks):
    return sum(peak(t, *p[:4]) for p in peaks)


def plot(c, where, xr, yr, xticks=None, yticks=(), x="", y="", grid=False, xlabels=None, ylabels=None):
    """A frame with its words: x under the axis in the middle, y over the axis at the left."""
    f = pl.Frame(c, xr, yr, box=where)
    f.axes("", "", xticks=xticks, yticks=yticks, xticklabels=xlabels, yticklabels=ylabels, grid=grid)
    if x:
        words(c, (where[0] + where[2]) / 2, where[1] - 0.85, x)
    if y:
        words(c, where[0] - 0.4, where[3] + 0.45, y, pos="right")
    return f


def spot(f, x, y):
    return f.pts([x], [y])[0]


def grid_of(xr, peaks, n=500):
    """Times that are close together where a peak is narrow."""
    t = [np.linspace(*xr, n)] + [np.linspace(max(xr[0], p[0] - 5 * p[1]), min(xr[1], p[0] + 5 * p[1]), 70) for p in peaks if xr[0] < p[0] < xr[1]]
    return np.unique(np.concatenate(t))


def hills(c, f, xr, peaks, fill=True, width=1.4, ink=TRACE, k=0.6, base=0.0, dash="solid"):
    """The trace of a detector: peaks are (time, sigma, height, tail, colour). Under the line each peak has its colour."""
    if fill:
        for p in peaks:
            t = grid_of((max(xr[0], p[0] - 4 * p[1]), min(xr[1], p[0] + 4 * p[1] + 6 * p[3])), [p], 60)
            pts = f.pts(t, base + peak(t, *p[:4]))
            c.polygon([spot(f, t[0], base), *pts, spot(f, t[-1], base)], fill=tint(p[4], k), color=None, layer=UNDER)
    t = grid_of(xr, peaks)
    c.path(f.pts(t, base + total(t, peaks)), color=ink, width=width, dash=dash)


def span(c, p, q, colour="ink", width=1.0):
    """An arrow with two heads, for a width or a time."""
    c.arrow(p, q, color=colour, width=width, both=True)


def record(name):
    """Time and signal of one of the open files of F5/liquid-chromatogram."""
    with open(os.path.join(ROOT, "data", "F5", "liquid-chromatogram", "extract", f"standard-{name}.csv"), encoding="utf-8") as g:
        rows = [(float(a), float(b)) for a, b in list(csv.reader(g))[1:]]
    return np.array(rows).T


def on_base(name, a=4.7, b=5.2):
    """The part of an open file between a and b over the straight base line, each end a mean of five readings."""
    t, y = record(name)
    end = lambda u: (lambda k: y[k - 2:k + 3].mean())(int(abs(t - u).argmin()))
    m = (t >= a) & (t <= b)
    return t[m], y[m] - (end(a) + (end(b) - end(a)) * (t[m] - a) / (b - a))


# ------------------------------------------------------------------------------- tubes and guests
def tube(c, x0, x1, y, h, ends=True, fill="white", width=1.2):
    """A tube from x0 to x1 with its middle at y and the height h, with a nut at each end."""
    field(c, x0, y - h / 2, x1, y + h / 2, fill)
    for z in (y - h / 2, y + h / 2):
        c.segment((x0, z), (x1, z), color=STEEL, width=width)
    if ends:
        for x in (x0, x1):
            c.polygon([(x - 0.16, y - h / 2 - 0.12), (x + 0.16, y - h / 2 - 0.12), (x + 0.16, y + h / 2 + 0.12), (x - 0.16, y + h / 2 + 0.12)], fill=tint(STEEL, 0.35), color=STEEL, width=0.9)


def grains(c, x0, x1, y0, y1, r, k=0.45, edge=0.6, gap=1.12):
    """Round grains in a close packing between two walls."""
    a = 2 * r * gap
    rows = max(1, int((y1 - y0 - 2 * r) / (a * 0.866)) + 1)
    top = y0 + r + (y1 - y0 - 2 * r - (rows - 1) * a * 0.866) / 2
    for j in range(rows):
        x = x0 + r + (a / 2 if j % 2 else 0)
        while x + r <= x1 + 1e-9:
            c.circle((x, top + j * a * 0.866), r, fill=tint(GRAIN, k), color=GRAIN, width=edge, layer=UNDER)
            x += a


def guest(c, x, y, kind=0, r=0.12):
    """A molecule of the first, second or third guest."""
    if kind == 0:
        c.circle((x, y), r, fill=FIRST, color=FIRST, width=0.6, layer=MARK)
    elif kind == 1:
        c.circle((x, y), r, fill=tint(SECOND, 0.7), color=SECOND, width=1.2, layer=MARK)
    else:
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=THIRD, color=THIRD, width=0.6, layer=MARK)


def cup(c, x, y, w=1.7, h=1.25, ink="#92400E"):
    """A cup of tea with a handle, its foot at y."""
    side = lambda z: w / 2 * (0.72 + 0.28 * z / h)
    c.polygon([(x - side(0), y), (x + side(0), y), (x + side(h), y + h), (x - side(h), y + h)], fill="white", color="ink", width=1.3)
    top = [(x + side(h) * math.cos(a), y + h + 0.16 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 41)[:-1]]
    c.polygon(top, fill=tint(ink, 0.35), color="ink", width=1.0)
    c.arc((x + w / 2 - 0.06, y + h * 0.55), 0.36, -75, 80, color="ink", width=1.6)


def screen(c, x0, y0, x1, y1, peaks, xr, ink=FIRST, top=1.15):
    """A screen with a foot and a trace. Gives the frame."""
    box(c, x0, y0, x1, y1, "ink", None, 1.3)
    c.polygon([((x0 + x1) / 2 - 0.5, y0 - 0.32), ((x0 + x1) / 2 + 0.5, y0 - 0.32), ((x0 + x1) / 2 + 0.22, y0), ((x0 + x1) / 2 - 0.22, y0)], fill=tint(STEEL, 0.5), color="ink", width=0.9)
    f = pl.Frame(c, xr, (0, top), box=(x0 + 0.25, y0 + 0.3, x1 - 0.25, y1 - 0.25))
    hills(c, f, xr, peaks)
    return f


__all__ = ["ANALYTE", "DISTURB", "EXTRA", "FIRST", "GRAIN", "GREY", "MARK", "OPEN", "RIGHT", "SECOND", "STEEL", "STREAM", "THIRD", "TRACE", "UNDER", "WRONG", "box", "cross",
           "cup", "field", "grains", "guest", "hatch", "hills", "hook", "lines", "math", "model", "np", "on_base", "page", "peak", "pl", "plot", "five", "record", "screen", "span",
           "spot", "tint", "total", "tube", "words"]
