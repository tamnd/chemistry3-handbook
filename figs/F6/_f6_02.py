"""Shared by the figures of F6, Chapter 2: the still with one arm, a glass of water, a scale, rings and coins, cards and rows of
words, and the density of an alloy. All places are in centimetres.

    page(c, FULL, 3.0)                              the canvas
    still(c, 3, 1, 1.2)                             furnace, pot, head, arm and flask; gives the places of the parts
    scale(c, 4, 0.5, "0.00 g")                      a pocket scale; gives the height of its plate
    glass(c, 4, 1.4, 2.2, 2.6, 1.9)                 a glass with water up to 1.9 cm
    alloy(0.75, "Ag")                               the density of 75 percent gold with silver, in g/cm3
"""

import math
import random

from _f6 import GREY, INK, SLIP, SOURCE, STRUT, TODAY, WOOD, canvas, chair, dot, land, span, strip, tint, today, when

from chb.figlib import FULL, WIDE, figure, particles
from chb.figlib import physics as ph

GOLD, SILVER, COPPER, PYRITE, BRASS, TUNGSTEN = "#D4A017", "#94A3B8", "#B4532A", "#B59F3B", "#C9A94A", "#64748B"
WATER, FIRE, CLAY, BRICK, GLASS = "#3B82C4", "#D9480F", "#B9785A", "#A65F46", "#475569"
# the four kinds of work, each with a colour and with a form, so that the figure reads in grey too
KINDS = {"craft": ("#1D4ED8", 4), "medicine": ("#0F6868", 30), "hope": ("#7C3AED", 3), "business": ("#B45309", 5)}
DENSITY = {"Au": 19.3, "Ag": 10.5, "Cu": 8.93}        # g/cm3, the values that the chapter prints
W = 2.54 * FULL

page = canvas


def ch(species):
    """A formula inside the words of a figure."""
    return f"${particles.tex(species)}$"


def say(c, x, y, words, pos="center", color=INK, size="footnotesize", lead=0.42):
    """Words on one or several lines. words is a string or a list of strings; y is the height of the first line."""
    for k, line in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - k * lead), STRUT + line, pos=pos, gap=0, color=color, size=size)


def mid(c, x, y, words, color=INK, size="footnotesize", lead=0.42):
    """Lines of words with their middle at (x, y)."""
    words = [words] if isinstance(words, str) else words
    say(c, x, y + (len(words) - 1) * lead / 2, words, color=color, size=size, lead=lead)


def card(c, x0, y0, x1, y1, colour=GREY, k=0.94, width=0.8, r=0.1, **kw):
    c.rounded_rect(x0, y0, x1, y1, r, color=colour, width=width, fill=tint(colour, k), **kw)


def mark(c, x, y, kind, r=0.16):
    """The mark of one kind of work: square for craft, circle for medicine, triangle for hope, pentagon for business."""
    colour, n = KINDS[kind]
    start = math.pi / 4 if n == 4 else math.pi / 2
    c.polygon([(x + r * math.cos(start + 2 * math.pi * i / n), y + r * math.sin(start + 2 * math.pi * i / n)) for i in range(n)],
              color=colour, fill=colour, width=0.6)


def alloy(share, other):
    """The density of an alloy that has the mass share of gold; the volumes add."""
    return 1 / (share / DENSITY["Au"] + (1 - share) / DENSITY[other])


def flames(c, x0, x1, y, h=0.6, n=4):
    """A row of flames from x0 to x1 with the foot at y."""
    step = (x1 - x0) / n
    for k in range(n):
        x, t = x0 + (k + 0.5) * step, h * (0.75 + 0.25 * ((k * 7) % 3) / 2)
        for s, col in ((1.0, FIRE), (0.55, "#F59F00")):
            c.polygon([(x - 0.45 * step * s, y), (x - 0.4 * step * s, y + 0.35 * t * s), (x - 0.1 * step * s, y + t * s),
                       (x + 0.12 * step * s, y + 0.62 * t * s), (x + 0.42 * step * s, y + 0.4 * t * s), (x + 0.42 * step * s, y)],
                      color=None, fill=tint(col, 0.25))


def lump(c, x, y, r, colour, seed=1, flat=0.8, k=0.35, edge=None, n=9):
    """One piece of stone: a polygon with uneven corners."""
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        a, q = 2 * math.pi * (i + 0.5 * rnd.random()) / n, r * (0.8 + 0.3 * rnd.random())
        pts.append((x + q * math.cos(a), y + flat * q * math.sin(a)))
    c.polygon(pts, color=edge or colour, fill=tint(colour, k), width=0.8)


