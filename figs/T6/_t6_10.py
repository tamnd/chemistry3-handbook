"""Shared by the figures of T6, Chapter 10: film, pore and reaction, the bead in water, the grain in a gas and the lit grain.

Film is grey, pore brown and reaction green in each figure of the chapter, and each block also has its name.
"""

import math

from _t6 import A, GREY, tint, words

from chb.figlib import BACK, FILL

FILM, PORE, REACT = "#5F6B7A", "#8A5A2B", "#2B7A3D"
GAS = 8.314462618
D_WATER, NU_WATER = 1.0e-9, 1.0e-6                       # m2/s
SPEED = 0.10                                             # m/s


def eta(phi):
    """Effectiveness factor of a ball; phi has the volume over the outer surface as its length."""
    return (1 / math.tanh(3 * phi) - 1 / (3 * phi)) / phi


def film_water(d, u=SPEED):
    """Transfer coefficient at a ball of the diameter d in water, in m/s (Davis and Davis, Section 6.2)."""
    return (2 + 0.6 * math.sqrt(u * d / NU_WATER) * (NU_WATER / D_WATER) ** (1 / 3)) * D_WATER / d


def bead(d, u=SPEED, k=1.0):
    """The seconds of film, pore and reaction for a bead in water."""
    return (d / 6) / film_water(d, u), (1 / eta(d / 6 * math.sqrt(k / D_WATER)) - 1) / k, 1 / k


def grain(t, d=0.004, barrier=80000.0):
    """The seconds of film, pore and reaction for the model grain in a gas at the temperature t."""
    warm = (t / 500) ** 1.75
    k = 100 * math.exp(-barrier / GAS * (1 / t - 1 / 500))
    return (d / 6) / (0.010 * 0.004 / d * warm), (1 / eta(d / 6 * math.sqrt(k / (1.0e-7 * warm))) - 1) / k, 1 / k


def seen(t, d=0.004):
    return 1 / sum(grain(t, d))


# the lit grain: 200 K of adiabatic rise, 100 kJ/mol, film and surface equal at 600 K
RISE, BARRIER, EVEN = 200.0, 100000.0, 600.0


def part(ts):
    """The film's part of the resistance when the grain has the temperature ts."""
    x = math.exp(-BARRIER / GAS * (1 / ts - 1 / EVEN))
    return x / (1 + x)


def water(c, x0, y0, x1, y1, share=0.9, colour="#1864AB"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, width=0, fill=tint(colour, share), layer=BACK)


def solid(c, x0, y0, x1, y1, colour="#374151", share=0.55):
    """A piece of a solid, with short strokes in it."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=1.2, fill=tint(colour, share), layer=FILL)


def person(c, x, y, colour=A, r=0.13):
    """One person of a crowd, seen from above: a head and the shoulders."""
    c.path([(x - 1.7 * r, y), (x - 1.0 * r, y + 0.75 * r), (x + 1.0 * r, y + 0.75 * r), (x + 1.7 * r, y), (x + 1.0 * r, y - 0.75 * r), (x - 1.0 * r, y - 0.75 * r)],
           closed=True, color=colour, width=0.8, fill=tint(colour, 0.6))
    c.circle((x, y), r * 0.8, color=colour, fill=colour, width=0.6)


def bar(c, x, y, parts, scale, h=0.6, names=None):
    """Blocks in a row from (x, y): each part has its length and its colour. Gives the right end."""
    for k, (v, colour) in enumerate(parts):
        c.path([(x, y), (x + v * scale, y), (x + v * scale, y + h), (x, y + h)], closed=True, color=colour, width=1.1, fill=tint(colour, 0.6), layer=FILL)
        if names and names[k]:
            words(c, x + v * scale / 2, y + h / 2, names[k])
        x += v * scale
    return x


def step(c, at, high, low, colour=A, width=2.4, left=0.0, wall=1.0):
    """The profile through a film: flat, down over the film from left to wall."""
    c.path([at(left - 0.6, high), at(left, high), at(wall, low)], color=colour, width=width)


__all__ = [n for n in dir() if not n.startswith("_") and n not in ("math", "words", "tint")] + ["GREY"]
