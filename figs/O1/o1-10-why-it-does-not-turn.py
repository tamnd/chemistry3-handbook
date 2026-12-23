"""O1, Chapter 10, fig:alk-why-flat. The hill of ethene and the hill of ethane, with the two halves of the cloud at three angles."""

import math

import numpy as np

from _o1_10 import GREY, HIGH, LOW, RICH, page, tint, words
from _o1_numbers import SHAPE, R

from chb.figlib import FULL, figure

H, X0, Y0, W, T = 3.1, 1.9, 1.15, 9.2, 5.2
TOP, ETHANE = 272.0, SHAPE["ethane eclipsed"]
assert round(65 * 4.184) == TOP and round(math.log10(math.exp(-TOP / (R * 298.15)))) == -48


def ethene(a):
    return TOP * math.sin(math.radians(a)) ** 2


def ethane(a):
    return ETHANE * (1 - math.cos(math.radians(3 * a))) / 2


assert ethene(90) == TOP and abs(ethane(60) - 12.5) < 1e-9 and ethane(120) < 1e-9


def at(a, e):
    return X0 + W * a / 180, Y0 + T * e / 300


def ends(c, x, y, a):
    """The two halves of the cloud seen along the bond: the front one upright, the back one turned by a."""
    for turn, colour, k in ((a, GREY, 0.75), (0, RICH, 0.6)):
        for s in (0, 180):
            t = np.linspace(0, 2 * math.pi, 40, endpoint=False)
            u, v = 0.17 * np.sin(t), 0.36 + 0.3 * np.cos(t)
            b = math.radians(turn + s)
            c.path([(x + p * math.cos(b) - q * math.sin(b), y + p * math.sin(b) + q * math.cos(b)) for p, q in zip(u, v, strict=True)],
                   color=colour, width=0.7, closed=True, fill=tint(colour, k), opacity=0.8)


@figure("o1-10-why-it-does-not-turn", size=(FULL, H), kind="energy-profile",
        alt="Energy against the angle by which one end is turned, from 0 to 180 degrees. The curve of ethene goes up to 272 kilojoules per mole at "
            "90 degrees and down again. The curve of ethane has three low waves of 12.5. Small pictures above ethene show the two halves of the "
            "cloud: side by side at 0 and 180 degrees, and crossed at 90 degrees.")
def turn(c):
    page(c, FULL, H)
    c.path([(X0, Y0), (X0 + W + 0.4, Y0)], width=0.5, arrow="->")
    c.path([(X0, Y0), (X0, Y0 + T + 0.3)], width=0.5, arrow="->")
    for a in (0, 60, 90, 120, 180):
        c.tick(at(a, 0), direction=(0, 1))
        c.text(at(a, 0), f"{a}°", pos="below", gap=4)
    for e in (0, 100, 200, 300):
        c.tick(at(0, e), direction=(1, 0))
        c.text(at(0, e), str(e), pos="left", gap=4)
    c.text((X0 + 0.15, Y0 + T + 0.25), "energy, kJ/mol", pos="right")
    words(c, X0 + W / 2, 0.25, "one end turned against the other")
    a = np.linspace(0, 180, 181)
    c.curve([at(x, ethene(x)) for x in a], color=HIGH)
    c.curve([at(x, ethane(x)) for x in a], color=LOW, dash="dashed")
    c.helper(at(90, 0), at(90, TOP))
    words(c, at(118, 0)[0], at(0, 225)[1], "ethene: 272", HIGH, "right")
    words(c, at(180, 0)[0] + 0.1, at(0, 16)[1] + 0.25, "ethane: 12.5", LOW, "right")
    ends(c, at(16, 0)[0], at(0, 150)[1], 0)
    ends(c, at(90, 0)[0], at(0, 140)[1], 90)
    ends(c, at(164, 0)[0], at(0, 150)[1], 180)
    words(c, at(92, 0)[0], at(0, 75)[1], "no overlap", RICH, "right")
