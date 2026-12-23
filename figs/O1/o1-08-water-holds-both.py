"""O1, Chapter 8, fig:sub-water-holds. Water round the cation of the first step and round the chloride ion that has left."""

import math

import numpy as np
from _o1_08 import CENTRE, OUT, ball, dash, page, words

from chb.figlib import FULL, figure

COLOURS = "real"
HALF = math.radians(104.5 / 2)


def water(c, p, face, first):
    """A water molecule at p. face is the direction in degrees to which its oxygen side (first="O") or one hydrogen atom (first="H") points."""
    a = math.radians(face)
    u = lambda t: np.array([math.cos(t), math.sin(t)])
    p = np.array(p, float)
    legs = (a + math.pi - HALF, a + math.pi + HALF) if first == "O" else (a, a + 2 * HALF)
    for t in legs:
        ball(c, p + 0.36 * u(t), 0.17, "white")
    ball(c, p, 0.27, "#D9534F")
    return p + 0.36 * u(legs[0])


@figure("o1-08-water-holds-both", size=(FULL, 2.3), kind="particles",
        alt="Left: a carbon atom with three CH3 groups and a plus sign, with five water molecules round it that point to it with their red oxygen atoms. "
            "Right: a chloride ion with six water molecules round it that each point to it with one white hydrogen atom, along a dashed line.")
def water_holds_both(c):
    page(c, FULL, 2.3)
    k = np.array([3.4, 3.2])
    for t in (90, 210, 330):
        q = k + 0.62 * np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
        c.segment(k, q, color="ink", width=1.6)
        ball(c, q, 0.32, "#9CA3AF")
    ball(c, k, 0.34, CENTRE, r"$\mathrm{C^+}$")
    for t in (30, 150, 185, 270, 355):
        r = 1.6 if t in (30, 150, 270) else 1.85
        water(c, k + r * np.array([math.cos(math.radians(t)), math.sin(math.radians(t))]), t + 180, "O")
    q = np.array([9.9, 3.2])
    for t in range(0, 360, 60):
        p = q + 1.75 * np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
        h = water(c, p, t + 180, "H")
        way = (h - q) / np.linalg.norm(h - q)
        dash(c, q + 0.6 * way, h - 0.18 * way, "ink", 0.9)
    ball(c, q, 0.58, OUT, r"$\mathrm{Cl^-}$")
    words(c, 3.4, 0.6, "the oxygen side points to the ion")
    words(c, 9.9, 0.6, "a hydrogen atom of each water points to the ion")
