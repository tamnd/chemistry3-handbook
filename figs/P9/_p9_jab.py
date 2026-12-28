"""Shared by the figures of Chapter 2 of P9: the energy map with its rungs and its three kinds of arrows, the numbers of the invented dye, the records.

A straight arrow is light, a wavy arrow is no light, a dashed arrow to the side turns a spin. The map has no axis to the right.
"""

import csv
import os

from _p9_mea import (
    BACK,
    BAD,
    DONE,
    FILL,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    PALE,
    STAR,
    Plot,
    ball,
    card,
    figure,
    math,
    np,
    page,
    star,
    tint,
    wavy,
    words,
)

LIGHT = "#6D28D9"                        # the photon that goes in
SPIN = STAR                              # the triplet and the way to it
FINE = "footnotesize"
K = {"f": 2e8, "ic": 3e8, "isc": 1e7}    # the dye of ex:jab-three-ways, per second
TAU = 1e9 / sum(K.values())              # 1.96 ns
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "P9")


def bold(text):
    return "\\textbf{" + text + "}"


def rows(*path):
    """The rows of a file of data/P9 without its lines of remark."""
    with open(os.path.join(DATA, *path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(r for r in f if not r.startswith("#")))


def state(c, x0, x1, y, name="", color=INK, rungs=(), side="left", width=2.4):
    """An electronic state: a thick line with its name, and thin lines above it for more shaking."""
    c.segment((x0, y), (x1, y), color=color, width=width)
    for d in rungs:
        c.segment((x0, y + d), (x1, y + d), color=color, width=0.6)
    if name:
        words(c, x0 - 0.15 if side == "left" else x1 + 0.15, y, name, pos="left" if side == "left" else "right", color=color)


def light(c, p, q, color=GLOW, width=2.0):
    """A photon taken or given: a straight arrow."""
    c.arrow(p, q, color=color, width=width)


def turn(c, p, q, color=SPIN, width=1.6):
    """A change of spin: a dashed arrow to the side."""
    s = 1 if q[0] > p[0] else -1
    long = math.hypot(q[0] - p[0], q[1] - p[1])
    e = (q[0] - 0.3 * s * abs(q[0] - p[0]) / long, q[1] - 0.3 * (q[1] - p[1]) / long)
    n = 6
    for k in range(n):
        a, b = k / n, (k + 0.62) / n
        c.segment((p[0] + (e[0] - p[0]) * a, p[1] + (e[1] - p[1]) * a), (p[0] + (e[0] - p[0]) * b, p[1] + (e[1] - p[1]) * b), color=color, width=width)
    c.arrow(e, q, color=color, width=width)


def heat(c, p, q, turns=4, amp=0.09, width=1.3, color=HEAT):
    wavy(c, p, q, color=color, width=width, amp=amp, turns=turns)


def dot(c, x, y, color=INK, r=0.13):
    c.circle((x, y), r, fill=color, color=color, width=0.8)


def ring(c, x, y, color=INK, r=0.13):
    c.circle((x, y), r, fill="white", color=color, width=1.3)


def power(n):
    return f"$10^{{{n}}}$"


__all__ = [
    "BACK", "BAD", "DONE", "FILL", "FINE", "FULL", "GLOW", "GREY", "HEAT", "INK", "K", "LIGHT", "PALE", "SPIN", "STAR", "TAU", "Plot", "ball", "bold", "card", "dot", "figure", "heat",
    "light", "math", "np", "page", "power", "ring", "rows", "star", "state", "tint", "turn", "wavy", "words",
]
