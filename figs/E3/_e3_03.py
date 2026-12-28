"""Shared by the figures of Chapter 3 of E3: chains of carbon as zigzags, a fat molecule as a tuning fork, and stacks of forks.

A chain is drawn with bonds of one length and angles of 120 degrees. After a cis double bond the next turn goes the same way as the turn before it, so the chain
gets a bend of 60 degrees. After a trans double bond the turns go on as in a chain with single bonds only. In a real molecule the bend is smaller, because the
bonds beside the double bond turn a little; a chapter that needs the number takes it from a source. The canvas is in centimetres (_e3.page).
"""

import math

import numpy as np
from _e3 import AIR, FAT, FAT_LIGHT, FILL, GREY, INK, PROTEIN, SUGAR, WATER, bubble, drop, page, tint, words, zigzag
from _e3_02 import FINE, Plot, card, figures, group, head, rect, table, tie
from chb.figlib import BACK, FULL, figure
from chb.figlib.tikz import FILL as UNDER

STRAIGHT, BENT, TRANS = FAT, "#4D7C0F", "#6D28D9"      # a chain without a double bond, with a cis one, with a trans one
BACKBONE = "#1F2328"
BAR, BAR_LIGHT, DULL = "#5B3A29", "#8A5A3F", "#A08C80"      # chocolate: smooth, its shine, grey
HOT = "#B91C1C"
FORMS = (("I", 17.3), ("II", 23.3), ("III", 25.5), ("IV", 27.5), ("V", 33.8), ("VI", 36.3))      # wille1966, as in _e3_numbers.COCOA


def zig(start, bonds, axis=0.0, b=0.36, first=1, cis=()):
    """The corners of a chain. axis is the way it goes (degrees), first the side of the first bond, cis the numbers of the cis double bonds, counted from 1."""
    p = np.asarray(start, float)
    out, angle, turn = [p], axis + 30 * first, -60 * first
    for k in range(1, bonds + 1):
        p = p + b * np.array([math.cos(math.radians(angle)), math.sin(math.radians(angle))])
        out.append(p)
        if k in cis:
            turn = -turn                          # the same way as the turn before
        angle += turn
        turn = -turn
    return out


def second(c, p, q, side=1, gap=0.07, color=INK, width=1.6):
    """The second line of a double bond, a little shorter, on one side."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = (q - p) / np.linalg.norm(q - p)
    n = side * gap * np.array([-d[1], d[0]])
    c.segment(p + 0.12 * (q - p) + n, q - 0.12 * (q - p) + n, color=color, width=width)


def carbon(c, points, color=STRAIGHT, width=1.6, double=(), side=1, mark=INK):
    """A chain through its corners with double bonds at the given numbers."""
    c.path([tuple(p) for p in points], color=color, width=width)
    for k in double:
        c.segment(points[k - 1], points[k], color=mark, width=width + 0.6)
        second(c, points[k - 1], points[k], side, color=mark, width=width)


def rod(c, p, q, color=STRAIGHT, width=2.4):
    c.segment(p, q, color=color, width=width)


def fork(c, x, y, up=1, long=1.5, gap=0.16, lean=0.0, width=2.2, middle=BENT, outer=STRAIGHT, dot=True, kink=0.06):
    """A fat molecule as a tuning fork: the outer chains go one way (up=1) and the middle one goes the other way. (x, y) is the middle of the glycerol part.
    lean is how far (cm) an end of a chain of the length `long` lies to the side. The middle chain has a small bend half way."""
    s = up
    for d in (-gap, gap):
        rod(c, (x + d, y + 0.05 * s), (x + d + lean, y + s * long), outer, width)
    c.path([(x, y - 0.05 * s), (x - lean / 2 + kink, y - s * long / 2), (x - lean, y - s * long)], color=middle, width=width)
    c.segment((x - gap, y), (x + gap, y), color=BACKBONE, width=width + 0.4)
    if dot:
        c.circle((x, y), 0.055, color=None, fill=BACKBONE)


def melt(t, parts, width=1.0):
    """The share (0 to 1) that is still solid at the temperatures t for parts = ((share, melting point), ...), each part over a small range."""
    t = np.asarray(t, float)
    return sum(s / (1 + np.exp((t - m) / (0.35 * width))) for s, m in parts)


__all__ = ["AIR", "BACK", "BACKBONE", "BAR", "BAR_LIGHT", "BENT", "DULL", "FAT", "FAT_LIGHT", "FILL", "FINE", "FORMS", "FULL", "GREY", "HOT", "INK", "PROTEIN", "Plot", "STRAIGHT", "SUGAR",
           "TRANS", "UNDER", "WATER", "bubble", "carbon", "card", "drop", "figure", "figures", "fork", "group", "head", "math", "melt", "np", "page", "rect", "rod", "second", "table", "tie", "tint", "words", "zig", "zigzag"]
