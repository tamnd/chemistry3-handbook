"""E1, Chapter 4, fig:sun-cream. A sunscreen as drops of oil in water, with the filter molecules in the oil and grains between."""

import random

from _e1_04 import BACK, GREY, OCR, SKIN, lines, page, polar, quad, say, tint
from _e1_tails import coat

from chb.figlib import FULL, MAIN, figure


@figure("e1-04-cream-as-drops", size=(FULL, 2.6), kind="drawing",
        alt="Left: drops of oil in water. Each drop has a coat of molecules with a round head outside and a tail inside, and green filter molecules in it. Grey grains lie in the water. "
            "Right: the water is gone, and a film of oil with the filters and the grains lies on the skin.")
def drops(c):
    page(c, FULL, 2.6)
    quad(c, 0.1, 1.1, 7.05, 6.3, fill="#E3EFF7", colour="muted", width=0.6, layer=BACK)
    dice = random.Random(4)
    for p, r, n in (((2.2, 4.3), 1.25, 22), ((5.6, 4.7), 0.95, 17), ((4.6, 2.35), 0.75, 13)):
        coat(c, p, r, n, 0, 0.32, 0.11)
        for k in range(round(6 * r)):
            c.circle(polar(p, 360 * k / round(6 * r) + 20, r * (0.2 + 0.28 * dice.random())), 0.12, color=OCR, width=0.8, fill=tint(OCR, 0.4), layer=MAIN)
    for q in ((0.7, 1.8), (1.9, 1.7), (3.95, 5.7), (6.4, 3.1), (6.4, 1.8), (0.7, 5.7), (3.95, 3.75)):
        c.circle(q, 0.17, color=GREY, width=0.9, fill="white", layer=MAIN)
    c.arrow((7.3, 3.7), (8.4, 3.7), width=1.4)
    lines(c, 7.87, 4.75, ("the water", "dries"))
    quad(c, 8.7, 1.1, 13.3, 2.4, fill=SKIN, layer=BACK)
    quad(c, 8.7, 2.4, 13.3, 3.0, fill="#F3DDBE", colour="#B45309", width=0.8, layer=BACK)
    for k in range(15):
        c.circle((8.95 + 0.3 * k, 2.58 + 0.24 * (k % 2)), 0.1, color=OCR if k % 5 != 2 else GREY, width=0.8, fill=tint(OCR, 0.4) if k % 5 != 2 else "white", layer=MAIN)
    say(c, 11.0, 1.75, "skin")
    say(c, 11.0, 3.4, "the film that stays")
    say(c, 3.6, 0.7, "in the bottle")
    say(c, 11.0, 0.7, "on you")
    c.circle((9.1, 5.9), 0.12, color=OCR, width=0.8, fill=tint(OCR, 0.4), layer=MAIN)
    say(c, 9.3, 5.9, "filter molecule, in the oil", pos="right")
    c.circle((9.0, 5.35), 0.17, color=GREY, width=0.9, fill="white", layer=MAIN)
    say(c, 9.3, 5.35, "grain of a mineral", pos="right")
