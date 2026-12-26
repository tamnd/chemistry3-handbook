"""P7, Chapter 13, fig:pwr-three-losses. A working cell: what you see, where the volts stay, and the shape of each loss."""

import math

from _p7_13 import GREY, METAL, STRUT, WALK, WATER, WAY, box, electron, ion, lamp, liquid, page, plate, tint

from chb.figlib import BACK, FULL, MARK, figure

NAMES = ("the step", "the walk", "the way")
COLOUR = ("accent", WALK, WAY)
X = (4.6, 7.9, 11.2)


@figure("p7-13-three-losses", size=(FULL, 3.5), kind="three-views",
        alt="Left: a cell with a lamp that glows and a meter that shows 0.62 where 1.18 is expected. Right, three columns. The step: an electron crosses from metal to a particle; its loss jumps up at "
            "once and then hardly grows. The walk: ions move through a wall; its loss is a straight line. The way: particles come from far to the metal and few are left there; its loss is small for long and "
            "then shoots up.")
def three(c):
    page(c, FULL, 3.5)
    # what you see
    liquid(c, 0.35, 3.2, 2.75, 5.3)
    plate(c, 0.6, 3.45, 0.85, 6.1)
    plate(c, 2.25, 3.45, 2.5, 6.1)
    c.path([(0.35, 5.7), (0.35, 3.2), (2.75, 3.2), (2.75, 5.7)], width=1.1)
    c.path([(0.72, 6.1), (0.72, 7.6), (2.38, 7.6), (2.38, 6.1)], width=1.0)
    lamp(c, 1.55, 7.6, 0.3)
    box(c, 0.95, 6.35, 2.15, 6.95, fill="white", layer=MARK)
    c.text((1.55, 6.65), "0.62 V")
    c.text((1.55, 2.75), STRUT + "at rest: 1.18 V")
    c.text((1.55, 8.4), STRUT + r"\textbf{you see}")
    for x, name, colour in zip(X, NAMES, COLOUR, strict=True):
        c.text((x, 8.4), STRUT + r"\textbf{" + name + "}", color="ink")
        box(c, x - 1.35, 5.2, x + 1.35, 7.95, colour=None, fill=tint(WATER, 0.88), layer=BACK)
    # the step
    x = X[0]
    box(c, x - 1.35, 5.2, x - 0.45, 7.95, colour=METAL, fill=tint(METAL, 0.75), layer=BACK)
    electron(c, x - 0.75, 6.6, 0.15)
    c.arrow((x - 0.5, 6.6), (x + 0.32, 6.6), width=1.5, color="accent", layer=MARK)
    c.circle((x + 0.7, 6.6), 0.32, width=0.9, fill="white", layer=MARK)
    # the walk
    x = X[1]
    box(c, x - 0.7, 5.2, x + 0.7, 7.95, colour=GREY, fill="white", layer=BACK, width=0.6)
    for k, y in enumerate((5.75, 6.6, 7.45)):
        ion(c, x - 0.95 + 0.25 * k, y, 1, 0.17)
        c.arrow((x - 0.65 + 0.25 * k, y), (x + 0.15 + 0.25 * k, y), width=1.2, color=WALK, layer=MARK)
    # the way
    x = X[2]
    box(c, x - 1.35, 5.2, x - 0.95, 7.95, colour=METAL, fill=tint(METAL, 0.75), layer=BACK)
    for dx, y in ((-0.35, 6.9), (0.25, 5.8), (0.35, 7.45), (0.75, 6.55), (1.1, 7.7), (1.12, 5.5), (1.1, 6.95), (0.72, 5.45), (0.8, 7.2), (1.13, 6.2)):
        c.circle((x + dx, y), 0.12, width=0.7, fill="white", layer=MARK)
    c.arrow((x + 0.4, 6.35), (x - 0.75, 6.35), width=1.5, color=WAY, layer=MARK)
    # the shapes
    for k, (x, colour) in enumerate(zip(X, COLOUR, strict=True)):
        a, b, y0 = x - 1.2, x + 1.2, 1.3
        c.arrow((a, y0), (b + 0.15, y0), width=0.7)
        c.arrow((a, y0), (a, 4.5), width=0.7)
        pts = []
        for i in range(121):
            t = 0.002 + 0.955 * i / 120
            v = (0.52 * (1 + 0.16 * math.log(t)) + 0.23, 0.75 * t, -0.22 * math.log(1 - t))[k]
            pts.append((a + 2.3 * t, y0 + 3.4 * max(0, v)))
        if k == 0:
            pts = [(a, y0), *pts]
        c.curve(pts, color=colour, width=1.8)
        c.text((x, 0.75), STRUT + "current")
        c.text((a + 0.15, 4.45), STRUT + "loss", pos="right", gap=1)
