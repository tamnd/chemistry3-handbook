"""F3, Chapter 3, fig:sca-small-push-large-share. The shared push of a package, in the square of one coin and of a mean."""

import math

from _f3_03 import COINS_S, MEAN, PACKAGES, READ, deviation

from chb.figlib import FULL, figure, tint

FOUND = deviation(PACKAGES)                         # the scatter of the eight means, in grams
CHANCE = COINS_S / math.sqrt(250)                   # what the single coins put into a mean of 250
PUSH = math.sqrt(FOUND ** 2 - CHANCE ** 2)
assert round(FOUND, 4) == 0.0076 and round(CHANCE, 4) == 0.0022 and round(PUSH, 4) == 0.0073
ONE, MANY = (PUSH / COINS_S) ** 2, (PUSH / FOUND) ** 2
assert round(100 * ONE, 1) == 4.5 and round(100 * MANY) == 92


@figure("f3-03-small-push-large-share", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Three squares. The large one is the squared scatter of one coin, with the side 0.0344 grams, and a small red "
            "square in its corner is the push of the package, with the side 0.0073 grams. Beside it, at the same scale, "
            "is the square for the mean of 250 coins. It is hardly larger than the red one. A view 4.5 times as large "
            "shows the red square and a thin blue border that is left for the single coins.")
def small_push_large_share(c):
    c.view(0, 381.6, 0, 176.4)
    k = 128 / COINS_S
    y0 = 22

    def square(x, y, side, fill, colour, width=0.8):
        c.polygon([(x, y), (x + side, y), (x + side, y + side), (x, y + side)], fill=fill, color=colour, width=width)

    x1 = 8
    square(x1, y0, 128, tint(READ, 0.75), READ)
    square(x1, y0, PUSH * k, tint(MEAN, 0.5), MEAN)
    c.text((x1 + 64, y0 + 139), "one coin", gap=0)
    c.text((x1 + 72, y0 + 76), "all the rest", gap=0)
    c.text((x1 + PUSH * k + 5, y0 + 13), f"push: {100 * ONE:.1f} of 100", pos="right", gap=0, color=MEAN)
    c.text((x1 + 64, y0 - 10), "side 0.0344 g", gap=0)
    x2 = 160
    square(x2, y0, FOUND * k, tint(READ, 0.75), READ)
    square(x2, y0, PUSH * k, tint(MEAN, 0.5), MEAN)
    c.text((x2 + 9, y0 + 56), "mean of", gap=0)
    c.text((x2 + 9, y0 + 45), "250 coins", gap=0)
    c.text((x2 + 14, y0 - 10), "same scale", gap=0)
    x3, big = 224, 4.5
    side, inner = FOUND * k * big, PUSH * k * big
    for p, q in (((x2 + FOUND * k, y0), (x3, y0)), ((x2 + FOUND * k, y0 + FOUND * k), (x3, y0 + side))):
        c.segment(p, q, color="muted", width=0.5, dash="dashed")
    square(x3, y0, side, tint(READ, 0.75), READ)
    square(x3, y0, inner, tint(MEAN, 0.5), MEAN)
    c.text((x3 + side / 2, y0 + 139), "the same, 4.5 times as large", gap=0)
    c.text((x3 + inner / 2, y0 + inner / 2 + 6), f"push: {100 * MANY:.0f} of 100", gap=0)
    c.text((x3 + side / 2, y0 - 10), "side 0.0076 g", gap=0)
    c.text((x3 + side + 3, y0 + side - 3), "rest", pos="right", gap=0, color=READ)
