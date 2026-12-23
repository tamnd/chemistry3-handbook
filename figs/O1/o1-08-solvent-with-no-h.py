"""O1, Chapter 8, fig:sub-no-h. The iodide ion in methanol, held by O-H groups, and in propanone, where nothing holds it so."""

import math

import numpy as np
from _o1_08 import IN, OUT, ball, dash, page, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
O, C, H = "#D9534F", "#9CA3AF", "white"
u = lambda t: np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])


def methanol(c, q, t, r=1.62):
    """A methanol molecule whose O-H points to q, seen from q in the direction t."""
    o = q + r * u(t)
    h, m = o - 0.42 * u(t), o + 0.52 * u(t + 62)
    ball(c, m, 0.29, C)
    ball(c, h, 0.16, H)
    ball(c, o, 0.26, O)
    dash(c, q + 0.6 * u(t), h - 0.18 * u(t), "ink", 0.9)


def propanone(c, p, t):
    """A propanone molecule at p with its oxygen atom in the direction t."""
    p = np.array(p, float)
    for a in (t + 120, t - 120):
        ball(c, p + 0.5 * u(a), 0.29, C)
    ball(c, p + 0.46 * u(t), 0.26, O)
    ball(c, p, 0.27, C)


@figure("o1-08-solvent-with-no-h", size=(FULL, 2.75), kind="particles",
        alt="Left, in methanol: an iodide ion in the middle of six molecules, each with the hydrogen atom of its OH group on a dashed line to the ion. Rate 1. Right, in propanone: "
            "an iodide ion with four molecules that turn their CH3 groups to it, no dashed lines. Rate 500, for the reaction with bromoethane.")
def solvent_with_no_h(c):
    page(c, FULL, 2.75)
    q = np.array([3.3, 3.95])
    for t in range(15, 375, 60):
        methanol(c, q, t)
    ball(c, q, 0.56, IN, r"$\mathrm{I^-}$")
    q = np.array([10.0, 3.95])
    for t, r in ((25, 1.95), (105, 1.75), (190, 2.05), (285, 1.85)):
        propanone(c, q + r * u(t), t + 12)
    ball(c, q, 0.56, IN, r"$\mathrm{I^-}$")
    for x, name, say in ((3.3, "in methanol", "rate 1"), (10.0, "in propanone", "rate 500")):
        words(c, x, 1.15, name)
        words(c, x, 0.55, say, OUT)
    c.segment((6.65, 0.4), (6.65, 6.4), color=tint("ink", 0.7), width=0.6)
