"""Shared by the figures of B2, Chapter 2: the colours of start and product, of Q and K', and a few drawings."""

import math

from _b2 import GREY, RIGHT, STRUT, WRONG, cross, hook, page
from _b2_numbers import BODY, RED, ROOM, STEPS, R, step
from _b2_plot import FINE, INK, Plot, card, number, rect, words
from chb.figlib import BACK, FILL, FULL, figure, tint

START, PRODUCT, THIRD, LAST = "#A16207", "#0E7490", "#4D7C0F", "#7C3AED"     # A, B, C, D
QUOTIENT, REST = "#B45309", "#0F6868"                                       # Q and K'
WATER = "#60A5FA"
WARM, COOL = R * BODY, R * ROOM                                              # RT in kJ/mol


def near(x, y, digits):
    assert round(x, digits) == y, (x, y)


near(WARM, 2.579, 3)
near(COOL, 2.479, 3)


def slope(standard, q, rt=WARM):
    return standard + rt * math.log(q)


def model(c, x, y, said="invented", pos="left"):
    words(c, x, y, said, GREY, pos=pos)


def ball(c, x, y, ink, full=True, r=0.13):
    c.circle((x, y), r, fill=tint(ink, 0.25) if full else "white", color=ink, width=1.2)


def flask(c, x, y, h=2.4, liquid=0.5, w=1.15):
    """A conical flask with the middle of its foot at (x, y)."""
    n, top = 0.26, y + h
    neck = y + 0.68 * h
    k = liquid * h / (neck - y)
    side = w + (n - w) * k
    c.polygon([(x - w, y), (x + w, y), (x + side, y + liquid * h), (x - side, y + liquid * h)], fill=tint(WATER, 0.72), color=None, layer=BACK)
    c.path([(x - n - 0.08, top), (x - n, top - 0.08), (x - n, neck), (x - w, y + 0.12), (x - w + 0.12, y), (x + w - 0.12, y), (x + w, y + 0.12), (x + n, neck),
            (x + n, top - 0.08), (x + n + 0.08, top)], color=INK, width=1.3)
    c.segment((x - side, y + liquid * h), (x + side, y + liquid * h), color=WATER, width=1.2)


def beaker(c, x, y, w, h, level, fill=0.72):
    """A beaker from x to x + w with its foot at y."""
    rect(c, x, y, x + w, y + level, tint(WATER, fill), None, layer=BACK)
    c.segment((x, y + level), (x + w, y + level), color=WATER, width=1.2)
    c.path([(x - 0.1, y + h), (x, y + h - 0.12), (x, y), (x + w, y), (x + w, y + h - 0.12), (x + w + 0.1, y + h)], color=INK, width=1.3)


def tub(c, x, y, w, h, level):
    """A tub from x to x + w with its foot at y, with a hole in the floor at the right."""
    hole = x + w - 0.55
    rect(c, x, y, x + w, y + level, tint(WATER, 0.6), None, layer=BACK)
    c.segment((x, y + level), (x + w, y + level), color="#2563EB", width=1.2)
    c.path([(x, y + h), (x, y), (hole - 0.15, y), (hole - 0.15, y - 0.35)], color=INK, width=1.8)
    c.path([(x + w, y + h), (x + w, y), (hole + 0.15, y), (hole + 0.15, y - 0.35)], color=INK, width=1.8)
    return hole


def scale(c, x0, x1, y, low, high, every=1, numbers=True):
    """A line of powers of ten from 10^low to 10^high. Gives the place of a number on it."""
    def at(v):
        return x0 + (math.log10(v) - low) / (high - low) * (x1 - x0)

    c.segment((x0, y), (x1, y), color=INK, width=0.9)
    for k in range(low, high + 1):
        u = at(10.0**k)
        c.segment((u, y - 0.09), (u, y + 0.09), color=INK, width=0.7)
        if numbers and (k - low) % every == 0:
            words(c, u, y - 0.38, {0: "1", 1: "10", 2: "100", -1: "0.1", -2: "0.01"}.get(k, f"$10^{{{k}}}$"), size=FINE, tick=True)
    return at


def disc(c, x, y, r=0.13):
    c.circle((x, y), r, fill=QUOTIENT, color=QUOTIENT, width=1.0)


def bar(c, x, y, h=0.32):
    c.segment((x, y - h), (x, y + h), color=REST, width=3.0)


__all__ = ["BACK", "BODY", "COOL", "FILL", "FINE", "FULL", "GREY", "INK", "LAST", "PRODUCT", "QUOTIENT", "R", "RED", "REST", "RIGHT", "ROOM", "START", "STEPS",
           "STRUT", "THIRD", "WARM", "WATER", "WRONG", "Plot", "ball", "bar", "beaker", "card", "cross", "disc", "figure", "flask", "hook", "math", "model", "near",
           "number", "page", "rect", "scale", "slope", "step", "tint", "tub", "words"]
