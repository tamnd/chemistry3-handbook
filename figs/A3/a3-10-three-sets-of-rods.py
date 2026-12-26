"""A3, Chapter 10: three sets of rods."""

import random

from _a3_10 import (
    ANALYTE,
    DISTURB,
    GREY,
    HEAVY,
    PART,
    RIGHT,
    cross,
    ion,
    other,
    page,
    pair,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-10-three-sets-of-rods", size=(FULL, 2.75), aspect="auto", kind="apparatus",
        alt="Three sets of rods in a row. Ions of many kinds enter. The first set lets 195 pass and stops the others. In the "
            "middle, among balls of a gas, the ions break. The last set lets only the piece with 138 pass, to the detector at the "
            "right.")
def three_sets_of_rods(c):
    page(c, FULL, 2.75)
    for x0, x1, t, u in ((1.9, 4.9, "choose 195", "0.001 Pa"), (5.6, 8.6, "break", "0.1 Pa, some gas"), (9.3, 12.0, "choose 138", "0.001 Pa")):
        pair(c, x0, x1, 3.7, 1.9)
        words(c, (x0 + x1) / 2, 5.5, t)
        words(c, (x0 + x1) / 2, 1.95, u, "mutedtext")
    for x, y in ((0.4, 4.4), (0.95, 3.1), (1.35, 4.3)):
        other(c, x, y, 0.15)
    for x, y in ((0.55, 3.5), (1.15, 3.7)):
        ion(c, x, y, 0.2)
    c.path([(1.6 + 1.5 * t / 20, 3.9 + 0.55 * (t / 20) ** 2) for t in range(21)], color=DISTURB, width=1.2, dash="dashed")
    cross(c, 3.1, 4.45, 0.14, DISTURB)
    for x in (2.3, 3.3, 4.3, 5.3):
        ion(c, x, 3.7, 0.2)
    rnd = random.Random(3)
    for k in range(11):
        c.circle((5.75 + 0.27 * k, 3.7 + rnd.choice((-1, 1)) * rnd.uniform(0.28, 0.6)), 0.1, fill=tint(GREY, 0.6), color=GREY, width=0.6)
    for x, y in ((6.6, 3.7), (7.6, 3.7), (8.9, 3.7), (10.0, 3.7), (11.0, 3.7), (12.3, 3.7)):
        ion(c, x, y, 0.14, RIGHT)
    for x, y in ((7.15, 3.5), (8.15, 3.9), (9.2, 3.45)):
        other(c, x, y, 0.09, HEAVY)
    c.polygon([(12.7, 2.9), (13.0, 2.9), (13.0, 4.5), (12.7, 4.5)], fill=tint(PART["detector"], 0.4), color=PART["detector"], width=0.9)
    words(c, 13.25, 5.0, "detector", PART["detector"], "left")
    words(c, 0.2, 1.2, "blue: 195, whole", ANALYTE, "right")
    words(c, 3.8, 1.2, "green: the piece 138", RIGHT, "right")
    words(c, 7.75, 1.2, "purple: other pieces", HEAVY, "right")
    words(c, 11.3, 1.2, "orange: others", DISTURB, "right")
    words(c, 6.7, 0.5, "the empty rooms and the pumps are left out", "mutedtext")
