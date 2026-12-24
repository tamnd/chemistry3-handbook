"""Shared by the figures of F6, Chapter 3: a glass, a pot with a tree, a leaf, flames, a balance, letters for done, seen and thought,
cards and rows of words. All places are in centimetres.

    canvas(c, FULL, 3.0)                            the canvas
    letter(c, 1, 2, "D")                            the disc with the letter D, S or T
    tree(c, 3, 1, 1.0, big=True)                    a small tree with its foot at (3, 1)
    pot(c, 3, 0.5, 2.4, 1.4)                        a pot of earth with the middle of its floor at (3, 0.5)
    glass(c, 4, 1.4, 2.2, 2.6, 1.9)                 a glass with liquid up to 1.9 cm
"""

import math
import random

from _f6 import CREAM, GREY, INK, SLIP, SOURCE, STRUT, TODAY, WOOD, canvas, chair, dot, page, strip, tint, today

from chb.figlib import FULL, WIDE, figure, particles

WATER, FIRE, CLAY, EARTH, GLASS, LEAF = "#3B82C4", "#D9480F", "#B9785A", "#7A5230", "#475569", "#3F7D34"
RED, VIOLET, BLUE, GREEN = "#D1315B", "#7A4FA3", "#4B63C6", "#2F8F6B"        # a dye from a plant, in a drawing
W = 2.54 * FULL
# done, seen, thought: a colour and a letter, so that the figure reads in grey too
KINDS = {"D": ("#1D4ED8", "done"), "S": ("#0F6868", "seen"), "T": ("#B45309", "thought")}
LB = 0.45359237                                     # one pound in kilograms
GAIN = 169 + 3 / 16 - 5                             # what the willow gained, in pounds
assert abs(GAIN - 164.1875) < 1e-9


def ch(species):
    """A formula inside the words of a figure."""
    return f"${particles.tex(species)}$"


def say(c, x, y, words, pos="center", color=INK, size="footnotesize", lead=0.42):
    """Words on one or several lines. words is a string or a list of strings; y is the height of the first line."""
    for k, line in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - k * lead), STRUT + line, pos=pos, gap=0, color=color, size=size)


def mid(c, x, y, words, color=INK, size="footnotesize", lead=0.42, pos="center"):
    """Lines of words with their middle at (x, y)."""
    words = [words] if isinstance(words, str) else words
    say(c, x, y + (len(words) - 1) * lead / 2, words, pos=pos, color=color, size=size, lead=lead)


def card(c, x0, y0, x1, y1, colour=GREY, k=0.94, width=0.8, r=0.1, **kw):
    c.rounded_rect(x0, y0, x1, y1, r, color=colour, width=width, fill=tint(colour, k), **kw)


def letter(c, x, y, kind, r=0.21):
    """The disc with the letter of one kind of words. With kind "?" it is empty."""
    colour = KINDS[kind][0] if kind in KINDS else GREY
    c.circle((x, y), r, color=colour, fill=tint(colour, 0.82) if kind in KINDS else "white", width=1.0)
    if kind in KINDS:
        c.text((x, y), STRUT + r"\textbf{" + kind + "}", color=colour, size="footnotesize")


def key(c, x, y, step=2.6):
    """The three letters with their words in one row."""
    for k, (kind, (colour, word)) in enumerate(KINDS.items()):
        letter(c, x + k * step, y, kind)
        say(c, x + k * step + 0.35, y, word, pos="right", color=colour)


def flames(c, x0, x1, y, h=0.6, n=4):
    """A row of flames from x0 to x1 with the foot at y."""
    step = (x1 - x0) / n
    for k in range(n):
        x, t = x0 + (k + 0.5) * step, h * (0.75 + 0.25 * ((k * 7) % 3) / 2)
        for s, col in ((1.0, FIRE), (0.55, "#F59F00")):
            c.polygon([(x - 0.45 * step * s, y), (x - 0.4 * step * s, y + 0.35 * t * s), (x - 0.1 * step * s, y + t * s),
                       (x + 0.12 * step * s, y + 0.62 * t * s), (x + 0.42 * step * s, y + 0.4 * t * s), (x + 0.42 * step * s, y)],
                      color=None, fill=tint(col, 0.25))


def smooth(points, n=10):
    """A soft line through points (Catmull and Rom)."""
    p, out = [points[0], *points, points[-1]], []
    for a, b, d, e in zip(p, p[1:], p[2:], p[3:], strict=False):
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * b[i] + (d[i] - a[i]) * t + (2 * a[i] - 5 * b[i] + 4 * d[i] - e[i]) * t * t
                                    + (3 * b[i] - a[i] - 3 * d[i] + e[i]) * t ** 3) for i in (0, 1)))
    return [*out, points[-1]]


def puff(c, x, y, h=1.6, s=0.28, colour=GREY, width=1.4):
    """A line of smoke that rises from (x, y)."""
    c.path(smooth([(x, y), (x + s, y + 0.25 * h), (x - 0.6 * s, y + 0.5 * h), (x + s, y + 0.75 * h), (x + 0.2 * s, y + h)]), color=colour, width=width)


