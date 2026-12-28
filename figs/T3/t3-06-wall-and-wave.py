"""T3, Chapter 6, fig:nrj-wall-and-wave. A vessel with a hot wall, and a vessel in a microwave oven."""

import math

from _t3 import BACK, ENERGY, GREY, MAIN, MARK, WATER, arrow, page, words
from _t3_06 import rect
from chb.figlib import FULL, figure


@figure("t3-06-wall-and-wave", size=(FULL, 2.7), kind="apparatus",
        alt="Two pictures. Left a vessel with a thick red wall. Red arrows go from the wall inwards, and the liquid is dark near "
            "the wall and light in the middle. Right a vessel inside the box of an oven. A wave comes from the side. The liquid is "
            "dark in the middle, small arrows start inside it, and the wall is thin and grey.")
def views(c):
    page(c, FULL, 2.7)
    def pot(x, y, wide, high, wall_, ink):
        c.polygon([(x - wide / 2 - wall_, y + high), (x - wide / 2 - wall_, y - wall_), (x + wide / 2 + wall_, y - wall_), (x + wide / 2 + wall_, y + high),
                   (x + wide / 2, y + high), (x + wide / 2, y), (x - wide / 2, y), (x - wide / 2, y + high)], fill=ink, color=None, layer=MAIN)

    for x, inside in ((3.2, False), (9.6, True)):
        for i in range(8):
            s = i / 7
            shade = 0.92 - 0.42 * (s if inside else 1 - s)
            rect(c, x - 1.35 * (1 - 0.85 * s), 1.6 + 1.0 * s, x + 1.35 * (1 - 0.85 * s), 4.1 - 0.9 * s, None, ENERGY, shade, 0, layer=BACK)
    pot(3.2, 1.6, 2.7, 3.1, 0.22, ENERGY)
    pot(9.6, 1.6, 2.7, 3.1, 0.1, GREY)
    for y in (2.2, 2.9, 3.6):
        arrow(c, [(0.7, y), (1.55, y)], colour=ENERGY, width=1.6)
        arrow(c, [(1.9, y), (2.75, y)], colour=ENERGY)
        arrow(c, [(5.7, y), (4.85, y)], colour=ENERGY, width=1.6)
        arrow(c, [(4.5, y), (3.65, y)], colour=ENERGY)
    rect(c, 7.0, 0.95, 12.2, 5.4, "ink", None, width=1.5)
    for y in (2.35, 3.35):
        c.path([(7.05 + 0.06 * i, y + 0.16 * math.sin(i / 2.2)) for i in range(48)], color=WATER, width=1.4, layer=MARK, arrow="->")
    for k in range(6):
        t = math.radians(60 * k + 30)
        arrow(c, [(9.95 + 0.25 * math.cos(t), 2.85 + 0.25 * math.sin(t)), (9.95 + 0.75 * math.cos(t), 2.85 + 0.75 * math.sin(t))], colour=ENERGY, width=0.9)
    words(c, 3.2, 6.2, "the wall is hotter than the liquid")
    words(c, 9.6, 6.2, "the liquid is hotter than the wall")
    words(c, 3.2, 0.5, "hot jacket")
    words(c, 9.6, 0.5, "microwave oven")
