"""Shared by the figures of Q1, Chapter 1: the constants of the two costs, the fall of the old picture, and a small frame for a graph.

Each number that the text gives is checked here with an `assert`. Energies are in eV and distances in pm.
"""

import math
import random

from _q1 import GREY, KINETIC, POTENTIAL, TOTAL

from chb.figlib import physics as ph
from chb.figlib import tint

HBAR, ME, QE, C, K = 1.054571817e-34, 9.1093837139e-31, 1.602176634e-19, 299792458.0, 8.9875517862e9
A = HBAR ** 2 / (2 * ME) / QE * 1e24                 # eV pm^2: the price of a room of 1 pm
B = K * QE * 1e12                                    # eV pm: the pull at 1 pm
A0 = 2 * A / B                                       # pm
RY = B * B / (4 * A)                                 # eV
ALPHA = B / (HBAR * C / QE * 1e12)
RE = ALPHA ** 2 * A0                                 # pm, the length in the time of the fall
LIFE = (A0 * 1e-12) ** 3 / (4 * (RE * 1e-12) ** 2 * C) * 1e12       # ps
assert round(A, -2) == 38100 and round(B) == 1440 and round(A0, 1) == 52.9 and round(RY, 3) == 13.606
assert round(1 / ALPHA) == 137 and round(LIFE, 1) == 15.6


def price(r, c=1.0):
    return c * A / r ** 2


def pull(r, z=1):
    return -z * B / r


def total(r, z=1, c=1.0, mu=1.0):
    return c * A / mu / r ** 2 - z * B / r


def fallen(part):
    """The distance in pm after a part of the life, from the cube that falls evenly."""
    return A0 * (1 - part) ** (1 / 3)


def turn(r):
    """The time for one turn on the circle r in s, and the wavelength of its light in nm."""
    t = 2 * math.pi * math.sqrt(ME * (r * 1e-12) ** 3 / (K * QE ** 2))
    return t, C * t * 1e9


assert abs(turn(A0)[0] - 1.52e-16) < 1e-18 and abs(turn(313)[1] - 656) < 1.5 and abs(turn(225)[1] - 400) < 1.5


def graph(c, xr, yr, box, xticks, yticks, x, y, zero=False, grid=True):
    """A frame with its numbers, the name of the x axis below it in the middle and that of the y axis above it on the left."""
    f = ph.Frame(c, xr, yr, box=box)
    names = [f"{t:,}".replace(",", "{,}") for t in yticks] if max(yticks, default=0) >= 10000 else None
    f.axes("", "", xticks=xticks, yticks=yticks, yticklabels=names, grid=grid)
    c.text(((box[0] + box[2]) / 2, box[1] - 0.45), x, pos="below", gap=3)
    c.text((box[0], box[3] + 0.25), y, pos="above right", gap=3)
    if zero:
        c.segment(f(xr[0], 0), f(xr[1], 0), color="muted", width=0.7)
    return f


def two_costs(c, f, top, last, z=1, words=True):
    """The price, the pull and the sum in a frame, each from the place where it comes into the frame."""
    bottom = -f.yr[0]
    f.curve(price, math.sqrt(A / top), last, color=KINETIC, width=1.3, dash="dashed")
    f.curve(lambda r: pull(r, z), z * B / bottom, last, color=POTENTIAL, width=1.3, dash="dotted")
    a = (-z * B + math.sqrt((z * B) ** 2 + 4 * A * top)) / (2 * top)
    f.curve(lambda r: total(r, z), a, last, color=TOTAL, width=1.9)


def nucleus(c, p, r=0.13, sign=True):
    c.circle(p, r, color=None, fill=TOTAL)
    if sign:
        c.text(p, "+", color="white", size="footnotesize")


def electron(c, p, r=0.12, sign=True, color=KINETIC):
    c.circle(p, r, color=color, width=0.9, fill="white")
    if sign:
        c.text(p, "$-$", color=color, size="footnotesize")


def cloud(c, p, a, n=500, seed=1, out=3.1, color="#6D28D9", size=0.45):
    """A simulated cloud: n places where an electron of the lowest state could be found, seen from the front, a in cm."""
    luck = random.Random(seed)
    k = 0
    while k < n:
        r = -0.5 * a * (math.log(1 - luck.random()) + math.log(1 - luck.random()) + math.log(1 - luck.random()))
        u, w = 2 * luck.random() - 1, 2 * math.pi * luck.random()
        s = math.sqrt(1 - u * u)
        if r < out * a:
            c.point((p[0] + r * s * math.cos(w), p[1] + r * s * math.sin(w)), color=color, r=size)
            k += 1


__all__ = ["A", "A0", "ALPHA", "B", "GREY", "LIFE", "RY", "cloud", "electron", "fallen", "graph", "nucleus", "price", "pull", "tint",
           "total", "turn", "two_costs"]
