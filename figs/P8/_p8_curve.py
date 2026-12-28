"""Shared by the figures of P8 chapter 2: soap bubbles, arcs, and the numbers of water that the chapter uses.

The tension is that of IAPWS R1-76 (2014), the vapour pressure that of the auxiliary equation of IAPWS SR1-86 (1992).
"""

import math

from _p8 import EDGE, WATER

from chb.figlib import FILL, MARK, tint

KB, NA = 1.380649e-23, 6.02214076e23
R = KB * NA
FILM = 0.025  # tension of a soap solution, N/m


def tension(t):
    """Surface tension of water in N/m at t degrees Celsius."""
    x = 1 - (t + 273.15) / 647.096
    return 0.2358 * x ** 1.256 * (1 - 0.625 * x)


def density(t):
    """Density of water in kg/m³ between 0 and 40 °C (Kell's formula)."""
    return (999.83952 + 16.945176 * t - 7.9870401e-3 * t ** 2 - 46.170461e-6 * t ** 3 + 105.56302e-9 * t ** 4 - 280.54253e-12 * t ** 5) / (1 + 16.879850e-3 * t)


def molar(t):
    """Molar volume of water in m³/mol."""
    return 0.01801528 / density(t)


def kelvin(t):
    """The Kelvin length 2 gamma V / RT in nanometres."""
    return 2e9 * tension(t) * molar(t) / (R * (t + 273.15))


assert abs(kelvin(25) - 1.05) < 0.002 and abs(kelvin(20) - 1.077) < 0.002


def arc(x, y, r, a, b, n=60):
    """Points on a circle from the angle a to the angle b, in degrees."""
    return [(x + r * math.cos(math.radians(a + (b - a) * k / n)), y + r * math.sin(math.radians(a + (b - a) * k / n))) for k in range(n + 1)]


def bubble(c, x, y, r, thick=0.09, air="white"):
    """A soap bubble, cut through the middle: a film with an outer and an inner face."""
    c.circle((x, y), r, color=EDGE, width=1.0, fill=tint(WATER, 0.6), layer=FILL)
    c.circle((x, y), r - thick, color=EDGE, width=0.8, fill=air, layer=FILL + 1)
    c.path(arc(x, y, 0.72 * r, 110, 165), color=WATER, width=1.0, layer=MARK)


def under(c, f, xs, words, y=None, drop=0.38):
    """Words below the ticks of an axis (the tick labels of a frame cannot hold a µ)."""
    for x, w in zip(xs, words, strict=True):
        c.text(f(x, f.y0 if y is None else y) - (0, drop), w)


def beside(c, f, ys, words, x):
    """Words to the left of the ticks of the vertical axis at x."""
    for y, w in zip(ys, words, strict=True):
        c.text(f(x, y), w, pos="left", gap=6)


__all__ = ["beside", "under", "FILM", "KB", "NA", "R", "arc", "bubble", "density", "kelvin", "molar", "tension"]
