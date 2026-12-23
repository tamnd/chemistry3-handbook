"""Shared by the second half of Chapter 13 of E1: faces, people, bottles, a lock, and twenty tests of a cream that does nothing."""

import math
import random

from _e1_label import STRUT

from chb.figlib import FILL, tint

YES, NO = "#0F6868", "#6B7280"
ASKED = 20

# How many of 20 people say yes to a cream that does nothing. A computer threw the coins, and figure.js of twenty-people-again has the same numbers.
TESTS = (11, 15, 7, 9, 5, 9, 14, 11, 10, 10, 9, 10, 9, 13, 9, 11, 11, 9, 11, 12)
_coin = random.Random(1)
assert TESTS == tuple(sum(_coin.random() < 0.5 for _ in range(ASKED)) for _ in range(20)) and sum(TESTS) == 205
assert sum(t >= 13 for t in TESTS) == 3


def curve(c, x, y, rx, ry, a0, a1, n=24, **kw):
    """A part of an ellipse round (x, y), from the angle a0 to a1, in degrees."""
    pts = [(x + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)), y + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
    c.path(pts, **kw)


def face(c, x, y, r, yes):
    """A face: teal with a smile, or white with a straight mouth. The mouth says it too, and not only the colour."""
    c.circle((x, y), r, color=YES if yes else NO, width=1.0, fill=tint(YES, 0.65) if yes else "white", layer=FILL)
    for s in (-1, 1):
        c.circle((x + s * 0.36 * r, y + 0.25 * r), 0.1 * r, color="ink", width=0.4, fill="ink")
    if yes:
        curve(c, x, y - 0.05 * r, 0.52 * r, 0.52 * r, 205, 335, color="ink", width=1.0)
    else:
        c.segment((x - 0.42 * r, y - 0.38 * r), (x + 0.42 * r, y - 0.38 * r), color="ink", width=1.0)


def person(c, x, y, h, colour="#1D4ED8", reach=0):
    """A person from a head and a coat, with the feet at (x, y). reach is -1 or 1 for an arm to the left or the right."""
    r = 0.15 * h
    c.circle((x, y + h - r), r, color=colour, width=0.9, fill=tint(colour, 0.6), layer=FILL)
    c.path([(x - 0.09 * h, y + 0.68 * h), (x + 0.09 * h, y + 0.68 * h), (x + 0.2 * h, y + 0.2 * h), (x - 0.2 * h, y + 0.2 * h)], closed=True, color=colour,
           width=0.9, fill=tint(colour, 0.6), layer=FILL)
    for s in (-1, 1):
        c.segment((x + s * 0.08 * h, y + 0.2 * h), (x + s * 0.08 * h, y), color=colour, width=1.6)
        end = (x + s * 0.36 * h, y + 0.62 * h) if s == reach else (x + s * 0.24 * h, y + 0.36 * h)
        c.segment((x + s * 0.09 * h, y + 0.62 * h), end, color=colour, width=1.6)


def bottle(c, x, y, w, h, colour, words=(), lid=True, spray=False, example=True, step=0.42, top=None):
    """An invented bottle with the lower left corner at (x, y), and lines of words on it from the height `top` down."""
    if lid:
        c.path([(x + 0.34 * w, y + h), (x + 0.66 * w, y + h), (x + 0.66 * w, y + h + 0.14 * h), (x + 0.34 * w, y + h + 0.14 * h)], closed=True, color=colour,
               width=0.9, fill=tint(colour, 0.35))
        if spray:
            c.path([(x + 0.4 * w, y + h + 0.14 * h), (x + 0.6 * w, y + h + 0.14 * h), (x + 0.6 * w, y + h + 0.22 * h), (x + 0.22 * w, y + h + 0.22 * h),
                    (x + 0.22 * w, y + h + 0.17 * h), (x + 0.4 * w, y + h + 0.17 * h)], closed=True, color=colour, width=0.9, fill=tint(colour, 0.35))
    else:
        c.path([(x + 0.38 * w, y + h + 0.06 * h), (x + 0.38 * w, y + h), (x + 0.62 * w, y + h), (x + 0.62 * w, y + h + 0.06 * h)], color=colour, width=0.9)
    c.rounded_rect(x, y, x + w, y + h, 0.16, color=colour, width=1.1, fill=tint(colour, 0.92), layer=FILL)
    at = y + h - 0.35 if top is None else top
    for k, t in enumerate(words):
        c.text((x + w / 2, at - k * step), STRUT + t, pos="center", gap=0)
    if example:
        c.text((x + w / 2, y + 0.24), STRUT + "example", pos="center", gap=0, color="mutedtext")


def lock(c, x, y, s, colour="#8A6D00"):
    """A padlock, closed, with the middle of its body at (x, y)."""
    curve(c, x, y + 0.35 * s, 0.3 * s, 0.42 * s, 0, 180, color=colour, width=2.2)
    c.rounded_rect(x - 0.45 * s, y - 0.38 * s, x + 0.45 * s, y + 0.38 * s, 0.06, color=colour, width=1.0, fill=tint(colour, 0.45), layer=FILL)
    c.circle((x, y), 0.09 * s, color="ink", width=0.5, fill="ink")


__all__ = ["ASKED", "NO", "TESTS", "YES", "bottle", "curve", "face", "lock", "person"]
