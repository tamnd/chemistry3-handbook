"""A3, Chapter 10: knock or spray."""

import math

from _a3_10 import (
    ANALYTE,
    GREY,
    INK,
    METAL,
    RIGHT,
    WRONG,
    ion,
    lines,
    page,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-10-knock-or-spray", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Two sources. Left, in the empty room: a fast electron flies past a molecule, and afterwards the molecule is an ion "
            "with a plus and two electrons fly away. Right, at the door: a needle sprays drops with many plus signs; each next drop "
            "is smaller, and at the end single ions fly through a small hole.")
def knock_or_spray(c):
    page(c, FULL, 2.75)
    for x0, x1, t in ((0.2, 6.2, "an electron knocks one out"), (6.5, 13.25, "a charged drop dries")):
        c.rounded_rect(x0, 0.2, x1, 6.75, 0.15, color=METAL, width=0.8)
        words(c, (x0 + x1) / 2, 6.4, t)

    def minus(x, y):
        c.circle((x, y), 0.15, fill="white", color=RIGHT, width=1.2, layer=3)
        c.segment((x - 0.08, y), (x + 0.08, y), color=RIGHT, width=1.1, layer=3)

    minus(0.7, 5.1)
    c.arrow((0.95, 5.05), (2.0, 4.75), color=RIGHT, width=1.3)
    c.circle((2.45, 4.55), 0.34, fill="white", color=ANALYTE, width=1.5)
    words(c, 3.1, 4.55, "molecule", pos="right")
    c.arrow((2.45, 3.95), (2.45, 2.75), color=GREY, width=1.1)
    ion(c, 2.45, 2.2, 0.34)
    words(c, 2.45, 1.55, "ion", ANALYTE)
    for a, b in (((2.95, 2.45), (4.1, 2.95)), ((2.95, 2.0), (4.1, 1.6))):
        c.arrow(a, b, color=RIGHT, width=1.3)
        minus(b[0] + 0.25, b[1])
    lines(c, 5.2, 2.4, ["two", "electrons"], RIGHT)
    words(c, 3.2, 0.6, "for a gas, in the empty room", "mutedtext")
    c.polygon([(6.6, 4.35), (7.6, 4.35), (8.15, 4.15), (7.6, 3.95), (6.6, 3.95)], fill=tint(METAL, 0.4), color=INK, width=0.9)
    words(c, 7.25, 4.75, "needle")
    x = 8.7
    for r, n in ((0.5, 9), (0.36, 7), (0.24, 5)):
        c.circle((x, 4.15), r, fill=tint(ANALYTE, 0.85), color=ANALYTE, width=1.0)
        for k in range(n):
            t = 2 * math.pi * k / n
            px, py, s = x + (r - 0.07) * math.cos(t), 4.15 + (r - 0.07) * math.sin(t), 0.05
            c.segment((px - s, py), (px + s, py), color=WRONG, width=0.8)
            c.segment((px, py - s), (px, py + s), color=WRONG, width=0.8)
        x += 1.08
    for x, y in ((11.7, 4.15), (11.45, 4.55), (11.4, 3.75), (12.75, 4.15)):
        ion(c, x, y, 0.15)
    for y0, y1 in ((2.6, 3.95), (4.35, 5.7)):
        c.polygon([(12.15, y0), (12.3, y0), (12.3, y1), (12.15, y1)], fill=tint(METAL, 0.3), color=INK, width=0.9)
    words(c, 12.2, 2.3, "door")
    lines(c, 9.5, 3.1, ["the liquid leaves as a vapour,", "the charge stays"])
    words(c, 9.9, 0.6, "for a liquid, in the air of the room", "mutedtext")
    c.arrow((8.3, 1.6), (11.4, 1.6), color=GREY, width=1.1)
    words(c, 9.85, 1.25, "smaller and smaller", "mutedtext")
