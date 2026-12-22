"""P2, Chapter 7, fig:cat-light-off. The share of the carbon monoxide that a converter burns, against its temperature.

A model with chosen numbers, not a measurement: the crowded surface of the text with much oxygen, so the rate goes as
b/(1 + b)^2 with b = K c. K has a heat of 80 kJ/mol for the bond of CO to the metal, and the step on the surface has 50 kJ/mol
(half of the 100 of ertl2007, as at a full surface). The gas goes through the channel as in a queue, without mixing."""

import math

from _p2_07 import MARK, RED, ZERO_C, R

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

HOLD, STEP, MIDDLE = 80, 50, 200 + ZERO_C              # kJ/mol, kJ/mol, K
B_MIDDLE, TIME = 20, 11.5                              # b at 200 °C for 1 percent of CO; k times the time in the channel there


def burnt(celsius, percent):
    """The share that is burnt. Along the channel -dc/ds = k b/(1 + b)^2, with c in percent, solved for the end by halving."""
    u = 1 / (celsius + ZERO_C) - 1 / MIDDLE
    hold = B_MIDDLE * math.exp(HOLD / R * u)
    work = TIME * math.exp(-STEP / R * u) * hold
    lo, hi = 0.0, 1 - 1e-12

    def used(x):
        c = percent * (1 - x)
        return math.log(1 / (1 - x)) + 2 * hold * (percent - c) + hold ** 2 * (percent ** 2 - c ** 2) / 2

    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if used(mid) < work else (lo, mid)
    return lo


def half(percent):
    return next(t / 2 for t in range(100, 800) if burnt(t / 2, percent) >= 0.5)


HALF = {p: half(p) for p in (1, 0.25)}
assert HALF == {1: 195.5, 0.25: 159.5}


@figure("p2-07-light-off", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="The burnt share of the carbon monoxide against the temperature from 100 to 260 degrees Celsius, for two amounts in the gas. "
            "Both curves stay near zero, turn up and reach 100 percent within a few degrees. The curve for 0.25 percent goes up "
            "first, and the one for 1 percent some 30 degrees later.")
def light_off(c):
    pl.plot_frame(c, 100, 260, 0, 108, x="t", y="", xunit="°C", xticks=(100, 140, 180, 220, 260), yticks=(0, 50, 100))
    for p, colour, dash in ((0.25, MARK, "solid"), (1, RED, "dashed")):
        c.curve([(100 + i / 2, 100 * burnt(100 + i / 2, p)) for i in range(321)], color=colour, dash=dash, width=1.5)
    c.text((HALF[0.25], 50), r"0.25\,\% CO", pos="left", color=MARK, gap=8)
    c.text((HALF[1], 50), r"1\,\% CO", pos="right", color=RED, gap=8)
    c.text((100, 108), "percent burnt", pos="above right", gap=4)
