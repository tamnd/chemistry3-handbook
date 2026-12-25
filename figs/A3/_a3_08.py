"""Shared by the figures of A3, Chapter 8 "Paper and Thin Layers": strips and plates to scale, cups, the diary of a molecule,
and the hills of the row of cups.

    s = strip(c, 1.0, 0.8, 1.4, 0.08, front=60, spots=[(24, FIRST), (48, SECOND)])      # s(24) is the height of 24 mm
    f = plot(c, (1.5, 1.2, 12.8, 7.0), (0, 15), (0, 60), x="time in minutes", y="way in mm")
    ways = diary(0.40, 12, 15, 60, seed=4)                                              # the corners of a way in time

The first colour (share 0.40) is a full spot in the blue of the analyte. The second one (0.80) is ochre with a ring.
All numbers of the chapter that several figures need stand here.
"""

import math

import numpy as np
from _a3 import ANALYTE, DISTURB, GREY, RIGHT, STRUT, WRONG, cross, hook, model, page, tint

from chb.figlib import BACK as UNDER
from chb.figlib import physics as pl

FIRST, SECOND, THIRD = ANALYTE, "#A16207", "#BE123C"
BROWN, WATER, PAPER, PENCIL = "#78350F", "#0E7490", "#FBFAF5", "#4B5563"
STANDARDS = ((2, 0.41), (4, 0.79), (6, 1.22), (8, 1.58))         # amount and signal, ex:ppr-amount
UNKNOWN = 1.00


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


# ------------------------------------------------------------------------------- strips, plates and cups
def oval(c, x, y, rx, ry, ink, k=0.25, ring=False, edge=True):
    """A spot. ring draws the second mark, a pale middle with a line around it."""
    pts = [(x + rx * math.cos(a), y + ry * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 49)[:-1]]
    c.polygon(pts, fill=tint(ink, k), color=ink if edge else None, width=0.8)
    if ring:
        c.polygon([(x + (p - x) * 0.45, y + (q - y) * 0.45) for p, q in pts], fill=tint(ink, 0.85), color=ink, width=0.6)


def strip(c, x, y, w, scale, front=None, spots=(), low=-20.0, high=80.0, size=(3.2, 2.6), wet=None, start=True, mark=True, fill=PAPER):
    """A strip with its middle at x and its start line at the height y. scale is centimetres for a millimetre. It is wet up to
    `wet` (or to the front). spots are (mm, ink) or (mm, ink, half width in mm, half height in mm, paleness). Gives the function from millimetres to heights."""
    at = lambda mm: y + scale * mm
    field(c, x - w / 2, at(low), x + w / 2, at(high), fill)
    top = front if wet is None else wet
    if top is not None:
        field(c, x - w / 2, at(low), x + w / 2, at(top), tint(WATER, 0.86))
    c.polygon([(x - w / 2, at(low)), (x + w / 2, at(low)), (x + w / 2, at(high)), (x - w / 2, at(high))], color="ink", width=0.9)
    if start:
        c.segment((x - w / 2, y), (x + w / 2, y), color=PENCIL, width=1.0)
    if front is not None and mark:
        c.segment((x - w / 2, at(front)), (x + w / 2, at(front)), color=PENCIL, width=1.0)
    for s in spots:
        mm, ink, rx, ry, k = (*s, *(*size, 0.25)[len(s) - 2:])
        oval(c, x, at(mm), scale * rx, scale * ry, ink, k, ring=ink == SECOND and ry * scale > 0.12)
    return at


def cup(c, x, y, w, h, level, lid=False, wider=0.12, ink=WATER):
    """A clear cup with its foot at y, water up to `level` and a lid of card."""
    half = lambda z: w / 2 + wider * z / h
    c.polygon([(x - half(0), y), (x + half(0), y), (x + half(level), y + level), (x - half(level), y + level)], fill=tint(ink, 0.72), color=None, layer=UNDER)
    c.segment((x - half(level), y + level), (x + half(level), y + level), color=ink, width=0.9)
    c.path([(x - half(h), y + h), (x - half(0), y), (x + half(0), y), (x + half(h), y + h)], color="ink", width=1.2)
    if lid:
        c.polygon([(x - half(h) - 0.2, y + h + 0.26), (x + half(h) + 0.2, y + h + 0.26), (x + half(h) + 0.2, y + h + 0.4), (x - half(h) - 0.2, y + h + 0.4)],
                  fill=tint(SECOND, 0.6), color=SECOND, width=0.9)
    return half


def measure(c, x, y0, y1, text, ink="ink", side=1):
    """An arrow with two heads between two heights, and its length beside it."""
    c.arrow((x, y0), (x, y1), color=ink, width=1.0, both=True)
    lines(c, x + 0.15 * side, (y0 + y1) / 2 + (0.22 if not isinstance(text, str) else 0), text, ink, "right" if side > 0 else "left")


# ------------------------------------------------------------------------------- plots
def plot(c, where, xr, yr, xticks=None, yticks=None, x="", y="", grid=True, xlabels=None, ylabels=None):
    """A frame with its words: x under the axis in the middle, y over the axis at the left."""
    f = pl.Frame(c, xr, yr, box=where)
    f.axes("", "", xticks=xticks, yticks=yticks, xticklabels=xlabels, yticklabels=ylabels, grid=grid)
    if x:
        words(c, (where[0] + where[2]) / 2, where[1] - 0.85, x)
    if y:
        words(c, where[0] - 0.55, where[3] + 0.55, y, pos="right")
    return f


def spot(f, x, y):
    return f.pts([x], [y])[0]


def line_of(pts):
    """(where it cuts, slope) of the best line through points."""
    b, a = np.polyfit([p[0] for p in pts], [p[1] for p in pts], 1)
    return float(a), float(b)


# ------------------------------------------------------------------------------- the diary and the hills
def diary(share, stops, minutes, way, seed):
    """The way of one molecule between stops of chance lengths, scaled so that it floats for `share` of the time. Corners (minute, mm)."""
    rng = np.random.default_rng(seed)
    go, sit = 0.25 + rng.exponential(size=stops + 1), 0.25 + rng.exponential(size=stops)
    go, sit = go * share * minutes / go.sum(), sit * (1 - share) * minutes / sit.sum()
    t, z, out = 0.0, 0.0, [(0.0, 0.0)]
    for k in range(stops + 1):
        t, z = t + go[k], z + go[k] * way / minutes
        out.append((t, z))
        if k < stops:
            t += sit[k]
            out.append((t, z))
    return out


def hill(n, p):
    """The chances of the cups 0 to n after n steps."""
    return np.array([math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)])


def bell(x, middle, sigma):
    return math.exp(-((x - middle) / sigma) ** 2 / 2) / (sigma * math.sqrt(2 * math.pi))


__all__ = ["ANALYTE", "BROWN", "DISTURB", "FIRST", "GREY", "PAPER", "PENCIL", "RIGHT", "SECOND", "STANDARDS", "THIRD", "UNDER", "UNKNOWN", "WATER", "WRONG", "bell", "box",
           "cross", "cup", "diary", "field", "hill", "hook", "line_of", "lines", "math", "measure", "model", "np", "oval", "page", "pl", "plot", "spot", "strip", "tint", "words"]
