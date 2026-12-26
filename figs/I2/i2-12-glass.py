"""I2, Chapter 12, two figures with the colours of a glass: fig:exg-opening, fig:exg-three-views. The colours are drawn after the words of the
paper of 1893, light green, nearly without colour, rose. They are not measured, and how they are spread over the minutes is a guess."""

import math

from _i2 import STRUT, page
from _i2_05 import glass
from _i2_12 import END, NEEDLE
from _i2_12_draw import AMMONIA, BROMIDE, WATER_HUE, arrow, dot, flat

from chb.figlib import FULL, figure

COLOURS = "real"
STAGES = ((0, "#9ED8AE"), (5, "#CFE6D2"), (10, "#F1F1EC"), (20, "#F4D3DB"), (None, "#F0A8BC"))
FULL_SCALE = 400.0


def meter(c, x, y, value, r=0.92):
    """A half round scale from 0 to 400 with its needle."""
    at = lambda v, s: (x - s * r * math.cos(math.pi * v / FULL_SCALE), y + s * r * math.sin(math.pi * v / FULL_SCALE))
    c.path([at(FULL_SCALE * k / 40, 1.0) for k in range(41)], color="ink", width=1.2)
    c.segment((x - r, y), (x + r, y), color="ink", width=1.2)
    for v in range(0, 401, 100):
        c.segment(at(v, 0.86), at(v, 1.0), color="ink", width=1.0)
    c.segment((x, y), at(value, 0.8), color="#1D4ED8", width=2.0)
    c.circle((x, y), 0.07, fill="#1D4ED8", color="#1D4ED8", width=0.5)


@figure("i2-12-opening-green-and-pink", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Five glasses in a row, each with a meter above it. At the start light green, 190.6. After 5 minutes paler, 288.0. After 10 minutes "
            "almost no colour, 325.5. After 20 minutes a little rose, 347.8. At the end rose, 379.6.")
def opening(c):
    page(c, FULL, 2.45)
    readings = dict(NEEDLE)
    for k, (t, hue) in enumerate(STAGES):
        x = 1.45 + 2.64 * k
        value = END if t is None else readings[t]
        meter(c, x, 4.75, value)
        c.label((x, 4.35), f"{value:.1f}", pos="center", gap=0, color="#1D4ED8")
        glass(c, x, 1.05, hue, w=1.7, h=2.5)
        c.text((x, 0.45), STRUT + ("first look" if t == 0 else "at the end" if t is None else f"{t} minutes"), gap=0)


@figure("i2-12-three-views-of-an-exchange", size=(FULL, 2.4), aspect="auto", kind="three-views",
        alt="Three panels. Left: a green glass and a rose one. Middle: cobalt with four ammonia, one bromide and one free place where a bromide goes "
            "out and a water comes in. Right: the equation, one bromide out and one water in, with the charge from 1+ to 2+.")
def views(c):
    page(c, FULL, 2.4)
    for x, t in ((2.0, "(a) what you see"), (6.55, "(b) what is in it"), (11.05, "(c) what we write")):
        c.text((x, 5.75), STRUT + t, gap=0)
    for x, hue, word in ((1.1, STAGES[0][1], "at first"), (2.95, STAGES[-1][1], "later")):
        glass(c, x, 1.7, hue, w=1.5, h=2.7)
        c.text((x, 1.1), STRUT + word, gap=0)
    c.text((2.0, 0.4), STRUT + "drawn colours", gap=0, color="mutedtext")
    x, y, r = 6.55, 3.2, 1.05
    pts = flat(c, x, y, r, [AMMONIA, None, AMMONIA, AMMONIA, BROMIDE, AMMONIA], word="Co")
    p = pts[1]
    dot(c, (p[0] + 0.62, p[1] + 1.0), BROMIDE, 0.21)
    c.arrow((p[0] + 0.1, p[1] + 0.3), (p[0] + 0.42, p[1] + 0.78), color=BROMIDE, width=1.4)
    dot(c, (p[0] + 1.15, p[1] - 0.25), WATER_HUE, 0.21)
    c.arrow((p[0] + 0.85, p[1] - 0.2), (p[0] + 0.28, p[1] - 0.04), color=WATER_HUE, width=1.4)
    for k, (word, hue) in enumerate((("ammonia", AMMONIA), ("bromide", BROMIDE), ("water", WATER_HUE))):
        dot(c, (4.3 + 1.95 * k, 0.9), hue, 0.11)
        c.text((4.5 + 1.95 * k, 0.9), STRUT + word, pos="right", gap=0, color=hue)
    for yy, words in ((4.35, r"\mathrm{[CoBr_2(NH_3)_4]^{+} + H_2O}"), (2.65, r"\mathrm{[CoBr(NH_3)_4(H_2O)]^{2+}}"), (1.95, r"\mathrm{{} + Br^{-}}")):
        c.label((11.2, yy), words, pos="center", gap=0)
    c.arrow((11.2, 3.95), (11.2, 3.15), color="ink", width=1.4)
