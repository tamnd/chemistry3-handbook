"""A3, Chapter 14: two pans one oven."""

from _a3_14 import (
    ANALYTE,
    GREY,
    INK,
    PART,
    WATER,
    end,
    hill,
    leaning,
    page,
    rect,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-14-two-pans-one-oven", size=(FULL, 2.7), aspect="auto", kind="apparatus",
        alt="Left: a closed oven with two pans on one heated plate. The left pan holds a sample that melts, the right pan is empty. "
            "Thick arrows of heat go into the left pan, thin ones into the right pan. Right: a curve of the difference of the two "
            "heats against the temperature. It is flat, rises to a hill while the sample melts, and is flat again.")
def two_pans_one_oven(c):
    page(c, FULL, 2.7)
    c.rounded_rect(0.3, 1.0, 6.7, 5.9, 0.2, color=INK, width=1.4, fill=tint(GREY, 0.93))
    words(c, 3.5, 5.45, "one oven, the same step each minute")
    rect(c, 0.8, 1.35, 6.2, 1.8, tint(PART["source"], 0.6), PART["source"])
    words(c, 3.5, 0.6, "heater", PART["source"])
    for x, wide, t in ((2.0, 3.2, "sample"), (5.0, 1.0, "empty")):
        c.path([(x - 0.9, 3.75), (x - 0.9, 3.1), (x + 0.9, 3.1), (x + 0.9, 3.75)], color=INK, width=1.8)
        words(c, x, 4.55, t)
        for d in (-0.5, 0, 0.5):
            c.arrow((x + d, 1.95), (x + d, 2.95), color=PART["source"], width=wide)
    c.polygon([(1.14, 3.14), (2.86, 3.14), (2.86, 3.4), (1.14, 3.4)], fill=WATER, color=None)
    for d in (-0.66, -0.24, 0.18, 0.6):
        c.polygon([(1.88 + d, 3.2), (2.16 + d, 3.2), (2.2 + d, 3.46), (2.02 + d, 3.62), (1.86 + d, 3.44)], fill="white", color=ANALYTE, width=0.9, layer=3)
    c.path([(8.0, 5.0), (8.0, 1.3), (13.1, 1.3)], color=INK, width=0.9)
    x = 0.02
    top = leaning(x, end(x))
    path = [(8.0, 1.9), *[(8.0 + (t - 375) * 0.2, 1.9 + 2.6 * v / top) for t, v in hill(x, 376)], (13.0, 1.9)]
    c.path(path, color=ANALYTE, width=1.7)
    c.segment((8.0, 1.9), (13.0, 1.9), color=GREY, width=0.7, dash="dotted")
    words(c, 7.9, 5.35, "extra heat for the sample", pos="right")
    words(c, 10.5, 0.85, "temperature")
    words(c, 8.55, 3.6, "it melts here", pos="right")
    c.arrow((10.6, 3.45), (11.65, 3.05), color="ink", width=0.8)
