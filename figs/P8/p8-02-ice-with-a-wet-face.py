import math
import random

from _p8 import EDGE, GREY, STRUT, WATER, ball, page

from chb.figlib import FULL, figure

COLOURS = "real"
S = 0.58


@figure("p8-02-ice-with-a-wet-face", size=(FULL, 2.6), kind="particles",
        alt="Rows of light round molecules in strict order at the bottom. Above them three layers of darker molecules without order. "
            "Above these is air with two single molecules. Words on the right: air, wet layer, ice.")
def wet(c):
    page(c, FULL, 2.6)
    rnd = random.Random(7)
    h = S * math.sqrt(3) / 2
    at = [(0.7 + S * (i + 0.5 * (j % 2)), 0.75 + h * j) for j in range(5) for i in range(16)]
    for x, y in at:
        ball(c, x, y, 0.27, WATER, 0.85, edge=EDGE)
    top = 0.75 + h * 4
    loose = [(0.72 + S * (i + 0.5 * (j % 2)) + rnd.uniform(-0.1, 0.1), top + 0.05 + 1.09 * h * (j - 4) + rnd.uniform(-0.1, 0.1))
             for j in range(5, 8) for i in range(16) if rnd.random() > 0.09]
    for x, y in loose:
        ball(c, x, y, 0.27, WATER, 0.45, edge=EDGE)
    for x, y in ((3.1, 5.55), (7.4, 5.9)):
        ball(c, x, y, 0.27, WATER, 0.45, edge=EDGE)
    for y, words in ((5.7, "air"), (top + 1.05, "wet layer: no order"), (1.7, "ice: rows in order")):
        c.text((10.2, y), STRUT + words, pos="right", gap=0, color=GREY if words == "air" else EDGE)
