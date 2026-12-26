"""T2, Chapter 11, fig:scd-channels-in-a-cake. A cake with a crack from the top to the cloth. Nearly all the clean water goes through the
crack."""

import math

from _t2 import BACK, FILL, STILL, SUGAR, WATER, page, tint, words
from _t2_01 import rect
from _t2_11 import bed, grains
from chb.figlib import figure


@figure("t2-11-channels-in-a-cake", size=((4.77), 2.8), kind="drawing",
        alt="A layer of brown grains on a cloth with clean water over it. A crack runs through the layer. A thick arrow goes "
            "through the crack, and thin short arrows end in the grains beside it.")
def views(c):
    page(c, (4.77), 2.8)
    x0, x1, y0, y1 = 0.6, 8.2, 1.6, 4.9
    rect(c, x0, y1, x1, 6.3, colour=None, fill=WATER, k=0.8, width=0, layer=BACK)
    rect(c, x0, y0, x1, y1, colour=None, fill=SUGAR, k=0.72, width=0, layer=BACK)
    crack = lambda y: 4.4 + 0.18 * math.sin(2.1 * y)
    half = lambda y: 0.13 + 0.05 * (y - y0)
    grains(c, [p for p in bed(x0, y0, x1, y1, 0.2, seed=5) if abs(p[0] - crack(p[1])) > half(p[1]) + 0.2], 0.2)
    ys = [y0 + (y1 - y0) * i / 20 for i in range(21)]
    c.path([(crack(y) - half(y), y) for y in ys] + [(crack(y) + half(y), y) for y in reversed(ys)], closed=True, color=None, fill=tint(WATER, 0.6), layer=FILL)
    c.path([(crack(y), y) for y in reversed([1.0, 1.3, *ys, 5.4])], color=WATER, width=3.4, arrow="->")
    for x in (1.3, 2.4, 3.4, 5.6, 6.6, 7.6):
        c.arrow((x, 5.5), (x, 4.55), color=WATER, width=0.9)
    c.segment((x0, y0 - 0.06), (x1, y0 - 0.06), color=STILL, width=2.8, dash="dotted")
    for x in (x0, x1):
        c.segment((x, 6.5), (x, 1.3), color="ink", width=1.4)
    words(c, 8.5, 5.7, "clean water", pos="right", colour=WATER)
    words(c, 8.5, 3.6, ["the dirt stays", "between the grains"], pos="right", colour=SUGAR)
    words(c, 8.5, 1.5, "cloth", pos="right", colour=STILL)
    words(c, 4.9, 0.75, "the water took the crack", pos="right", colour=WATER)
