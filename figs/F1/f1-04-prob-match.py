"""F1, Chapter 4, fig:slo-prob-match. Three curves and, in another order, their slopes."""

import math

from _f1_04 import AIR, SLOPE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def peak(x):
    return x * math.exp(1 - x)


def peak_slope(x):
    return (1 - x) * math.exp(1 - x)


def step(x):
    return 1 / (1 + math.exp(-2.4 * (x - 2.5)))


def step_slope(x):
    return 2.4 * step(x) * (1 - step(x))


def decay(x):
    return math.exp(-0.9 * x)


def decay_slope(x):
    return -0.9 * math.exp(-0.9 * x)


ABOVE = (("A", peak), ("B", step), ("C", decay))
BELOW = (("1", step_slope, 1.0), ("2", decay_slope, 1.0), ("3", peak_slope, 0.36))      # name, slope, factor of the picture
for _f, _d in ((peak, peak_slope), (step, step_slope), (decay, decay_slope)):
    assert all(abs((_f(x + 1e-5) - _f(x - 1e-5)) / 2e-5 - _d(x)) < 1e-8 for x in (0.3, 1.0, 2.7, 4.4))


@figure("f1-04-prob-match", size=(FULL, 3.0), kind="graph",
        alt="Two rows of three graphs. Above: A rises to a top and falls again, B rises like an S from zero to one, C falls and gets "
            "flatter. Below: 1 is a hump above zero, 2 starts below zero and rises toward zero, 3 starts high above "
            "zero, crosses it and stays a little below.")
def prob_match(c):
    for i, (name, fn) in enumerate(ABOVE):
        f = ph.Frame(c, (0, 5), (0, 1.1), box=(7.2 * i, 5.2, 7.2 * i + 5.8, 8.8))
        f.axes("", "", "", "", xticks=(), yticks=(), over=0.2)
        c.curve(f.fn(fn), color=AIR, width=1.7)
        c.text((7.2 * i, 9.6), name, pos="right", gap=0)
    for i, (name, fn, factor) in enumerate(BELOW):
        f = ph.Frame(c, (0, 5), (-1.0, 1.0), box=(7.2 * i, 0, 7.2 * i + 5.8, 3.8))
        f.axes("", "", "", "", xticks=(), yticks=(), over=0.2)
        c.segment(f(0, 0), f(5, 0), color="gray", width=0.8, dash="dashed")
        c.curve(f.fn(lambda x, fn=fn, k=factor: k * fn(x)), color=SLOPE, width=1.7)
        c.text((7.2 * i, 4.5), name, pos="right", gap=0)
