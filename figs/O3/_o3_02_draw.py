"""Shared drawing for the figures of Chapter 2 of O3: words in rows, two axes, levels, rings of plain lines, straws and bars.

    at = axes(c, (1.2, 8, 1, 5), (0, 8), (-250, -80), [0, 4, 8], [-200, -100], "number of groups", "heat")
    p = ring(3, 2.0, 2.0, 1.1)                      # the corners of an equal-sided ring round (2, 2)
    straws(c, p)                                    # the same ring from paper straws with a wire in each corner
"""

import math

import numpy as np
from _o3 import CENTRE, GREY, IN, OUT, POINT, STRUT, hook, model, page, tint
from _o3_ideas import blank, box, card, link

from chb.figlib import BACK, FILL, FULL, elements, figure, models

SMALL_RING, LARGE_RING, FREE = "#B45309", "#1D4ED8", "#4B5563"     # a small ring, a larger one, a chain without strain
STRAW, WIRE = "#D9A05B", "#374151"


def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def lines(c, x, y, rows, colour="ink", pos="center", leading=0.42, **kw):
    """Words on more than one line, with their middle at the height y."""
    for k, t in enumerate(rows):
        words(c, x, y + leading * ((len(rows) - 1) / 2 - k), t, colour, pos, **kw)


def frame(c, x0, y0, x1, y1, colour=GREY, k=0.94, width=0.8, r=0.12, dash="solid"):
    c.rounded_rect(x0, y0, x1, y1, r, fill=tint(colour, k), color=colour, width=width, layer=FILL, dash=dash)


def axes(c, room, xs, ys, xticks, yticks, xname, yname, xwords=None, ywords=None):
    """Two plain axes. Gives a function that turns a pair of values into a place in centimetres."""
    x0, x1, y0, y1 = room

    def at(u, v):
        return x0 + (u - xs[0]) / (xs[1] - xs[0]) * (x1 - x0), y0 + (v - ys[0]) / (ys[1] - ys[0]) * (y1 - y0)

    c.path([(x0, y1), (x0, y0), (x1, y0)], color="ink", width=0.7)
    for i, t in enumerate(xticks):
        c.tick(at(t, ys[0]), (0, 1), length=5)
        words(c, at(t, 0)[0], y0 - 0.3, xwords[i] if xwords else f"{t:g}", "mutedtext")
    for i, t in enumerate(yticks):
        c.tick(at(xs[0], t), (1, 0), length=5)
        words(c, x0 - 0.15, at(0, t)[1], ywords[i] if ywords else f"{t:g}".replace("-", STRUT + "$-$"), "mutedtext", pos="left")
    if xname:
        words(c, (x0 + x1) / 2, y0 - (0.78 if xticks else 0.32), xname)
    if yname:
        words(c, x0 - 0.1, y1 + 0.28, yname, pos="right")
    return at


def level(c, x0, x1, y, over="", under="", colour="ink", width=1.8, dash="solid"):
    """A level of energy with words over it and under it."""
    c.segment((x0, y), (x1, y), color=colour, width=width, dash=dash)
    if over:
        words(c, (x0 + x1) / 2, y + 0.26, over, colour)
    if under:
        words(c, (x0 + x1) / 2, y - 0.26, under, colour)


def rise(c, x, y0, y1, text, colour="ink", side="right", both=True, gap=0.12):
    """A height between two levels, with its number beside it."""
    c.arrow((x, y0), (x, y1), color=colour, width=0.9, both=both)
    words(c, x + (gap if side == "right" else -gap), (y0 + y1) / 2, text, colour, pos=side)


def ring(n, x, y, side, turn=None):
    """The corners of a flat ring of n equal sides round the point (x, y). Without turn the lowest side is level."""
    r = side / 2 / math.sin(math.pi / n)
    a = -90 + 180 / n if turn is None else turn
    return [(x + r * math.cos(math.radians(a + 360 * k / n)), y + r * math.sin(math.radians(a + 360 * k / n))) for k in range(n)]


def bones(c, points, bonds, colour="ink", width=1.4, dots=0.0):
    """Plain lines between corners. dots is the radius of a small disc at each corner."""
    for i, j in bonds:
        c.segment(points[i], points[j], color=colour, width=width)
    if dots:
        for p in points:
            c.circle(p, dots, fill=colour, color=colour, width=0.5)


def closed(n, start=0):
    return [(start + k, start + (k + 1) % n) for k in range(n)]


