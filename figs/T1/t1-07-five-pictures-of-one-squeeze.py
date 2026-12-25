"""T1, Chapter 7, Section 3. A piston comes down on propane and butane at 20 degrees Celsius: five moments."""

import math

from _t1 import arrow, page, words
from _t1_07 import BACK, BETA, GREY, METAL, WATER, X, Y, bubble, dew, rect, rows_of, scattered, tint

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 3.4
W, GAP, FLOOR, WALL, R = 2.36, 0.3, 1.15, 7.7, 0.072
assert (round(12 * X), round(12 * Y), round(24 * BETA)) == (4, 8, 12)
assert (round(dew(0.5), 2), round(bubble(0.5), 2)) == (3.33, 5.22)


@figure("t1-07-five-pictures-of-one-squeeze", size=(FULL, H), kind="particles",
        alt="Five tanks side by side, each with the same 24 molecules, 12 propane in red and 12 butane in grey. A piston stands lower in each one. At 2.5 bar all molecules fly far apart. At 3.33 bar a first drop hangs at the wall, with one propane and four butane. At 4.2 bar there is a layer of liquid with 4 propane and 8 butane, and above it a vapour with 8 propane and 4 butane. At 5.22 bar almost all is liquid, and a last bubble under the piston has four propane and one butane. Above that all is liquid.")
def way(c):
    page(c, FULL, H)
    tops = (6.7, 5.6, 4.2, 3.35, 3.0)
    for k, (top, name) in enumerate(zip(tops, ("2.5 bar", "3.33 bar", "4.2 bar", "5.22 bar", "more"))):
        a = 0.2 + k * (W + GAP)
        b = a + W
        c.path([(a, WALL), (a, FLOOR), (b, FLOOR), (b, WALL)], width=1.4)
        rect(c, a + 0.03, top, b - 0.03, top + 0.28, width=1.0, fill=tint(METAL, 0.3))
        rect(c, a + W / 2 - 0.1, top + 0.28, a + W / 2 + 0.1, 7.95, width=0.8, fill=tint(METAL, 0.5))
        words(c, a + W / 2, 0.72, name)
        blue = tint(WATER, 0.88)
        if k == 0:
            scattered(c, a + 0.05, FLOOR + 0.05, b - 0.05, top - 0.05, "PB" * 12, R, seed=3, apart=0.07)
        if k == 1:
            c.path([(a + 0.02 + 0.84 * math.cos(math.pi * i / 24), 2.38 + 0.8 * math.sin(math.pi * i / 24)) for i in range(-12, 13)], closed=True, color=WATER, width=1.0, fill=blue, layer=BACK)
            rows_of(c, a + 0.12, 1.72, a + 0.78, 2.98, "PBBBB", 1, R, seed=2, jitter=0)
            scattered(c, a + 0.05, FLOOR + 0.04, b - 0.05, top - 0.05, "P" * 11 + "B" * 8, R, seed=5, keep_out=(a, 1.62, a + 0.86, 3.15))
        if k == 2:
            rect(c, a, FLOOR, b, 2.05, colour=None, fill=blue, layer=BACK)
            c.segment((a, 2.05), (b, 2.05), color=WATER, width=1.0)
            rows_of(c, a + 0.05, FLOOR + 0.05, b - 0.05, 2.02, "P" * 4 + "B" * 8, 4, R, seed=6, jitter=0.01)
            scattered(c, a + 0.05, 2.12, b - 0.05, top - 0.05, "P" * 8 + "B" * 4, R, seed=8)
        if k > 2:
            rect(c, a, FLOOR, b, top, colour=None, fill=blue, layer=BACK)
        if k == 3:
            c.path([(a + W / 2 + 0.86 * math.cos(math.pi * i / 24), top - 0.82 * math.sin(math.pi * i / 24)) for i in range(25)], closed=True, color=WATER, width=1.0, fill="white", layer=BACK)
            scattered(c, a + 0.42, 2.6, a + 1.94, top - 0.02, "PPPPB", R, seed=4)
            rows_of(c, a + 0.05, FLOOR + 0.04, b - 0.05, 2.52, "P" * 8 + "B" * 11, 4, R, seed=3, jitter=0.01)
        if k == 4:
            rows_of(c, a + 0.05, FLOOR + 0.05, b - 0.05, top - 0.05, "PB" * 12, 4, R, seed=9, jitter=0.01)
    arrow(c, [(0.4, 8.3), (13.0, 8.3)], colour=GREY)
    words(c, 6.7, 0.2, "the drop and the bubble are drawn large", colour=GREY)
    pt.not_to_scale(c, (11.5, 0.12))
