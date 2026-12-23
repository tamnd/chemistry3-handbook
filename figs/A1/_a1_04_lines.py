"""Shared by the figures of A1, Section 4.5: the diagram of the logarithms, with the two lines of the water and the forms of an acid."""

import math

from _a1_04 import LINE, STRUT, shares

WATER = "#6B7280"
OX, OH, HA, A = r"$\mathrm{H_3O^+}$", r"$\mathrm{OH^-}$", "$\\mathrm{HA}$", "$\\mathrm{A^-}$"


def height(pka, ct, k, ph):
    """The logarithm of the concentration of the form that has lost k protons."""
    return math.log10(ct * shares(pka, ph)[k])


def water(f, c, x0, x1, low, width=1.6):
    """The lines of H3O+ and OH- between two values of the pH, cut off at the height `low`."""
    c.segment(f(max(x0, 0), -max(x0, 0)), f(min(x1, -low), -min(x1, -low)), color=WATER, width=width)
    left, right = max(x0, 14 + low), min(x1, 14)
    c.segment(f(left, left - 14), f(right, right - 14), color=WATER, width=width)


def species(f, pka, ct, k, x0, x1, low, width=2.3, dash="solid", color=None):
    """The line of one form, cut off at the height `low`."""
    seen = [x0 + (x1 - x0) * i / 700 for i in range(701) if height(pka, ct, k, x0 + (x1 - x0) * i / 700) >= low]
    f.curve(lambda x: height(pka, ct, k, x), seen[0], seen[-1], color=color or LINE[k], width=width, n=400, **({} if dash == "solid" else {"dash": dash}))


def meet(c, f, x, y, r=0.13, color="#B45309"):
    c.circle(f(x, y), r, n=24, fill="white", color=color, width=1.7)


__all__ = ["A", "HA", "OH", "OX", "STRUT", "WATER", "height", "meet", "species", "water"]
