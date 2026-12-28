from _p8_03 import EDGE, GLASS, GREY, LEAF, STRUT, WATER, WAX, ball, floor, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-predict", size=(0.9 * FULL, 1.75), kind="drawing",
        alt="Three empty floors from the side, a glass plate, baking paper and a cabbage leaf. Above each hangs the same drop of water in "
            "the air. On each floor stands a question mark.")
def predict(c):
    page(c, 0.9 * FULL, 1.75)
    for x, words, colour in ((2.1, "glass plate", GLASS), (6.05, "baking paper", WAX), (10.0, "cabbage leaf", LEAF)):
        floor(c, x - 1.6, x + 1.6, 1.25, colour, 0.35)
        ball(c, x, 3.75, 0.42, WATER, 0.72, 1.3, edge=EDGE)
        c.arrow((x, 3.2), (x, 2.45), color=GREY, width=1.0)
        c.text((x, 1.75), STRUT + "?")
        c.text((x, 0.45), STRUT + words)
