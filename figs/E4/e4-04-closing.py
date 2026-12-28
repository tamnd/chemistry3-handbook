"""E4, Chapter 4: the figure of the wrong idea and the figure of the summary."""

import math
import random

from _e4_01 import (
    BACK,
    CRUST,
    FILL,
    GREY,
    LINE,
    MAIN,
    MARK,
    MELT,
    STONE,
    arrow,
    blob,
    card,
    cross,
    curve,
    hook,
    lead,
    left,
    mark,
    page,
    rect,
    says,
    tint,
    words,
)
from _e4_04 import (
    LOWEST,
    OLIVINE,
    PLAGIOCLASE,
    PYROXENE,
    WATER,
    cut_corners,
    grain,
    grains,
    liquidus,
    shrink,
    wet_rock,
)
from chb.figlib import FULL, figure

DYE = "#9C2C6B"


@figure("e4-04-error-a-lake-below", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Two pictures. Left, the picture in our heads: a thin crust above an orange lake, with a cross through it. Right, better: a wall of green crystals that touch each other, with thin orange films only in the corners between them, a few percent melt.")
def lake(c):
    """E4, Chapter 4, fig:fdr-error-lake."""
    page(c, FULL, 2.55)
    y0, y1 = 1.55, 5.45
    words(c, 3.3, 5.95, "the picture in our heads")
    words(c, 10.0, 5.95, "better")
    a, b = 0.5, 6.1
    n = 60
    top = [(a + (b - a) * i / n, 4.55 + 0.08 * math.sin(i * 0.8)) for i in range(n + 1)]
    c.path([(a, y0), *top, (b, y0)], closed=True, color=None, width=0, fill=tint(MELT, 0.4), layer=BACK)
    c.path([(a, y1), *top, (b, y1)], closed=True, color=CRUST, width=0.8, fill=tint(CRUST, 0.45), layer=FILL)
    rect(c, a, y0, b, y1, colour=GREY, width=1.0)
    words(c, 3.3, 5.0, "crust")
    words(c, 1.85, 2.0, "a lake of melt")
    cross(c, 3.3, 3.45, 0.75, width=3.4)
    a, b = 7.2, 12.8
    wet_rock(c, [(a, y0), (b, y0), (b, y1), (a, y1)], 0.95, 12, wet=0.13, other=PYROXENE, part=0.3)
    rect(c, a, y0, b, y1, colour=GREY, width=1.0)
    hook(c, 10.75, 5.98, 0.2)
    words(c, 10.0, 1.1, "crystals that touch, and a few percent melt", colour=MELT)
    says(c, 13.35, 0.35, "drawn")


@figure("e4-04-summary-start-share-recipe", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="Four cards. Start and end: a small melting map with a rock at 20 percent, which starts at 1337 °C and ends at 1366 °C. How much: a lever with crystals, rock and melt. What first: a block of ice, a dark drop, then pale ice. Three ways: less pressure, water, heat.")
def summary(c):
    """E4, Chapter 4, fig:fdr-summary."""
    page(c, FULL, 3.55)
    xs, ys = ((0.1, 6.6), (6.85, 13.35)), ((4.95, 8.85), (0.8, 4.7))
    for (x0, x1), (y0, y1), t in ((xs[0], ys[0], "start and end"), (xs[1], ys[0], "how much"), (xs[0], ys[1], "what first"), (xs[1], ys[1], "three ways")):
        card(c, x0, y0, x1, y1, t)

    # the small map
    a, b, low, high = 0.75, 5.0, 5.45, 7.95

    def at(w, t):
        return a + (b - a) * w / 100, low + (high - low) * (t - 1290) / (1480 - 1290)

    c.path([(a, high + 0.15), (a, low), (b, low)], color=LINE, width=1.0, layer=MAIN)
    curve(c, at, liquidus, 0, LOWEST[0], colour=PYROXENE, width=2.0)
    end = next(w / 10 for w in range(360, 1000) if liquidus(w / 10) > 1480)
    curve(c, at, liquidus, LOWEST[0], end, colour=PLAGIOCLASE, width=2.0)
    c.segment(at(0, LOWEST[1]), at(100, LOWEST[1]), color=LINE, width=1.2)
    c.segment(at(20, 1290), at(20, 1450), color=GREY, width=1.1, dash="dashed")
    for t in (LOWEST[1], liquidus(20)):
        mark(c, *at(20, t))
    left(c, 4.0, 6.95, ["end: 1366 °C"], colour=MELT)
    lead(c, (3.9, 6.95), (at(20, 0)[0] + 0.12, at(0, liquidus(20))[1] + 0.03))
    left(c, 3.2, 5.72, ["start: 1337 °C"], colour=MELT)
    lead(c, (3.1, 5.75), (at(20, 0)[0] + 0.12, at(0, LOWEST[1])[1] - 0.05))

    # the lever
    p, y = 8.75, 7.35
    a, b = 7.65, 12.45
    c.segment((a, y), (b, y), width=2.4)
    c.polygon([(p, y), (p - 0.25, y - 0.45), (p + 0.25, y - 0.45)], fill=tint(STONE, 0.3), color=LINE, width=1.0, layer=MAIN)
    c.circle((a, y), 0.15, fill=OLIVINE, color=OLIVINE, width=0.6, layer=MARK)
    c.circle((b, y), 0.15, fill=MELT, color=MELT, width=0.6, layer=MARK)
    words(c, p, y - 0.75, "rock")
    words(c, a + 0.2, y + 0.48, "crystals", colour=OLIVINE)
    words(c, b, y + 0.48, "melt", colour=MELT)
    c.text((10.1, 5.75), r"$F = \dfrac{\mbox{arm to the crystals}}{\mbox{whole length}}$")

    # the block of ice
    for x, pale, drop, name in ((1.75, 0.1, 0.05, "dark drop"), (4.95, 0.94, None, "pale ice")):
        box = [(x - 0.85, 2.25), (x + 0.85, 2.25), (x + 0.85, 3.85), (x - 0.85, 3.85)]
        c.path(box, closed=True, color=DYE if drop else GREY, width=0.8, fill=tint(DYE, pale), layer=BACK)
        for g in grains(box, 0.5, 6):
            grain(c, shrink(cut_corners(g, 0.15), 0.84 if drop else 0.94), WATER, 0.86, 0.5)
        if drop:
            r, h = 0.12, 1.75
            c.path([(x, h + 2.1 * r), (x + 0.8 * r, h + 0.5 * r), (x + r, h), (x + 0.7 * r, h - 0.7 * r), (x, h - r), (x - 0.7 * r, h - 0.7 * r), (x - r, h), (x - 0.8 * r, h + 0.5 * r)],
                   closed=True, color=DYE, width=0.6, fill=DYE, layer=MARK)
        words(c, x, 1.2, name, colour=DYE if drop else WATER)
    arrow(c, (2.95, 3.05), (3.75, 3.05), width=1.8)

    # the three ways
    rng = random.Random(3)
    for y, t, colour in ((3.6, "less pressure", OLIVINE), (2.55, "water", WATER), (1.5, "heat", MELT)):
        c.path(blob(8.15, y, 0.62, 0.36, rng, 0.06), closed=True, color=OLIVINE, width=0.8, fill=tint(OLIVINE, 0.5), layer=FILL)
        left(c, 9.95, y, t, colour=colour)
        if t == "less pressure":
            arrow(c, (9.2, y - 0.35), (9.2, y + 0.38), colour=colour, width=2.2, layer=MARK)
        elif t == "water":
            c.path([(9.2, y + 0.3), (9.33, y + 0.05), (9.36, y - 0.08), (9.29, y - 0.2), (9.2, y - 0.24), (9.11, y - 0.2), (9.04, y - 0.08), (9.07, y + 0.05)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.4), layer=MARK)
        else:
            c.path([(9.2, y - 0.3), (9.02, y - 0.15), (9.04, y + 0.05), (9.14, y + 0.14), (9.18, y + 0.36), (9.34, y + 0.12), (9.38, y - 0.12)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.4), layer=MARK)
    says(c, 13.35, 0.35, "drawn")
