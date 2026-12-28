"""Halves of alkenes for the figures of I3, Chapter 13: coloured balls with a double line between them, a metal with a half, and the square.

    alkene(c, (2, 2), "A", "B")                    # two halves with a double line
    carbene(c, (6, 2), "A")                        # the metal and its half
    square(c, (10, 2), ("M", "A", "B", "ring"))    # the corners from the upper left one, with the clock

A half has a sign and a colour, so that a picture reads in grey too. Run the file to check the numbers of the chapter.
"""

import csv
import math
import os

from _i3 import DISC, EDGE, GIFT, METAL, OTHER, say
from _i3_numbers import ROOT
from chb.figlib import tint

DATA = os.path.join(ROOT, "data", "I3", "chauvin-peaks", "extract")
HUE = {"A": GIFT, "B": "#B45309", "ring": "#0F766E", "R": "#0F766E", "R′": GIFT, "R″": "#B45309", "2": GIFT, "3": "#B45309", "5": "#0F766E"}


def hue_of(name, hue=None):
    return hue or HUE.get(name, METAL)


def half(c, p, name, hue=None, r=0.34, words=None, size="normalsize"):
    """One half of an alkene, or the metal when the name is M."""
    if name in ("M", "Mo", "Ru", "Pd"):
        c.circle(p, 1.12 * r, fill=DISC, color=EDGE, width=1.5)
        say(c, *p, words or name, size=size)
        return
    h = hue_of(name, hue)
    c.circle(p, r, fill=tint(h, 0.78), color=h, width=1.5)
    say(c, *p, name if words is None else words, size=size)


def between(c, p, q, lines=1, r=0.34, hue=EDGE, width=1.8, gap=0.06, dash="solid"):
    """One or two lines from ball to ball."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    for s in ((0,) if lines == 1 else (-gap, gap)):
        a = (p[0] + r * u[0] - s * u[1], p[1] + r * u[1] + s * u[0])
        b = (q[0] - r * u[0] - s * u[1], q[1] - r * u[1] + s * u[0])
        c.segment(a, b, color=hue, width=width, dash=dash)


def pair(c, p, q, a, b, lines=2, r=0.34, size="normalsize", hues=(None, None), words=(None, None)):
    between(c, p, q, lines, r)
    half(c, p, a, hues[0], r, words[0], size)
    half(c, q, b, hues[1], r, words[1], size)


def alkene(c, o, a, b, far=1.05, upright=False, **kw):
    d = far / 2
    p, q = ((o[0], o[1] + d), (o[0], o[1] - d)) if upright else ((o[0] - d, o[1]), (o[0] + d, o[1]))
    pair(c, p, q, a, b, **kw)
    return p, q


def carbene(c, o, a, far=1.05, upright=True, **kw):
    return alkene(c, o, "M", a, far, upright, **kw)


def square(c, o, corners, side=1.15, r=0.34, size="normalsize", dash=(), words=(None,) * 4, hues=(None,) * 4):
    """Four corners from the upper left one with the clock. dash has the numbers of the sides that break."""
    d = side / 2
    at = [(o[0] - d, o[1] + d), (o[0] + d, o[1] + d), (o[0] + d, o[1] - d), (o[0] - d, o[1] - d)]
    for k in range(4):
        between(c, at[k], at[(k + 1) % 4], 1, r, dash="dashed" if k in dash else "solid", hue=OTHER if k in dash else EDGE)
    for p, name, w, h in zip(at, corners, words, hues, strict=True):
        half(c, p, name, h, r, w, size)
    return at


def bar(c, x, y0, h, w, hue, words="", above=True, light=0.45):
    """An upright bar with its number."""
    if h > 0:
        c.polygon([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y0 + h), (x - w / 2, y0 + h)], fill=tint(hue, light), color=hue, width=1.1)
    else:
        c.segment((x - w / 2, y0), (x + w / 2, y0), color=hue, width=1.6)
    if words:
        say(c, x, y0 + h + 0.27, words)


def middle(x):
    """The share of the middle chain on the path pair by pair, when the part x of the pentene has changed."""
    u = 1 - 2 * x
    if u >= 1:
        return 1.0
    return 0.5 + (u - u * u) / (2 * math.log(1 / u)) if u > 1e-9 else 0.5


def rows(name="amounts.csv"):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def used(e):
    """The part of the propene that is used when ethene is held at the part e: x/(1 - x)^2 = 1/(2e)."""
    k = 1 / (2 * e)
    b = 2 + 1 / k
    return (b - math.sqrt(b * b - 4)) / 2


def check():
    for x, share in ((0.05, 92.7), (0.24, 69.1), (0.4, 55.0)):
        assert abs(100 * middle(x) - share) < 0.06, x
    for e, part in ((0.5, 0.382), (0.1, 0.642), (0.005, 0.905), (0.001, 0.956)):
        assert abs(used(e) - part) < 6e-4, e
    assert len(rows()) == 12
    print("the halves of I3: checked")


if __name__ == "__main__":
    check()
