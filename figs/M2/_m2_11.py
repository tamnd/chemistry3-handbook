"""The numbers of M2 Chapter 11, on top of the layers of _m2_defects and the graphs of _m2_vac.

    rate(0.80, 1000)            hops in one second over a hill of 0.80 eV at 1000 K, with 1e13 tries
    net(x, y, s)                a flat net with six neighbours: a function from (i, j) to a place on the page
    walk(rng, n)                the places of n hops on this net, from (0, 0)
    hill(c, x, y, w, h)         two places with a hill between them, and a function for points on the curve
    kappa(t, dirt)              the conductivity of salt in S/m with a share dirt of foreign ions, after Dreyfus and Nowick 1962
    THROWS                      the ten rows of sixteen digits that are printed in the paper lab
"""

import random

from _m2_10 import *
from _m2_vac import share, with_dirt

TRIES, HOP = 1e13, 398.8e-12                                       # tries in a second; the length of a hop in salt, m
E0, K0 = 1.602176634e-19, 1.380649e-23
RED = "#C2410C"
STEPS = {1: (1, 0), 2: (0, 1), 3: (-1, 1), 4: (-1, 0), 5: (0, -1), 6: (1, -1)}


def rate(hill, t, tries=TRIES):
    return tries * math.exp(-hill / (KB * t))


def net(x, y, s):
    return lambda i, j: (x + s * (i + j / 2), y + s * math.sqrt(3) / 2 * j)


def walk(rng, n):
    places = [(0, 0)]
    for _ in range(n):
        di, dj = STEPS[rng.randint(1, 6)]
        places.append((places[-1][0] + di, places[-1][1] + dj))
    return places


def follow(digits, field=False):
    """The places of a walk that follows a row of digits; with the field a 4 counts as a 1."""
    places = [(0, 0)]
    for d in digits:
        di, dj = STEPS[1 if field and d == 4 else d]
        places.append((places[-1][0] + di, places[-1][1] + dj))
    return places


def _throws():
    r = random.Random(11)
    return [[r.randint(1, 6) for _ in range(16)] for _ in range(10)]


THROWS = _throws()


def hill(c, x, y, w, h, n=1, tilt=0.0, ink=EDGE, width=2.0, ends=0.5):
    """A row of n + 1 places with n hills. w is the distance of two places, h the height; tilt lowers each next place. Gives the curve."""
    def on(u):
        return x + w * u, y + h * (1 - math.cos(2 * math.pi * u)) / 2 - tilt * u
    c.path([on(-ends + (n + 2 * ends) * k / (60 * n + 60)) for k in range(60 * n + 61)], color=ink, width=width)
    return on


def kappa(t, dirt):
    """S/m, by the relation of Nernst and Einstein."""
    n = 4 * with_dirt(share(t), dirt) / 564.02e-12 ** 3
    return n * E0 ** 2 * 12 * 10 ** 14.1 * math.exp(-0.80 / (KB * t)) * HOP ** 2 / 6 / (K0 * t)


__all__ = ["AMBER", "BLUE", "E0", "EDGE", "FULL", "GREY", "HOP", "INK2", "K0", "KB", "NEG", "OTHER", "OTHERNEG", "PALE", "POS", "RED", "RIGHT", "ROSE", "STEPS", "TEAL", "THROWS", "TRIES", "WRONG",
           "arrow", "card", "cross", "curve", "dot", "electron", "empty", "figure", "follow", "hill", "hook", "ion", "kappa", "layer", "lines", "math", "net", "note", "page", "plot", "random", "rate", "table", "tens", "tint", "walk", "words"]
