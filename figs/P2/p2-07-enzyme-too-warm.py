"""P2, Chapter 7, fig:cat-enzyme-too-warm. A warm enzyme works faster and dies sooner.

Catalase of the mould Aspergillus niger, milek2018: the rate has 12.9 kJ/mol; the loss of the enzyme in 0.015 mol/L of
peroxide has the constants of Table 1, in L/(mol h). Panel (b) is computed from the two: what is left of the rate after a
time in peroxide that is kept at 0.015 mol/L, as a multiple of the rate of the fresh enzyme at 25 °C."""

import math

import numpy as np
from _p2_07 import CATALASE_EA, MARK, RED, YEAST, ZERO_C, R

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

LOSS = {35: 30.5, 40: 58.6, 45: 235.9, 50: 469.5}      # L/(mol h)
PEROXIDE_HELD = 0.015                                  # mol/L
_slope, _top = np.polyfit([1 / (t + ZERO_C) for t in LOSS], [math.log(k) for k in LOSS.values()], 1)
assert round(-_slope * R) == 159                       # kJ/mol; the paper has 158.7


def loss(celsius):
    return math.exp(_top + _slope / (celsius + ZERO_C))


def faster(celsius):
    return math.exp(-CATALASE_EA / R * (1 / (celsius + ZERO_C) - 1 / (25 + ZERO_C)))


def left(celsius, minutes):
    return faster(celsius) * math.exp(-loss(celsius) * PEROXIDE_HELD * minutes / 60)


TIMES = (1, 5, 20)
XS = [20 + i / 10 for i in range(401)]
PEAK = {m: max(XS, key=lambda x: left(x, m)) for m in TIMES}
assert [round(PEAK[m]) for m in TIMES] == [48, 39, 32], PEAK
assert round(faster(50) / faster(35), 1) == 1.3 and round(LOSS[50] / LOSS[35]) == 15


@figure("p2-07-enzyme-too-warm", size=(FULL, 2.8), panels=2, aspect="auto", share=False, kind="graph",
        alt="Two graphs against the temperature from 20 to 60 degrees Celsius. (a) From 35 to 50 degrees the rate of the reaction "
            "grows 1.3 times and the rate at which the enzyme is lost grows 15 times. (b) What is left of the rate after 1, 5 "
            "and 20 minutes: each curve rises, has a peak, at 48, 39 and 32 degrees, and falls.")
def enzyme_too_warm(a, b):
    pl.plot_frame(a, 34, 51, 0, 17, x="t", y="", xunit="°C", xticks=(35, 40, 45, 50), yticks=(1, 5, 10, 15))
    a.curve([(x / 10, loss(x / 10) / LOSS[35]) for x in range(350, 501)], color=RED, width=1.4)
    for t, k in LOSS.items():
        a.point((t, k / LOSS[35]), color=RED, r=2.2)
    a.curve([(x, faster(x) / faster(35)) for x in (35, 38, 41, 44, 47, 50)], color=YEAST, width=1.6)
    a.text((45.2, 9.5), "loss of enzyme", pos="left", color=RED)
    a.text((47.2, 1.3), "reaction", pos="above", color=YEAST, gap=3)
    a.text((34, 17), "times as fast as at 35 °C", pos="above right", gap=5)
    pl.plot_frame(b, 20, 60, 0, 1.5, x="t", y="", xunit="°C", xticks=(20, 30, 40, 50, 60), yticks=(0, 0.5, 1, 1.5))
    for m, dash, colour in zip(TIMES, ("solid", "dashed", "dotted"), (YEAST, MARK, RED), strict=True):
        b.curve([(x, left(x, m)) for x in XS], color=colour, width=1.4, dash=dash)
        b.point((PEAK[m], left(PEAK[m], m)), color=colour, r=2.2)
    b.text((PEAK[1], left(PEAK[1], 1)), "1 min", pos="above", color=YEAST, gap=4)
    b.text((51.6, 0.66), "5 min", pos="right", color=MARK, gap=3)
    b.text((44.6, 0.5), "20 min", pos="left", color=RED, gap=3)
    b.text((20, 1.5), "rate that is left", pos="above right", gap=5)
    a.caption, b.caption = "two rate constants", "after 1, 5 and 20 min of work"
