"""E1, Chapter 5, fig:tea-in-a-grain. Open and closed rooms of a grain in water, with a way of one molecule out of it."""

import random

from _e1_05 import COFFEE, CREMA, WATER, lines, page, quad, say

from chb.figlib import FULL, MARK, figure

N, W, H = 6, 1.05, 1.05


@figure("e1-05-water-in-a-grain", size=(FULL, 2.45), kind="particles",
        alt="A grain of coffee in water. The rooms at its left edge are open and nearly empty, and many dots are in the water before them. The inner rooms are full of dots, with "
            "small holes in the walls. A crooked line shows the way of one molecule from an inner room through three holes to the water.")
def grain(c):
    page(c, FULL, 2.45)
    dice = random.Random(5)
    x0, y0 = 4.3, 1.1
    quad(c, 0.1, 0.75, x0 + N * W + 0.1, y0 + 4 * H + 0.35, fill=WATER)
    for i in range(1, N + 1):
        for j in range(4):
            hole = y0 + (j + 0.5) * H + (0.16 if (i + j) % 2 else -0.16)
            c.segment((x0 + i * W, y0 + j * H), (x0 + i * W, hole - 0.13), color=COFFEE, width=3.4)
            c.segment((x0 + i * W, hole + 0.13), (x0 + i * W, y0 + (j + 1) * H), color=COFFEE, width=3.4)
    for j in range(5):
        c.segment((x0 + 0.25, y0 + j * H), (x0 + N * W, y0 + j * H), color=COFFEE, width=3.4)
    for i in range(N):
        for j in range(4):
            for _ in range((1, 7, 9, 10, 11, 11)[i]):
                c.circle((x0 + (i + 0.13 + 0.74 * dice.random()) * W, y0 + (j + 0.14 + 0.72 * dice.random()) * H), 0.05, color=None, fill=CREMA)
    for _ in range(46):
        c.circle((0.3 + 3.9 * dice.random() ** 0.8, 0.95 + 4.3 * dice.random()), 0.05, color=None, fill=CREMA)
    way = [(x0 + 3.4 * W, y0 + 1.4 * H), (x0 + 3.65 * W, y0 + 1.7 * H), (x0 + 3.2 * W, y0 + 1.8 * H), (x0 + 3.3 * W, y0 + 1.3 * H), (x0 + 3 * W, y0 + 1.5 * H - 0.17), (x0 + 2.6 * W, y0 + 1.25 * H),
           (x0 + 2.35 * W, y0 + 1.75 * H), (x0 + 2 * W, y0 + 1.5 * H + 0.17), (x0 + 1.6 * W, y0 + 1.78 * H), (x0 + 1.75 * W, y0 + 1.3 * H), (x0 + 1.25 * W, y0 + 1.2 * H), (x0 + W, y0 + 1.5 * H - 0.17),
           (x0 + 0.5 * W, y0 + 1.6 * H), (x0 - 0.1, y0 + 1.3 * H), (x0 - 0.8, y0 + 1.75 * H)]
    way = [(a, b) for a, b in way]
    c.path(way, color="#BE123C", width=1.4, arrow="->", layer=MARK)
    say(c, 2.1, 5.95, "water")
    say(c, x0 + 0.2, 5.95, "open room")
    say(c, x0 + 4.05 * W, 5.95, "closed rooms with small holes")
    lines(c, 0.1, 0.35, ("The red line is the way of one molecule. It took many steps back, too.",), pos="right", colour="mutedtext")
