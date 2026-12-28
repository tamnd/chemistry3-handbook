"""Shared by the figures of T6, Chapter 4 "Reactors with Heat": the numbers of the shift bed and of the models, and the map of temperature and
conversion.

The equilibrium of the water-gas shift comes from the constants of T4 (figs/T4/_t4_numbers.py). The gas of the beds has 10 percent of carbon
monoxide, 30 percent of steam and 60 percent that take no part (docs/plan/volumes/T6.md, Table F). One heat of 39 kJ/mol and one heat
capacity of 33 J/(K mol) give a rise of 118 K; the figures and the text take the round 120 K. The speed of the reaction in the beds is a
model with an activation energy that we chose, and it belongs to no catalyst. An `assert` compares each printed number.
"""

import math
import sys
from pathlib import Path

from _t6 import BACK, FILL, GREY, LINE, MADE, MAIN, MARK, REMOVED, plot, simpson, words

from chb.figlib import FULL, figure, tint  # noqa: F401  the figures take them from here

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "T4"))
from _t4_numbers import R, constant, root, standard  # noqa: E402

RISE = 120.0                                                        # K for the whole of the carbon monoxide


def same(a, b, digits):
    assert round(a, digits) == round(b, digits), (a, b)


# ------------------------------------------------------------------------------------------ the shift
def far(celsius, steam=0.3, co=0.1):
    """The share of the carbon monoxide that has reacted at equilibrium."""
    k = constant("shift", celsius)
    return root(lambda x: (co * x) ** 2 - k * co * (1 - x) * (steam - co * x), 1e-9, 1 - 1e-9)


def warm_where(x):
    """The temperature at which this share is the equilibrium, °C."""
    return root(lambda t: far(t) - x, 60, 1000)


def end(start, x=0.0, rise=RISE, steam=0.3):
    """Where a bed without cooling comes to rest: temperature and conversion, from the inlet (start, x)."""
    t = root(lambda u: x + (u - start) / rise - far(u, steam), start, start + rise)
    return t, far(t, steam)


SPEED = 80e3                                                        # J/mol, chosen by us


def quick(celsius):
    """The rate constant of the model, as a multiple of its value at 300 °C."""
    return math.exp(-SPEED / R * (1 / (celsius + 273.15) - 1 / 573.15))


def rate(celsius, x):
    """The net rate of the model for the gas of the beds: 1 at 300 °C and no conversion."""
    return quick(celsius) * ((1 - x) * (3 - x) - x * x / constant("shift", celsius)) / 3


def grains(start, x0, x1, n=400):
    """The amount of catalyst that takes the gas from x0 to x1 without cooling, from the temperature `start` at x0. The unit is that of 1/rate."""
    return simpson(lambda x: 1 / rate(start + RISE * (x - x0), x), x0, x1, n)


def reach(start, amount=1.0, n=1200):
    """The conversion behind an amount of catalyst, by small steps with the middle of each."""
    x, h = 0.0, amount / n
    for _ in range(n):
        a = rate(start + RISE * x, x)
        m = min(x + h * a / 2, 1.0)
        x += h * rate(start + RISE * m, m)
    return x


def best(x):
    """The temperature at which the model is fastest for this conversion, °C: the formula of T4, Chapter 4."""
    t = warm_where(x) + 273.15
    return t / (1 + R * t / 39000 * math.log((SPEED + 39000) / SPEED)) - 273.15


for _t, _x in ((200, 0.998), (250, 0.995), (300, 0.988), (350, 0.978), (400, 0.963), (450, 0.943), (500, 0.920)):
    same(far(_t), _x, 3)
same(0.1 * 39000 / 33, 118, 0)
for _t, _u, _x in ((250, 367, 0.973), (300, 415, 0.957), (350, 463, 0.938)):
    same(end(_t)[0], _u, 0)
    same(end(_t)[1], _x, 3)
FIRST_T, FIRST_X = end(300)
SECOND_T, SECOND_X = end(200, FIRST_X)
same(SECOND_T, 205, 0)
same(SECOND_X, 0.998, 3)
same(100 * (1 - FIRST_X), 4.3, 1)
same(100 * (1 - SECOND_X), 0.2, 1)
for _t, _x in ((225, 0.09), (250, 0.28), (275, 0.83), (300, 0.96), (325, 0.95), (350, 0.94)):
    same(reach(_t), _x, 2)


# ------------------------------------------------------------------------------------------ the liquid of Section 4.4
def warm(x, start=300.0, rise=100.0, hill=80e3):
    """The rate of a first-order reaction in a liquid that keeps its heat, over the rate at the inlet."""
    t = start + rise * x
    return (1 - x) * math.exp(-hill / R * (1 / t - 1 / start))


