"""E1, Chapter 3, fig:tee-film. The living film on enamel, and what passes through it."""

import random

from _e1 import page, tint
from _e1_03 import ENAMEL, FILM, STRUT, WATER, block

from chb.figlib import FULL, figure


@figure("e1-03-film-on-a-tooth", size=(FULL, 2.35), kind="drawing",
        alt="A layer of enamel at the bottom, a film full of round and long bacteria on it, and saliva on top. An arrow for sugar goes from the saliva into the film. "
            "Arrows for acid go from the film up into the saliva and down into the enamel.")
def film(c):
    page(c, FULL, 2.35)
    block(c, 0.2, 0.2, 9.4, 1.3, "enamel")
    block(c, 0.2, 1.3, 9.4, 4.3, "", FILM, 0.88)
    block(c, 0.2, 4.3, 9.4, 5.75, "", WATER, 0.86)
    c.text((1.2, 5.4), STRUT + "saliva")
    dice, put = random.Random(5), []
    while len(put) < 74:
        x, y = dice.uniform(0.45, 9.15), dice.uniform(1.55, 4.1)
        if all(abs(x - q[0]) > 0.52 or abs(y - q[1]) > 0.27 for q in put) and all(abs(x - v) > 0.34 for v in (2.6, 5.2, 7.7)):
            put.append((x, y))
            if dice.random() < 0.45:
                c.rounded_rect(x - 0.21, y - 0.09, x + 0.21, y + 0.09, 0.09, color=FILM, width=0.7, fill=tint(FILM, 0.55))
            else:
                c.circle((x, y), 0.11, color=FILM, width=0.7, fill=tint(FILM, 0.55))
    c.arrow((2.6, 5.2), (2.6, 2.4), color="#B45309", width=2.0)
    c.text((2.75, 5.0), STRUT + "sugar", pos="right", gap=0, color="#B45309")
    c.arrow((5.2, 3.0), (5.2, 5.0), color="#BE123C", width=2.0)
    c.text((5.35, 5.0), STRUT + "acid", pos="right", gap=0, color="#BE123C")
    c.arrow((7.7, 3.0), (7.7, 0.75), color="#BE123C", width=2.0)
    c.text((7.85, 0.75), STRUT + "acid", pos="right", gap=0, color="#BE123C")
    for y, a, b in ((5.2, "washes and", "takes up acid"), (3.0, "bacteria live on sugar", "and make acid"), (0.85, "the pH down here", "is the one that counts")):
        c.text((9.7, y), STRUT + a, pos="right", gap=0)
        c.text((9.7, y - 0.42), STRUT + b, pos="right", gap=0)
