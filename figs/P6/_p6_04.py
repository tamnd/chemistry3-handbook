"""Shared by the figures of P6, Chapter 4: the wavelength, the number of states and the entropy of a gas of single atoms, the count
of points in a circle and in a ball, and the things that come back on its pages: a box with levels, a wave between two walls, a
sample of atoms.

All numbers of the chapter are computed here or in the figure, and an `assert` compares them with the text.
"""

from math import cos, exp, isqrt, log, log10, pi, sin, sqrt

from _p6_03 import (BACK, ENERGY, FACTOR, FILL, FULL, GREY, MANY, MARK, MEASURED, R, SMALL, STORE, WAY, arrow, card, graph, hatch,
                    many_bar, measured, named, page, random, rect, tint, words)
from _p6_numbers import DALTON, H, K_B, MASS, entropy_of_translation, thermal_wavelength

ROOM, BAR, ATM = 298.15, 1e5, 101325.0
NITROGEN = 2 * MASS["N"]
MASS_OF = {"H2": 2.016, "He": MASS["He"], "N2": NITROGEN, "Ne": MASS["Ne"], "Ar": MASS["Ar"], "Kr": MASS["Kr"], "Xe": MASS["Xe"],
           "Hg": MASS["Hg"]}
BOILS = {"H2": 20.4, "He": 4.22, "N2": 77.4, "Ne": 27.1, "Ar": 87.3, "Hg": 629.73}         # K at 1 atm, WebBook; Hg from the paper


def wave(gas, t=ROOM):
    """The thermal wavelength in pm."""
    return 1e12 * thermal_wavelength(MASS_OF[gas], t)


def states(gas, t=ROOM, p=BAR):
    """The number of states for each atom or molecule, q/N."""
    return K_B * t / (p * thermal_wavelength(MASS_OF[gas], t) ** 3)


def entropy(gas, t=ROOM, p=BAR):
    """The entropy of flight of a mole in J/(K mol)."""
    return entropy_of_translation(MASS_OF[gas], t, p)


assert [round(wave(g), 1) for g in ("H2", "He", "N2", "Ne", "Ar", "Kr")] == [71.2, 50.5, 19.1, 22.5, 16.0, 11.0]
assert round(entropy("Ar"), 2) == 154.85 and abs(states("Ar") / 1.0056e7 - 1) < 1e-4


# ---------------------------------------------------------------------------------------------- the counted points
def points_in_plane(r):
    """The points with whole numbers from 1 on that are not farther than r from the corner."""
    return [(i, j) for i in range(1, int(r) + 1) for j in range(1, int(r) + 1) if i * i + j * j <= r * r]


def count_plane(r):
    return sum(isqrt(r * r - i * i) for i in range(1, r + 1))


def count_ball(r):
    return sum(isqrt(r * r - i * i - j * j) for i in range(1, r) for j in range(1, r) if i * i + j * j < r * r)


assert (len(points_in_plane(5)), count_plane(10), count_plane(100), count_ball(10), count_ball(100)) == (15, 69, 7754, 410, 511776)


# ---------------------------------------------------------------------------------------------- drawing
def ladder_in_box(c, x0, y0, w, h, step, below=None, color="ink", numbers=0, fill=True):
    """A box with the levels of one direction, j squared times step, as lines from wall to wall. Levels up to the height
    `below` are strong, and the others are grey. Gives back how many are strong."""
    c.segment((x0, y0), (x0, y0 + h), width=1.6)
    c.segment((x0 + w, y0), (x0 + w, y0 + h), width=1.6)
    c.segment((x0, y0), (x0 + w, y0), width=1.6)
    j, n = 1, 0
    while step * j * j < h - 0.02:
        y = y0 + step * j * j
        low = below is None or step * j * j <= below
        n += low
        c.segment((x0 + 0.05, y), (x0 + w - 0.05, y), color=color if low else GREY, width=1.2 if low else 0.6)
        if j <= numbers:
            words(c, x0 - 0.12, y, str(j), pos="left", size=SMALL, color=GREY)
        j += 1
    return n


def sinus(c, x0, x1, y, high, halves, color=WAY, width=1.2, n=160):
    """A wave with whole half waves between x0 and x1."""
    c.path([(x0 + (x1 - x0) * i / n, y + high * sin(pi * halves * i / n)) for i in range(n + 1)], color=color, width=width)


def places(seed, n, x0, y0, x1, y1, apart):
    """n places at random with a fixed seed, no two of them closer than apart."""
    rnd, out = random.Random(seed), []
    for _ in range(400000):
        p = (rnd.uniform(x0, x1), rnd.uniform(y0, y1))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > apart * apart for q in out):
            out.append(p)
            if len(out) == n:
                return out
    raise AssertionError("no room")


def disc(c, x, y, r=0.13, color=WAY, light=False):
    """An atom. light leaves it nearly white, for a second kind."""
    c.circle((x, y), r, color=color, width=0.8, fill=tint(color, 0.88) if light else color, layer=MARK)


def power(x, digits=2):
    """A number as a times a power of ten, for TeX."""
    n = int(log10(x) // 1)
    return rf"${x / 10**n:.{digits}f}\times10^{{{n}}}$"


__all__ = ["ATM", "BACK", "BAR", "BOILS", "DALTON", "ENERGY", "FACTOR", "FILL", "FULL", "GREY", "H", "K_B", "MANY", "MARK", "MASS",
           "MASS_OF", "MEASURED", "R", "ROOM", "SMALL", "STORE", "WAY", "arrow", "card", "cos", "count_ball", "count_plane", "disc",
           "entropy", "entropy_of_translation", "exp", "graph", "hatch", "ladder_in_box", "log", "log10", "many_bar", "measured",
           "named", "page", "pi", "places", "points_in_plane", "power", "random", "rect", "sin", "sinus", "sqrt", "states",
           "thermal_wavelength", "tint", "wave", "words"]