def smooth(points, n=10):
    """A soft line through points (Catmull and Rom)."""
    p, out = [points[0], *points, points[-1]], []
    for a, b, d, e in zip(p, p[1:], p[2:], p[3:], strict=False):
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * b[i] + (d[i] - a[i]) * t + (2 * a[i] - 5 * b[i] + 4 * d[i] - e[i]) * t * t
                                    + (3 * b[i] - a[i] - 3 * d[i] + e[i]) * t ** 3) for i in (0, 1)))
    return [*out, points[-1]]


def round_body(c, half, x, y, s, colour, k=0.7, width=1.2):
    """A body that turns round its axis, from its half profile [(radius, height), ...]."""
    line = smooth(half)
    c.polygon([(x + s * u, y + s * v) for u, v in line] + [(x - s * u, y + s * v) for u, v in reversed(line)], color=colour,
              fill=tint(colour, k), width=width)


POT = ((0.05, 0.0), (0.6, 0.1), (0.86, 0.55), (0.7, 1.05), (0.36, 1.32), (0.34, 1.6))
HEAD = ((0.4, 0.0), (0.72, 0.16), (0.8, 0.5), (0.58, 0.95), (0.12, 1.2), (0.0, 1.21))
FLASK = ((0.05, 0.0), (0.42, 0.08), (0.58, 0.45), (0.42, 0.86), (0.17, 1.06), (0.16, 1.5))


def still(c, x, y, s=1.0, colour=COPPER, fire=True):
    """An old still with one arm: a furnace of bricks with its foot at (x, y), a pot in it, a head, an arm down to the right, and a
    flask on a block. No filling is drawn. Gives the places of the parts."""
    p = lambda u, v: (x + s * u, y + s * v)
    round_body(c, POT, x, y + 1.3 * s, s, CLAY, 0.55)
    c.polygon([p(-1.15, 0), p(1.15, 0), p(1.0, 1.75), p(-1.0, 1.75)], color=BRICK, fill=tint(BRICK, 0.72), width=1.1)
    for i, v in enumerate((0.35, 0.7, 1.05, 1.4)):
        w = 1.15 - 0.15 * v / 1.75
        c.segment(p(-w, v), p(w, v), color=BRICK, width=0.45)
        for u in (-0.8, -0.25, 0.3, 0.85) if i % 2 else (-0.55, 0.0, 0.55):
            c.segment(p(u, v), p(u, v + 0.35), color=BRICK, width=0.45)
    door = [p(-0.42, 0), p(-0.42, 0.45)] + [p(0.42 * math.cos(a), 0.45 + 0.32 * math.sin(a)) for a in
                                          (math.pi * (1 - i / 14) for i in range(15))] + [p(0.42, 0)]
    c.polygon(door, color=BRICK, fill="#2B1B14", width=1.0)
    if fire:
        flames(c, x - 0.36 * s, x + 0.36 * s, y, 0.55 * s, 3)
    arm = [p(0.7, 3.27), p(2.62, 1.98), p(2.52, 1.84), p(0.62, 3.05)]
    c.polygon([p(2.1, 0), p(3.3, 0), p(3.3, 0.5), p(2.1, 0.5)], color=WOOD, fill=tint(WOOD, 0.7), width=1.0)
    c.polygon([p(-1.02, 1.62), p(1.02, 1.62), p(1.02, 1.78), p(-1.02, 1.78)], color=BRICK, fill=tint(BRICK, 0.6), width=1.0)
    round_body(c, FLASK, x + 2.68 * s, y + 0.5 * s, s, GLASS, 0.9, 1.0)
    c.polygon(arm, color=colour, fill=tint(colour, 0.6), width=1.1)
    round_body(c, HEAD, x, y + 2.86 * s, s, colour, 0.6)
    return {"fire": p(0, 0.25), "pot": p(-0.78, 2.05), "head": p(-0.7, 3.4), "arm": p(1.65, 2.6), "flask": p(3.2, 1.0),
            "furnace": p(-1.05, 1.0), "pot right": p(0.62, 2.3), "head right": p(0.5, 3.8)}


