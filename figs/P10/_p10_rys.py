"""Shared by the figures of P10 Chapter 5: what a ray meets and where it ends. The page, the axes and the marks are those of _p10_06.py.

    alpha(c, x, y)                    a heavy ball with the letter of its ray
    slab(c, x0, y0, x1, y1, LEAD)     a layer of a material, seen from the side
    small(c, x, y, "+")               an electron or a positron
    zigzag(x, y, length, seed)        the way of an electron, a model by chance
"""

from _layers import MU, RHO, WHO, half, share  # noqa: F401
from _p10_04 import bars, counter, doubt  # noqa: F401
from _p10_06 import (ALPHA, BACK, BETA, CAPTURE, COUNT, DATA, FILL, FULL, GAMMA, GREY, LABEL, LINE, MAIN, MARK, METAL, RIGHT, SAMPLE, STEEL, STONE, WRONG, W,  # noqa: F401
                     arrow, block, cross, csv, curve, dot, figure, grid, hook, line, mark, math, os, page, panel, person, plot, powers, random, rect, ring, says, simpson, soft, stone, tint, wave, words)

WATER, LEAD, PLASTIC, PAPER, SKIN = "#1F6FB8", "#4B5563", "#B7791F", "#8B7E66", "#C98A6B"
PAIR = 34.0                                                              # eV for a pair of ions in air (krajcarbronic2008)
MC2 = 511.0                                                              # keV, an electron at rest


def alpha(c, x, y, r=0.2, letter=True):
    """An alpha particle: a full ball with its letter."""
    c.circle((x, y), r, fill=ALPHA, color=ALPHA, width=0.8, layer=MARK)
    if letter:
        c.text((x, y), r"$\alpha$", color="#ffffff", gap=0)


def small(c, x, y, sign="-", colour=BETA, r=0.13):
    """An electron, or with "+" a positron: an open ball with its sign."""
    c.circle((x, y), r, fill="#ffffff", color=colour, width=1.1, layer=MARK)
    k = 0.55 * r
    c.segment((x - k, y), (x + k, y), color=colour, width=1.1, layer=LABEL)
    if sign == "+":
        c.segment((x, y - k), (x, y + k), color=colour, width=1.1, layer=LABEL)


def atom(c, x, y, r=0.2, colour=GREY, share_=0.75, width=0.7, layer=FILL):
    c.circle((x, y), r, fill=tint(colour, share_), color=colour, width=width, layer=layer)


def slab(c, x0, y0, x1, y1, colour=LEAD, share_=0.7, width=0.9):
    """A layer from the side."""
    rect(c, x0, y0, x1, y1, colour=colour, width=width, fill=tint(colour, share_), layer=BACK)


def zigzag(x, y, length, seed, steps=60, kick=0.16, heading=0.0):
    """The way of an electron of a given length from (x, y): small kicks at first, and larger ones as it gets slower. A model."""
    rng = random.Random(seed)
    pts, h, s = [(x, y)], heading, length / steps
    for k in range(steps):
        left = 1 - k / steps
        h += rng.gauss(0, kick / max(left, 0.1) ** 0.75)
        pts.append((pts[-1][0] + s * math.cos(h), pts[-1][1] + s * math.sin(h)))
    return pts


def partial(t, e):
    """The shape of the strokes of one partial hit (Klein and Nishina): t is what the electron gets, e the energy of the photon, in keV."""
    a, s = e / MC2, t / e
    return 2 + s * s / (a * a * (1 - s) ** 2) + s / (1 - s) * (s - 2 / a)


def edge(e):
    return e * (2 * e / MC2) / (1 + 2 * e / MC2)


assert round(edge(661.7)) == 477 and round(edge(140.5), 1) == 49.8
