"""A3, Chapter 11: strip with an enzyme."""

import math

from _a3_11 import (
    ANALYTE,
    DISTURB,
    INK,
    METAL,
    RIGHT,
    other,
    page,
    screen,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-11-strip-with-an-enzyme", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A strip cut along its length. Above the electrode there is a layer with three enzymes, each with a pocket. A blue six- "
            "sided glucose sits in one pocket. A square, the other sugar, stays outside. A round helper carries two electrons from "
            "an enzyme to the electrode, and a wire goes to a meter.")
def strip_with_an_enzyme(c):
    page(c, FULL, 2.8)
    c.polygon([(0.6, 0.9), (10.0, 0.9), (10.0, 1.5), (0.6, 1.5)], fill=tint(METAL, 0.35), color=INK, width=1.1)
    words(c, 5.3, 1.2, "small electrode")

    def sugar(x, y, r=0.3):
        c.polygon([(x + r * math.cos(math.pi * k / 3), y + r * math.sin(math.pi * k / 3)) for k in range(6)], fill=ANALYTE, color=ANALYTE, width=0.8, layer=3)

    for x in (2.0, 5.2, 8.4):
        c.path([(x - 1.0, 3.1), (x - 0.9, 3.95), (x - 0.32, 4.1), (x - 0.34, 3.72), (x - 0.17, 3.45), (x + 0.17, 3.45), (x + 0.34, 3.72), (x + 0.32, 4.1), (x + 0.9, 3.95),
                (x + 1.0, 3.1), (x + 0.6, 2.55), (x - 0.6, 2.55)], color=RIGHT, width=1.5, fill=tint(RIGHT, 0.75), closed=True)
        words(c, x, 2.95, "enzyme", RIGHT)
    sugar(5.2, 3.76, 0.29)
    sugar(2.4, 5.0)
    sugar(3.9, 5.7)
    sugar(9.3, 5.6)
    for p in ((7.6, 4.85), (6.6, 5.6), (1.0, 5.6)):
        other(c, *p, 0.27)
    c.arrow((2.35, 4.65), (2.1, 4.05), color=ANALYTE, width=1.2)
    c.circle((6.75, 2.1), 0.27, fill="#FDE68A", color="#A16207", width=1.3, layer=3)
    c.arrow((5.95, 2.5), (6.45, 2.25), color="#A16207", width=1.3)
    c.arrow((6.8, 1.8), (6.8, 1.52), color="#A16207", width=1.3)
    words(c, 7.15, 2.1, "helper with 2 electrons", "#A16207", "right")
    c.path([(10.0, 1.2), (11.9, 1.2), (11.9, 2.4)], color=INK, width=1.1)
    screen(c, 11.9, 2.95, "current", 2.2, 1.1)
    sugar(10.7, 5.6, 0.25)
    words(c, 11.1, 5.6, "glucose", ANALYTE, "right")
    other(c, 10.7, 4.8, 0.24)
    words(c, 11.1, 4.8, "table sugar", DISTURB, "right")
    words(c, 5.3, 6.4, "a drop of thin juice", "mutedtext")