def glass(c, x, y, w, h, level, colour=WATER):
    """A glass in section: its floor with the middle at (x, y), w wide and h high, with water up to level."""
    a, b, t = x - w / 2, x + w / 2, 0.07
    if level:
        c.polygon([(a, y), (b, y), (b, y + level), (a, y + level)], color=None, fill=tint(colour, 0.75))
        c.segment((a, y + level), (b, y + level), color=colour, width=1.0)
    c.polygon([(a - t, y + h), (a - t, y - t), (b + t, y - t), (b + t, y + h), (b, y + h), (b, y), (a, y), (a, y + h)], color=GLASS,
              fill="#DCE5EC", width=0.7)


def scale(c, x, y, words, w=2.9, h=0.8):
    """A pocket scale with its foot at (x, y): a flat body with a window for the number, and a plate. Gives the height of the plate."""
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.12, color=GLASS, width=1.1, fill="#E5E7EB")
    c.rounded_rect(x - 0.36 * w, y + 0.14, x + 0.36 * w, y + h - 0.14, 0.05, color=GLASS, width=0.6, fill="#ECF7E4")
    c.text((x, y + h / 2), STRUT + words, size="footnotesize")
    c.polygon([(x - 0.42 * w, y + h), (x + 0.42 * w, y + h), (x + 0.42 * w, y + h + 0.12), (x - 0.42 * w, y + h + 0.12)], color=GLASS,
              fill="#CBD5E1", width=0.8)
    return y + h + 0.12


def ring(c, x, y, r=0.45, colour=GOLD, thick=0.26):
    """A finger ring, seen a little from above."""
    e = lambda q, k: [(x + q * math.cos(t), y + k * q * math.sin(t)) for t in (2 * math.pi * i / 72 for i in range(73))]
    c.polygon(e(r, 0.8), color=colour, fill=tint(colour, 0.35), width=1.1)
    c.polygon(e(r * (1 - thick), 0.76), color=colour, fill="white", width=1.0)


def coin(c, x, y, r=0.45, colour=SILVER, turn=0.28, h=0.12):
    """A coin that hangs on its edge, seen from the side a little turned."""
    e = lambda dx: [(x + dx + turn * r * math.cos(t), y + r * math.sin(t)) for t in (2 * math.pi * i / 60 for i in range(60))]
    c.polygon(e(h), color=colour, fill=tint(colour, 0.35), width=0.9)
    c.polygon(e(0), color=GLASS, fill=tint(colour, 0.7), width=0.9)


def plane(c, box, xr, yr, xticks, yticks, xname, yname):
    """Two axes round a box (x0, y0, x1, y1) with ticks and names. Gives the function that turns a pair of values into a place."""
    x0, y0, x1, y1 = box
    at = lambda u, v: (x0 + (x1 - x0) * (u - xr[0]) / (xr[1] - xr[0]), y0 + (y1 - y0) * (v - yr[0]) / (yr[1] - yr[0]))
    for v in yticks:
        c.segment((x0, at(0, v)[1]), (x1, at(0, v)[1]), color="#D8DDE3", width=0.5)
        c.text((x0 - 0.12, at(0, v)[1]), STRUT + f"{v}", pos="left", gap=0, size="footnotesize")
    for u in xticks:
        c.segment((at(u, 0)[0], y0), (at(u, 0)[0], y0 - 0.1), color=INK, width=0.8)
        c.text((at(u, 0)[0], y0 - 0.32), STRUT + f"{u}", size="footnotesize")
    c.segment((x0, y0), (x1, y0), color=INK, width=1.0)
    c.segment((x0, y0), (x0, y1), color=INK, width=1.0)
    c.text(((x0 + x1) / 2, y0 - 0.8), STRUT + xname, size="footnotesize")
    c.text((x0 - 0.5, y1 + 0.35), STRUT + yname, pos="right", gap=0, size="footnotesize")
    return at


def curve(c, points, color, width=1.6, dash="solid"):
    c.path(points, color=color, width=width, dash=dash)


__all__ = ["BRASS", "BRICK", "CLAY", "COPPER", "DENSITY", "FIRE", "FULL", "GLASS", "GOLD", "GREY", "INK", "KINDS", "PYRITE", "SILVER", "SLIP",
           "SOURCE", "STRUT", "TODAY", "TUNGSTEN", "W", "WATER", "WIDE", "WOOD", "alloy", "card", "ch", "chair", "coin", "curve", "dot",
           "figure", "flames", "glass", "land", "lump", "mark", "math", "mid", "page", "ph", "plane", "random", "ring", "round_body", "say", "scale",
           "smooth", "span", "still", "strip", "tint", "today", "when"]
