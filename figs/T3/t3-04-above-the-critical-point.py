"""T3, Chapter 4, fig:svt-critical. The map of carbon dioxide with its critical point."""

import math

from _t3 import GREY, ROUND, STRUT, page, tint, words
from _t3_04 import Paper, beside, dot

from chb.figlib import figure

T3P, PC = (216.58, 5.185), (304.18, 73.80)


def boiling(t):
    """The pressure in bar on the line that is straight in ln p against 1/T between the two marked points; t in kelvins."""
    b = math.log(PC[1] / T3P[1]) / (1 / T3P[0] - 1 / PC[0])
    return PC[1] * math.exp(-b * (1 / t - 1 / PC[0]))


@figure("t3-04-above-the-critical-point", size=(5.3, 3.3), kind="graph", aspect="auto",
     alt="Pressure from 1 to 400 bar in steps of ten against temperature from minus 80 to 80 degrees. Solid at the left, liquid at the top in the middle, gas below. The line between liquid and gas ends at the critical point, 31 degrees and 74 bar. Beyond it a violet region has the words one kind of fluid. A dot at 20 degrees and 1 bar marks a room.")
def critical(c):
    page(c, 5.3, 3.3)
    p = Paper(c, (1.5, 12.8), (1.5, 7.2), (-80, 80), (0.7, 400), ylog=True)
    a, b = p.at(PC[0] - 273.15, PC[1]), p.at(80, 400)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(ROUND, 0.88), color=None)
    p.left((1, 10, 100), "pressure, in bar")
    p.bottom(range(-80, 81, 40), "temperature, in °C")
    assert round(100 * abs(boiling(286.25) / 48.58 - 1)) == 1, boiling(286.25)
    c.path([p.at(T3P[0] - 273.15 + (PC[0] - T3P[0]) * k / 60, boiling(T3P[0] + (PC[0] - T3P[0]) * k / 60)) for k in range(61)], color="ink", width=1.5)
    t = p.at(T3P[0] - 273.15, T3P[1])
    sub = p.at(-78.4, 1.013)
    c.path([p.at(-80, 0.9), sub, p.at(-67, 2.45), t], color="ink", width=1.5)
    c.segment(t, p.at(-55, 400), color="ink", width=1.5)
    for q in ((a[0], b[1]), (b[0], a[1])):
        c.segment(a, q, color=ROUND, width=0.9, dash="dashed")
    dot(c, t, "dot", "ink", 0.08)
    dot(c, a, "dot", ROUND, 0.13)
    words(c, 2.3, 6.0, "solid")
    words(c, 5.6, 6.2, "liquid")
    words(c, 7.0, 3.6, "gas")
    words(c, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, ["one kind", "of fluid"], colour=ROUND)
    c.text((a[0] + 0.2, a[1] - 0.3), STRUT + "31 °C, 74 bar", pos="right", gap=0, color=ROUND)
    r = p.at(20, 1.013)
    dot(c, r, "ring", GREY, 0.1)
    beside(c, r, "a room", "right", 0.2, color="mutedtext")
