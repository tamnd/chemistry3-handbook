"""Shared by the figures of S15, Chapter 2: the large number, its printed form, a cube, an egg, a pencil, a drop, a ball of iron on a scale."""

import math

from _s15 import STRUT

from chb.figlib import tint

N_A = 6.02214076e23                                # for each mole, exact since 2019
GOLD, STEEL, EGG = "#B7791F", "#64748B", "#C08457"
YEAR = 365.25 * 24 * 3600                          # seconds


def sci(x, digits=3):
    """A number as a times a power of ten with so many digits, for c.label: sci(6.022e23) is 6.02 x 10^23."""
    a, n = f"{x:.{digits - 1}e}".split("e")
    return rf"{a} \times 10^{{{int(n)}}}"


def cube(c, x, y, a, colour, k=0.4, front=0.6):
    """A cube with the lower left corner of its front at (x, y) and the edge a. Gives the width of the whole picture."""
    d = k * a
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, width=0.8, fill=tint(colour, front))
    c.path([(x, y + a), (x + a, y + a), (x + a + d, y + a + d), (x + d, y + a + d)], closed=True, width=0.8, fill=tint(colour, min(front + 0.22, 0.94)))
    c.path([(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d), (x + a, y + a)], closed=True, width=0.8, fill=tint(colour, front - 0.2))
    return a + d


def egg(c, x, y, r=0.28, colour=EGG):
    """An egg that stands, with the middle of its widest place at (x, y)."""
    pts = []
    for k in range(36):
        a = 2 * math.pi * k / 36
        pts.append((x + r * math.cos(a), y + (1.35 if math.sin(a) > 0 else 0.95) * r * math.sin(a)))
    c.path(pts, closed=True, width=0.7, fill=tint(colour, 0.62))


def pencil(c, x, y, length=1.6, w=0.15, colour="#B45309"):
    """A pencil that stands on its tip, with the tip at (x, y)."""
    h = 2.2 * w
    c.path([(x, y), (x + w / 2, y + h), (x - w / 2, y + h)], closed=True, width=0.5, fill=tint(colour, 0.85))
    c.path([(x - w / 2, y + h), (x + w / 2, y + h), (x + w / 2, y + length), (x - w / 2, y + length)], closed=True, width=0.6, fill=tint(colour, 0.4))


def sheets(c, x, y, w, n, step=0.07, slant=0.35, colour="#64748B"):
    """n sheets on each other, seen a little from above, with the lower left corner at (x, y). Gives the height of the top."""
    for k in range(n):
        v = y + k * step
        c.path([(x, v), (x + w, v), (x + w + slant, v + slant), (x + slant, v + slant)], closed=True, width=0.5, fill="white" if k == n - 1 else tint(colour, 0.85))
    return y + (n - 1) * step + slant


def tumbler(c, x, y, w, h, level, colour="#0369A1"):
    """A glass with water, with the middle of its foot at (x, y). level is the part of its height."""
    a, b = 0.4 * w, 0.5 * w
    t = a + (b - a) * level
    c.path([(x - a, y), (x + a, y), (x + t, y + level * h), (x - t, y + level * h)], closed=True, color=None, fill=tint(colour, 0.68))
    c.segment((x - t, y + level * h), (x + t, y + level * h), color=colour, width=0.8)
    c.path([(x - b, y + h), (x - a, y), (x + a, y), (x + b, y + h)], width=1.2)


def words(c, x, y, lines, step=0.42, **how):
    """Lines of text under each other, the first at the height y."""
    for k, t in enumerate([lines] if isinstance(lines, str) else lines):
        c.text((x, y - step * k), STRUT + t, **how)


def arrow_words(c, p, q, over="", under="", colour="#0F6868"):
    """An arrow with words over it and under it, for a step of a sum."""
    c.arrow(p, q, color=colour, width=1.0)
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    if over:
        c.label(m, over, pos="above", gap=0.1, color=colour)
    if under:
        c.label(m, under, pos="below", gap=0.1, color=colour)