def straw(c, p, q, cut=(0.0, 0.0), wide=0.2, layer=2):
    """A paper straw from p to q, shorter by cut at the two ends."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]]) * wide / 2
    a, b = p + cut[0] * u, q - cut[1] * u
    c.polygon([a + n, b + n, b - n, a - n], fill=tint(STRAW, 0.45), color=STRAW, width=0.8, layer=layer)
    for t in np.arange(0.12, 0.95, 0.16):
        m = a + t * (b - a)
        c.segment(m + n - 0.05 * u, m - n + 0.05 * u, color=STRAW, width=0.8, layer=layer)


def wire(c, corner, p, q, reach=0.4, width=2.0):
    """The wire of a joint: from the straw toward p round the corner into the straw toward q."""
    o, p, q = (np.asarray(v, float) for v in (corner, p, q))
    a, b = (o + reach * (v - o) / np.linalg.norm(v - o) for v in (p, q))
    e, f = o + 0.25 * (a - o), o + 0.25 * (b - o)
    t = np.linspace(0, 1, 10)[:, None]
    c.path(np.vstack([a, (1 - t) ** 2 * e + 2 * t * (1 - t) * o + t ** 2 * f, b]), color=WIRE, width=width)


def straws(c, points, cut=0.26, wide=0.2, close=True):
    """A ring (or an open chain) of straws, with a wire in each corner."""
    n = len(points)
    sides = [(k, (k + 1) % n) for k in range(n if close else n - 1)]
    for i, j in sides:
        straw(c, points[i], points[j], (cut if close or i else 0.0, cut if close or j < n - 1 else 0.0), wide)
    for k in range(n):
        if close or 0 < k < n - 1:
            wire(c, points[k], points[k - 1], points[(k + 1) % n])


def bar(c, x0, x1, y0, y1, colour, text="", k=0.45, over=0.24, width=0.8):
    """A bar that stands on y0, with a number over it."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(colour, k), color=colour, width=width)
    if text:
        words(c, (x0 + x1) / 2, y1 + over, text)


def bond_letters(c, p, text, r=0.24, colour="ink"):
    """The letters of an atom on a white spot, so that a bond ends before them."""
    c.circle(p, r, n=40, fill="white", color=None)
    words(c, p[0], p[1], text, colour)


def balls(c, atoms, bonds, turn, tilt, scale, at, dashes=(), marked=()):
    """Balls and sticks from plain places in angstroms, turned and tilted, as in interactive/. dashes are pairs of atoms with a dashed
    line, marked are atoms with a ring round them."""
    places = np.array([a[1:] for a in atoms], float)
    size = [models.radius(a[0]) for a in atoms]
    spot = [models._place(p, turn, tilt, at, scale) for p in places]
    parts = []
    for i, j in bonds:
        d = np.linalg.norm(places[j] - places[i])
        u, v = (tuple(models._place(places[i] + s * (places[j] - places[i]), turn, tilt, at, scale)[0]) for s in (size[i] / d, 1 - size[j] / d))
        parts.append(((spot[i][1] + spot[j][1]) / 2, lambda u=u, v=v: c.segment(u, v, color="ink", width=1.1)))
    for i, j in dashes:
        parts.append((min(spot[i][1], spot[j][1]) - 0.01, lambda i=i, j=j: c.segment(tuple(spot[i][0]), tuple(spot[j][0]), color="#BE123C", width=1.1, dash="dashed")))
    for i, (p, z, f) in enumerate(spot):
        r = scale * f * size[i]
        hidden = any(k != i and spot[k][1] > z and np.linalg.norm(spot[k][0] - p) < scale * spot[k][2] * size[k] + 0.4 * r for k in range(len(atoms)))
        parts.append((z, lambda i=i, p=p, r=r, hidden=hidden: elements.atom(c, p, atoms[i][0], r, "none" if hidden else "symbol")))
        if i in marked:
            parts.append((z + 0.01, lambda p=p, r=r: c.circle(p, r + 0.05, color="#B45309", width=1.5)))
    c.fixed = 1.0
    models._paint(parts)


__all__ = ["BACK", "CENTRE", "FILL", "FREE", "FULL", "GREY", "IN", "LARGE_RING", "OUT", "POINT", "SMALL_RING", "STRAW", "STRUT", "WIRE", "axes", "balls", "bar", "blank", "bond_letters",
           "bones", "box", "card", "closed", "figure", "frame", "hook", "level", "lines", "link", "math", "model", "np", "page", "ring", "rise", "straw", "straws", "tint",
           "wire", "words"]