def stick(c, x0, y0, x1, y1, r=0.24, colour=WOOD, k=0.45):
    """A piece of wood from (x0, y0) to the cut end at (x1, y1)."""
    a = math.atan2(y1 - y0, x1 - x0)
    n = (-r * math.sin(a), r * math.cos(a))
    c.polygon([(x0 + n[0], y0 + n[1]), (x1 + n[0], y1 + n[1]), (x1 - n[0], y1 - n[1]), (x0 - n[0], y0 - n[1])], color=colour, fill=tint(colour, k), width=1.1)
    for q, f in ((1.0, 0.75), (0.55, 0.6)):
        c.polygon([(x1 + 0.45 * q * r * math.cos(t) * math.cos(a) - q * r * math.sin(t) * math.sin(a),
                    y1 + 0.45 * q * r * math.cos(t) * math.sin(a) + q * r * math.sin(t) * math.cos(a)) for t in (2 * math.pi * i / 40 for i in range(40))],
                  color=colour, fill=tint(colour, f), width=0.9)


def leaf(c, x, y, a=0.6, s=0.5, colour=LEAF, k=0.45, width=0.7):
    """One leaf with its foot at (x, y), turned by the angle a."""
    pts = [(0, 0), (0.3, 0.2), (0.65, 0.18), (1, 0), (0.65, -0.18), (0.3, -0.2)]
    c.polygon([(x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a))) for u, v in pts],
              color=colour, fill=tint(colour, k), width=width)


def tree(c, x, y, s=1.0, big=True):
    """A willow with its foot at (x, y): a trunk, branches and hanging leaves. A small one is a rod with six leaves."""
    if not big:
        c.segment((x, y), (x, y + 1.1 * s), color=WOOD, width=2.4)
        for v, a in ((0.55, 0.5), (0.6, 2.6), (0.85, 0.6), (0.9, 2.5), (1.1, 1.2), (1.1, 1.95)):
            leaf(c, x, y + v * s, a, 0.38 * s)
        return
    c.polygon([(x - 0.2 * s, y), (x + 0.2 * s, y), (x + 0.12 * s, y + 1.3 * s), (x - 0.12 * s, y + 1.3 * s)], color=WOOD, fill=tint(WOOD, 0.4), width=1.0)
    for d, top in ((-1.15, 1.7), (-0.75, 2.2), (-0.25, 2.5), (0.3, 2.45), (0.8, 2.15), (1.15, 1.7)):
        path = smooth([(x, y + 1.15 * s), (x + 0.55 * d * s, y + top * s), (x + d * s, y + (top - 0.3) * s), (x + 1.12 * d * s, y + (top - 1.0) * s)], 8)
        c.path(path, color=WOOD, width=1.2)
        for i, (u, v) in enumerate(path[6:]):
            leaf(c, u, v, -math.pi / 2 + (0.6 if i % 2 else -0.6), 0.33 * s, k=0.4 if i % 3 else 0.6, width=0.45)


def pot(c, x, y, w=2.4, h=1.4, earth=True, plate=False):
    """A pot of clay with earth in it. Gives the height of the earth."""
    c.polygon([(x - 0.38 * w, y), (x + 0.38 * w, y), (x + 0.5 * w, y + h), (x - 0.5 * w, y + h)], color=CLAY, fill=tint(CLAY, 0.55), width=1.2)
    c.polygon([(x - 0.54 * w, y + h - 0.12), (x + 0.54 * w, y + h - 0.12), (x + 0.54 * w, y + h + 0.1), (x - 0.54 * w, y + h + 0.1)], color=CLAY, fill=tint(CLAY, 0.4), width=1.0)
    if earth:
        c.polygon([(x - 0.46 * w, y + h + 0.1), (x + 0.46 * w, y + h + 0.1), (x + 0.3 * w, y + h + 0.22), (x - 0.3 * w, y + h + 0.22)], color=EARTH, fill=tint(EARTH, 0.35), width=0.8)
    return y + h + 0.2


def glass(c, x, y, w, h, level, colour=WATER, k=0.75):
    """A glass in section: its floor with the middle at (x, y), w wide and h high, with a liquid up to level."""
    a, b, t = x - w / 2, x + w / 2, 0.06
    if level:
        c.polygon([(a, y), (b, y), (b, y + level), (a, y + level)], color=None, fill=tint(colour, k))
        c.segment((a, y + level), (b, y + level), color=colour, width=1.0)
    c.polygon([(a - t, y + h), (a - t, y - t), (b + t, y - t), (b + t, y + h), (b, y + h), (b, y), (a, y), (a, y + h)], color=GLASS,
              fill="#DCE5EC", width=0.7)


def grain(c, x, y, r, colour, seed, k=0.4, n=8):
    """One grain with uneven corners."""
    rnd = random.Random(seed)
    c.polygon([(x + r * (0.8 + 0.3 * rnd.random()) * math.cos(2 * math.pi * (i + 0.4 * rnd.random()) / n),
                y + r * (0.8 + 0.3 * rnd.random()) * math.sin(2 * math.pi * i / n)) for i in range(n)], color=colour, fill=tint(colour, k), width=0.7)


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


def arrow(c, a, b, color=INK, width=1.3):
    c.path([a, b], color=color, width=width, arrow="->")


__all__ = ["BLUE", "CLAY", "CREAM", "EARTH", "FIRE", "FULL", "GAIN", "GLASS", "GREEN", "GREY", "INK", "KINDS", "LB", "LEAF", "RED", "SLIP", "SOURCE",
           "STRUT", "TODAY", "VIOLET", "W", "WATER", "WIDE", "WOOD", "arrow", "canvas", "card", "ch", "chair", "dot", "figure", "flames", "glass",
           "grain", "key", "leaf", "letter", "math", "mid", "page", "plane", "pot", "puff", "random", "say", "smooth", "stick", "strip", "tint",
           "today", "tree"]
