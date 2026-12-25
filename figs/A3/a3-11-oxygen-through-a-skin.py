"""A3, Chapter 11: oxygen through a skin."""

import math

from _a3_11 import (
    ANALYTE,
    DISTURB,
    INK,
    METAL,
    PART,
    WATER,
    lines,
    page,
    screen,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-11-oxygen-through-a-skin", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="From left to right a river with many oxygen molecules, a thin film, a narrow layer of salt solution and a platinum "
            "wire. Two oxygen molecules are on their way through the film. A falling line above shows much oxygen outside and none "
            "at the wire. A source of voltage and a meter for the current are joined to the wire and to a silver ring.")
def oxygen_through_a_skin(c):
    page(c, FULL, 3.0)
    c.polygon([(0.4, 0.9), (4.7, 0.9), (4.7, 4.6), (0.4, 4.6)], fill=WATER, color=None, layer=0)
    c.polygon([(4.7, 0.9), (6.6, 0.9), (6.6, 4.6), (4.7, 4.6)], fill=tint(DISTURB, 0.75), color=DISTURB, width=1.0, layer=0)
    c.polygon([(6.6, 0.9), (7.3, 0.9), (7.3, 4.6), (6.6, 4.6)], fill="#CFFAFE", color=None, layer=0)
    c.polygon([(7.3, 1.7), (9.3, 1.7), (9.3, 3.8), (7.3, 3.8)], fill=tint(METAL, 0.4), color=INK, width=1.2, layer=1)
    for y in (4.02, 1.18):
        c.polygon([(7.3, y - 0.14), (9.3, y - 0.14), (9.3, y + 0.42), (7.3, y + 0.42)] if y > 2 else [(7.3, y - 0.28), (9.3, y - 0.28), (9.3, y + 0.28), (7.3, y + 0.28)], fill="white", color=INK, width=1.0, layer=1)
    words(c, 8.3, 2.75, "platinum")
    words(c, 8.3, 4.16, "silver")
    words(c, 8.3, 1.18, "silver")

    def oxygen(x, y, a):
        for s in (-1, 1):
            c.circle((x + 0.15 * s * math.cos(a), y + 0.15 * s * math.sin(a)), 0.17, fill=ANALYTE, color="white", width=0.6, layer=3)

    for k, p in enumerate(((0.9, 1.5), (1.2, 3.0), (0.9, 4.1), (2.0, 2.2), (2.3, 3.7), (2.9, 1.4), (3.2, 2.8), (3.6, 4.1), (4.1, 1.9), (4.2, 3.3))):
        oxygen(*p, 0.9 * k)
    oxygen(5.2, 2.2, 0.4)
    oxygen(5.9, 3.2, 1.3)
    c.arrow((5.5, 2.35), (6.35, 2.5), color=ANALYTE, width=1.3)
    for x, t in ((2.5, "river"), (5.65, "film"), (6.95, "salt")):
        words(c, x, 0.5, t)
    c.path([(0.4, 6.9), (4.7, 6.9), (6.6, 5.2), (7.3, 5.1)], color=ANALYTE, width=1.7)
    c.segment((0.4, 5.1), (7.3, 5.1), color=INK, width=0.8)
    words(c, 0.5, 7.25, "oxygen outside", ANALYTE, "right")
    words(c, 7.45, 5.25, "none left at the wire", ANALYTE, "right")
    c.path([(9.3, 2.75), (10.2, 2.75)], color=INK, width=1.1)
    c.path([(9.3, 4.2), (11.5, 4.2), (11.5, 4.0)], color=INK, width=1.1)
    c.path([(10.2, 2.75), (10.2, 1.6), (10.5, 1.6)], color=INK, width=1.1)
    c.path([(12.5, 1.6), (12.8, 1.6), (12.8, 3.5), (12.5, 3.5)], color=INK, width=1.1)
    c.rounded_rect(10.5, 3.0, 12.5, 4.0, 0.1, color=PART["source"], width=1.2, fill=tint(PART["source"], 0.85))
    lines(c, 11.5, 3.7, ["a fixed", "voltage"])
    screen(c, 11.5, 1.6, "1.86 µA", 2.0, 1.1)