def need_tank(x, f=warm):
    return x / f(x)


def need_tube(x, a=0.0, f=warm):
    return simpson(lambda u: 1 / f(u), a, x, 4000)


VALLEY = root(lambda x: 80e3 * 100 / (R * (300 + 100 * x) ** 2) - 1 / (1 - x), 0.5, 0.99)
same(VALLEY, 0.846, 3)
for _x, _r in ((0.2, 5.9), (0.4, 26.1), (0.6, 83.9), (0.8, 171.2), (0.9, 163.8), (0.95, 111.9), (0.99, 28.6)):
    same(warm(_x), _r, 1)
same(warm(VALLEY), 178, 0)
same(need_tube(0.8) / need_tank(0.8), 24, 0)
PAPER = (330.0, 60.0, 70e3)                                         # the milder liquid of the paper lab


def paper(x):
    return warm(x, *PAPER)


# ------------------------------------------------------------------------------------------ a tube with a cooled wall
def cooled(chances=0.55, wall=9.0, rise=100.0, start=350.0, hill=80e3, n=2000):
    """Temperature and conversion along a tube with a wall at the temperature of the feed: a list of (place, K, conversion)."""
    def step(t, x):
        make = chances * math.exp(hill / R * (1 / start - 1 / t)) * (1 - x)
        return rise * make - wall * (t - start), make

    t, x, h, out = start, 0.0, 1 / n, [(0.0, start, 0.0)]
    for i in range(n):
        a, b = step(t, x)
        c, d = step(t + h * a / 2, x + h * b / 2)
        t, x = t + h * c, x + h * d
        out.append(((i + 1) / n, t, x))
    return out


# ------------------------------------------------------------------------------------------ the map
def wave(p, q, size=0.07, turns=None):
    """The points of a wavy line from p to q: heat that is taken away."""
    d = math.dist(p, q)
    turns = turns or max(2, round(d / 0.45))
    ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    n = turns * 14
    return [(p[0] + (q[0] - p[0]) * i / n - uy * size * math.sin(2 * math.pi * turns * i / n), p[1] + (q[1] - p[1]) * i / n + ux * size * math.sin(2 * math.pi * turns * i / n)) for i in range(n + 1)]


def cool(c, p, q, width=1.8, layer=MAIN):
    """A cooler on the map or a stream of heat that leaves: blue and wavy, with a head."""
    d = math.dist(p, q)
    m = (q[0] - (q[0] - p[0]) * 0.22 / d, q[1] - (q[1] - p[1]) * 0.22 / d)
    c.path(wave(p, m), color=REMOVED, width=width, layer=layer)
    c.arrow(m, q, color=REMOVED, width=width)


def heat(c, p, q, width=2.0):
    c.arrow(p, q, color=MADE, width=width)


def chart(c, box, ts=(200, 500), xs=(0, 1), tt=(200, 250, 300, 350, 400, 450, 500), xx=(0, 0.2, 0.4, 0.6, 0.8, 1), xlabel="temperature, °C", grid=True, digits=1):
    """The map: temperature to the right, conversion upwards."""
    return plot(c, box, ts, xs, tt, xx, xlabel, "conversion", grid=grid, ytick=lambda v: f"{v:.{digits}f}")


def limit(c, at, a=200, b=500, steam=0.3, colour=LINE, width=2.0, low=0.0, dash="solid"):
    """The curve of equilibrium."""
    pts = [(t, far(t, steam)) for t in [a + (b - a) * i / 60 for i in range(61)]]
    c.path([at(t, x) for t, x in pts if x >= low], color=colour, width=width, dash=dash)


def climb(c, at, start, x0, stop, x1, width=2.2, dash="solid", colour=MADE):
    """The line of a bed, with a head at its end."""
    c.arrow(at(start, x0), at(stop, x1), color=colour, width=width) if dash == "solid" else c.path([at(start, x0), at(stop, x1)], color=colour, width=width, dash=dash)


__all__ = ["BACK", "FILL", "FIRST_T", "FIRST_X", "FULL", "GREY", "LINE", "MADE", "MAIN", "MARK", "PAPER", "R", "REMOVED", "RISE", "SECOND_T", "SECOND_X", "VALLEY", "best", "chart", "climb",
           "constant", "cool", "cooled", "end", "far", "figure", "grains", "heat", "limit", "need_tank", "need_tube", "paper", "quick", "rate", "reach", "root", "same", "standard", "tint", "warm",
           "warm_where", "wave", "words"]
