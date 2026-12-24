"""T1, Chapter 1. Five ways to part a mixture, each with the difference that it uses."""

import math

from _t1 import ENERGY, GREY, MASS, MUD, WATER, page, tint, words

from chb.figlib import FILL, FULL, MARK, figure

H = 2.75
SAND = "#C98A2B"


def grain(c, x, y, r, colour=SAND, k=0.35):
    c.circle((x, y), r, color="ink", width=0.5, fill=tint(colour, k), layer=MARK)


def tub(c, x, w=1.7, lo=1.9, hi=4.6):
    c.path([(x - w / 2, hi), (x - w / 2, lo), (x + w / 2, lo), (x + w / 2, hi)], width=1.1)


def wet(c, x, y0, y1, w=1.7, k=0.7):
    c.path([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y1), (x - w / 2, y1)], closed=True, color=None, fill=tint(WATER, k),
           layer=FILL)


@figure("t1-01-parting-by-a-difference", size=(FULL, H), kind="drawing",
        alt="Five small drawings. A sieve holds back large grains and lets small ones fall: size. A filter holds grains and lets water run: size. In a calm basin grains lie at the bottom under clear water: weight. A pan with salt water is heated, and steam leaves: one goes into the vapour. A magnet holds iron and leaves sand: the pull of a magnet.")
def way(c):
    page(c, FULL, H)
    xs = [1.35 + 2.69 * k for k in range(5)]
    for x, name, by in zip(xs, ("sieve", "filter", "calm basin", "boil down", "magnet"),
                           ("size", "size", ["weight beside", "water"], ["who goes into", "the vapour"], ["the pull of", "a magnet"])):
        words(c, x, 6.5, name)
        words(c, x, 0.75, by, colour=MASS)
    # the sieve
    x = xs[0]
    tub(c, x)
    for k in range(9):
        c.segment((x - 0.85 + 0.2125 * k - 0.05, 3.6), (x - 0.85 + 0.2125 * k + 0.05, 3.6), width=1.8)
    for a, b in ((-0.5, 3.83), (0.0, 3.83), (0.5, 3.83), (-0.25, 4.23), (0.28, 4.23)):
        grain(c, x + a, b, 0.21)
    for a, b in ((-0.6, 2.0), (-0.35, 2.0), (-0.1, 2.0), (0.2, 2.0), (0.5, 2.0), (-0.2, 2.2), (0.1, 2.19), (-0.4, 2.9), (0.32, 3.2)):
        grain(c, x + a, b, 0.075)
    # the filter
    x = xs[1]
    wet(c, x, 1.9, 2.6)
    tub(c, x, hi=3.0)
    c.path([(x - 0.85, 4.9), (x - 0.12, 3.6), (x - 0.12, 3.0)], width=1.1)
    c.path([(x + 0.85, 4.9), (x + 0.12, 3.6), (x + 0.12, 3.0)], width=1.1)
    c.path([(x - 0.75, 4.95), (x, 3.62), (x + 0.75, 4.95)], color=GREY, width=1.6, dash="dashed")
    c.path([(x - 0.55, 4.6), (x + 0.55, 4.6), (x, 3.64)], closed=True, color=None, fill=tint(WATER, 0.7), layer=FILL)
    for a, b in ((0, 3.88), (-0.14, 4.08), (0.13, 4.1), (0.0, 4.28), (-0.27, 4.32), (0.26, 4.33)):
        grain(c, x + a, b, 0.09)
    for b in (2.95, 2.75):
        c.circle((x, b), 0.05, color=WATER, width=0.5, fill=tint(WATER, 0.3), layer=MARK)
    # the calm basin
    x = xs[2]
    wet(c, x, 1.9, 4.2)
    tub(c, x)
    for k in range(8):
        grain(c, x - 0.72 + 0.205 * k, 2.02, 0.1, MUD)
    for k in range(7):
        grain(c, x - 0.6 + 0.205 * k, 2.2, 0.1, MUD)
    for a, b in ((-0.4, 3.0), (0.3, 2.75), (0.05, 3.5)):
        grain(c, x + a, b, 0.09, MUD)
        c.arrow((x + a, b - 0.12), (x + a, b - 0.45), color=GREY, width=0.7)
    # boiling down
    x = xs[3]
    wet(c, x, 2.4, 3.5)
    tub(c, x, lo=2.4, hi=4.3)
    for k in range(7):
        grain(c, x - 0.66 + 0.22 * k, 2.52 + 0.55 * (k % 2) + 0.2 * (k % 3), 0.06, MASS, 0.0)
    for a in (-0.45, 0.0, 0.45):
        t = [i / 20 for i in range(21)]
        c.path([(x + a + 0.07 * math.sin(9 * u), 3.75 + 1.7 * u) for u in t], color=GREY, width=0.9, arrow="->")
        c.path([(x + a, 1.65), (x + a, 2.3)], color=ENERGY, width=1.2, arrow="->")
    # the magnet
    x = xs[4]
    c.path([(x - 0.55, 5.7), (x + 0.55, 5.7), (x + 0.55, 5.0), (x - 0.55, 5.0)], closed=True, width=1.0, fill=tint(ENERGY, 0.45))
    words(c, x, 5.35, "pull")
    for a in (-0.42, -0.14, 0.14, 0.42):
        c.segment((x + a, 4.97), (x + a - 0.05, 4.68), color=MASS, width=2.0)
    c.segment((x - 0.2, 3.0), (x - 0.12, 3.35), color=MASS, width=2.0)
    c.arrow((x - 0.05, 3.5), (x - 0.02, 4.4), color=GREY, width=0.7)
    for k in range(8):
        grain(c, x - 0.75 + 0.21 * k, 2.02, 0.1)
    for k in range(5):
        grain(c, x - 0.4 + 0.21 * k, 2.2, 0.1)
    c.segment((x - 0.95, 1.9), (x + 0.95, 1.9), width=1.1)
