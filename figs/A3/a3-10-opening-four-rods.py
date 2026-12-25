"""A3, Chapter 10: opening four rods."""

import math
import random

from _a3_10 import (
    ANALYTE,
    BLANK,
    GREY,
    HEAVY,
    INK,
    METAL,
    ion,
    other,
    page,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-10-opening-four-rods", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Four metal rods lie side by side in an empty glass tube. A crowd of ions of many sizes and marks comes from the left. "
            "Only blue ions of one kind leave at the right.")
def opening_four_rods(c):
    page(c, FULL, 2.5)
    c.rounded_rect(3.0, 1.0, 10.4, 5.4, 0.5, color=tint(GREY, 0.3), width=1.2)
    words(c, 6.7, 5.72, "an empty tube", "mutedtext")

    def bar(u, v):
        x, y, r = 4.2 + 0.55 * u, 3.15 + v + 0.3 * u, 0.3
        c.polygon([(x, y - r), (x + 4.8, y - r), (x + 4.8, y + r), (x, y + r)], fill=tint(METAL, 0.35), color=INK, width=0.9)
        c.path([(x + 4.8 + 0.5 * r * math.cos(t / 10), y + r * math.sin(t / 10)) for t in range(63)], color=INK, width=0.9, closed=True, fill=tint(METAL, 0.7))
        c.path([(x + 0.5 * r * math.cos(t / 10), y + r * math.sin(t / 10)) for t in range(63)], color=INK, width=0.9, closed=True, fill=tint(METAL, 0.1))

    bar(1.35, 0)
    bar(0, 1.25)
    for x in (4.9, 6.1, 7.3, 8.5, 11.0, 11.8, 12.6):
        ion(c, x, 3.15, 0.17)
    bar(0, -1.25)
    bar(-1.35, -0.1)
    rnd = random.Random(4)
    spots = []
    while len(spots) < 24:
        p = (rnd.uniform(0.35, 2.6), rnd.uniform(1.7, 4.7))
        if all(math.dist(p, q) > 0.42 for q in spots):
            spots.append(p)
    for k, (x, y) in enumerate(spots):
        if k % 6 == 0:
            ion(c, x, y, 0.17)
        elif k % 2:
            other(c, x, y, rnd.uniform(0.09, 0.17))
        else:
            c.circle((x, y), rnd.uniform(0.08, 0.2), fill="white", color=[BLANK, HEAVY][k % 4 // 2], width=1.2)
    words(c, 1.5, 0.5, "a thousand kinds")
    words(c, 6.7, 0.5, "four rods, each with a voltage")
    words(c, 11.9, 0.5, "one kind", ANALYTE)
    c.arrow((0.6, 1.2), (2.4, 1.2), width=1.1)
    c.arrow((11.0, 2.4), (12.8, 2.4), width=1.1)
