"""M3, Chapter 3, Section 3.2: the lines of the plate, its cell, narrow and broad lines, and a glass."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m3_03 import (
    BLUE,
    CLAY,
    EDGE,
    GREY,
    HUE,
    SEA,
    VIOLET,
    angle,
    bell,
    bold,
    ce,
    cell,
    computed,
    foot,
    hill,
    lines,
    page,
    pattern,
    rows,
    say,
)
from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

FOUR = (25.58, 35.15, 37.78, 43.36)


@figure("m3-03-lines-of-alumina", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="The pattern of alumina between 20 and 70 degrees, a row of thin peaks. Four carry their angle: 25.58, 35.15, 37.78 and 43.36 degrees.")
def row(c):
    page(c, FULL, 2.4)
    f = foot(c, (0.3, 0.75, 12.3, 5.6), 20, 70, range(20, 71, 10), top=1.1)
    pattern(c, f, computed(), CLAY, wide=0.3)
    for at, high in computed():
        if min(abs(at - u) for u in FOUR) < 0.02:
            put = f(at, high)
            say(c, put[0] + (0.1 if at > 36 else -0.1 if at > 30 else 0), put[1] + 0.26, f"{at:.2f}°", pos="right" if at > 36 else "left" if at > 30 else "center")


@figure("m3-03-cell-of-alumina", size=(FULL, 3.4), aspect="auto", kind="crystal",
        alt="On the left the tall cell of alumina with six layers of oxygen and aluminium between them, 476 pm wide and 1299 pm high. On the "
            "right one layer of oxygen from above, packed closely, with aluminium in two of three holes and the third hole empty.")
def crystal(c):
    page(c, FULL, 3.4)
    cell(c, 2.9, 4.4, 0.52, turn=20, tilt=8)
    c.arrow((5.35, 4.4), (5.35, 7.6), color=GREY, width=0.8)
    c.arrow((5.35, 4.4), (5.35, 1.2), color=GREY, width=0.8)
    say(c, 5.5, 4.4, "1299 pm", pos="right")
    say(c, 2.7, 0.25, "edge below: 476 pm")
    say(c, 10.2, 8.05, bold("one layer from above"))
    s, r = 1.32, 0.62
    for j in range(4):
        for i in range(4):
            c.circle((7.75 + s * i + 0.5 * s * (j % 2), 2.6 + s * math.sqrt(3) / 2 * j), r, n=60, fill=tint(CLAY, 0.72), color=CLAY, width=0.9)
    for j in range(3):
        for i in range(3):
            x, y = 7.75 + s * i + s * (0.5 if j % 2 == 0 else 1.0), 2.6 + s * math.sqrt(3) / 2 * (j + 1 / 3)
            full = i != (1 if j % 2 == 0 else 2)                                      # the empty places are the root of 3 edges apart
            c.circle((x, y), 0.2, n=40, fill="#94A3B8" if full else "white", color=EDGE, width=1.0, dash="solid" if full else "dashed")
    c.circle((7.2, 1.35), 0.24, fill=tint(CLAY, 0.72), color=CLAY, width=0.9)
    say(c, 7.55, 1.35, "oxygen", pos="right")
    c.circle((9.35, 1.35), 0.18, fill="#94A3B8", color=EDGE, width=1.0)
    say(c, 9.65, 1.35, "aluminium", pos="right")
    c.circle((7.2, 0.75), 0.18, fill="white", color=EDGE, width=1.0, dash="dashed")
    say(c, 7.55, 0.75, "empty hole, one of three", pos="right")


@figure("m3-03-check-is-it-alumina", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Three patterns A, B and C one below the other, between 20 and 50 degrees, with broken marks at 25.58, 35.15, 37.78 and 43.36 degrees. "
            "In A each strong line stands one to two degrees to the left of a mark. In B they stand on the marks. In C the strongest line "
            "stands at 29.4 degrees, and one line at 43.1 is near the last mark.")
def check(c):
    page(c, FULL, 3.4)
    for k, (name, solid) in enumerate((("A", "Cr2O3"), ("B", "Al2O3"), ("C", "CaCO3-calcite"))):
        y = 6.05 - 2.65 * k
        f = foot(c, (1.0, y, 12.3, y + 2.2), 20, 50, range(20, 51, 5), numbers=k == 2, words=r"2\theta\,/\,{}^\circ" if k == 2 else "", top=1.05)
        for at in FOUR:
            c.segment(f(at, 0), f(at, 1.05), color=EDGE, width=0.9, dash="dashed")
        pattern(c, f, lines(solid), GREY, wide=0.25)
        say(c, 0.4, y + 1.2, bold(name))


@figure("m3-03-narrow-and-broad", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="One line at 35.15 degrees drawn three times with equal area. For crystals of 200 nm it is a high needle, for 40 nm a peak 0.21 "
            "degrees wide at half its height, and for 10 nm a low hill 0.83 degrees wide.")
def width(c):
    page(c, FULL, 2.6)
    f = foot(c, (0.4, 0.75, 12.3, 6.3), 34, 36.4, (34, 34.5, 35, 35.5, 36), top=21)
    x = np.linspace(34, 36.4, 3000)
    for size, hue, spot, side in ((200, CLAY, (35.2, 16), "right"), (40, BLUE, (35.28, 4.3), "right"), (10, SEA, (35.75, 1.9), "right")):
        w = math.degrees(0.9 * 0.15406 / (size * math.cos(math.radians(35.15 / 2))))
        c.path(f.pts(x, 0.8279 / w * bell(x, 35.15, w)), color=hue, width=1.5)
        say(c, *f(*spot), f"{size} nm: {w:.2f}° wide", pos=side, color=hue)
    say(c, 0.5, 6.1, "model, equal areas", pos="right")


@figure("m3-03-glass-has-a-hill", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two patterns between 10 and 65 degrees. Quartz above has thin lines, the strongest at 26.6 degrees. Silica glass below has one soft hill with its top at 21.6 degrees.")
def glass(c):
    page(c, FULL, 2.7)
    f = foot(c, (0.3, 3.75, 12.3, 6.6), 10, 65, range(10, 66, 10), numbers=False, words="", top=1.1)
    pattern(c, f, lines("SiO2-quartz"), SEA, wide=0.35)
    say(c, 11.9, 6.2, "quartz: a crystal", pos="left")
    say(c, *(f(26.64, 1.0) + np.array([0.2, 0])), "26.6°", pos="right")
    f = foot(c, (0.3, 0.75, 12.3, 3.3), 10, 65, range(10, 66, 10), top=1.1)
    pts = hill(f, top=0.55, at=angle(410.7))
    c.path([f(10, 0), *pts, f(65, 0)], color=None, closed=True, fill=tint(VIOLET, 0.85))
    c.path(pts, color=VIOLET, width=1.4)
    say(c, *(f(angle(410.7), 0.55) + np.array([0, 0.3])), "21.6°")
    say(c, 11.9, 2.7, "silica glass (shape: model)", pos="left")
