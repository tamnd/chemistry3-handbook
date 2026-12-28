"""T6, Chapter 12, Section 12.4. One column, two clocks."""

import math

from _t6 import TANK, TUBE, curve, page, plot, says, words

from chb.figlib import FULL, figure

H = 2.75


@figure("t6-12-gas-curve-liquid-curve", size=(FULL, H), kind="graph",
        alt="Two curves of residence time against the time over the mean, one for the liquid and one for the gas of a bubble column. The curve of the liquid starts at one and falls like that of a stirred tank. The curve of the gas is a hill around one, like that of a tube with a little mixing.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.35, 12.6, 5.7), (0, 3), (0, 2), (0, 0.5, 1, 1.5, 2, 2.5, 3), (0, 0.5, 1, 1.5, 2), xlabel="time over the mean, each on its own clock", ylabel="share for each unit of time", grid=True)
    n = 20
    curve(c, at, lambda t: math.exp(-t), 0, 3, colour=TANK, width=2.4)
    curve(c, at, lambda t: n * (n * t) ** (n - 1) * math.exp(-n * t) / math.factorial(n - 1), 0, 3, colour=TUBE, width=2.4, dash="dashed", n=200)
    words(c, *at(1.35, 1.62), ["the gas: rises through once,", "close to a tube"], pos="right", colour=TUBE)
    words(c, *at(2.0, 0.55), ["the liquid: goes round many times,", "close to a stirred tank"], pos="center", colour=TANK)
    says(c, 13.35, 0.2, "model, one tank and a row of 20 tanks")
