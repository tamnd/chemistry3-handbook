"""B1, Chapter 10, fig:swe-opening. A sheet of paper and a spoon of starch with a drop of iodine each, and in two circles the chain that is inside."""

import math

import numpy as np
from _b1 import page
from _b1_10 import BETA, GREY, IODINE, oval, polar, say, tile, tiled_coil
from chb.figlib import FULL, figure, tint

COLOURS = "real"
H, R = 2.9, 1.8


def lens(c, o, spot):
    """The circle with the chain, and two thin lines that lead to the place on the thing."""
    o, spot = np.asarray(o, float), np.asarray(spot, float)
    d = np.linalg.norm(o - spot)
    a, half = math.degrees(math.atan2(*(spot - o)[::-1])), math.degrees(math.acos(R / d))
    for s in (-1, 1):
        c.segment(spot, o + R * polar(a + s * half), color=GREY, width=0.7)
    c.circle(o, R, color=GREY, width=1.2, fill="white")


def band(c, o, n):
    """n rings in a straight line, with a ball for each link."""
    for k in range(n):
        x = o[0] + 0.68 * (k - (n - 1) / 2)
        tile(c, (x, o[1]), 0.27, 0, width=1.1)
        if k:
            c.circle((x - 0.34, o[1]), 0.075, color=None, fill=BETA)


@figure("b1-10-opening-paper-and-starch", size=(FULL, H), kind="drawing",
        alt="On the left a sheet of cream paper with a spot of iodine that is brown and a little grey. Two thin lines lead from the spot to a circle. In it three straight chains of small hexagons lie one above the other. On the right a spoon with a white heap of starch and a dark blue spot. Two lines lead to a circle with one chain of the same hexagons, and this one winds as a coil.")
def f(c):
    page(c, FULL, H)
    c.polygon([(0.35, 1.45), (3.05, 1.0), (3.75, 3.7), (1.05, 4.15)], color="#B8B09A", width=0.9, fill="#FBF8EE")
    spot = (1.95, 2.45)
    oval(c, spot, 0.42, 0.3, tint("#7A6A58", 0.25), 0.6, tint("#8A7A66", 0.25), 8)
    lens(c, (4.75, 4.75), spot)
    for y in (0.72, 0.0, -0.72):
        band(c, (4.75, 4.75 + y), 5 if y == 0 else 4)
    say(c, 1.75, 0.5, "paper")
    say(c, 4.75, 7.0, "a piece of cellulose", GREY)
    c.path([(9.55, 2.25), (10.3, 1.98), (13.1, 1.5), (13.2, 1.2), (10.2, 1.62), (9.5, 1.75)], color="#7C8592", width=0.9, fill="#D3D8DF", closed=True)
    oval(c, (8.45, 2.05), 1.35, 0.85, "#7C8592", 1.0, "#D3D8DF")
    oval(c, (8.45, 2.15), 1.12, 0.66, "#C9C9C4", 0.7, "white")
    spot = (8.35, 2.25)
    oval(c, spot, 0.42, 0.27, IODINE, 0.6, IODINE)
    lens(c, (11.45, 4.75), spot)
    tiled_coil(c, (11.45, 4.75), 12, 0.185, 0.92, 0.38, 0.22)
    say(c, 8.45, 0.5, "starch")
    say(c, 11.45, 7.0, "a piece of starch", GREY)
