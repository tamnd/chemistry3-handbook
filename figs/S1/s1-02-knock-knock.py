"""S1, Chapter 2, fig:mat-knock-knock. Teddy knocks on a door, a pan and a pillow."""

import math

from _s1 import INK, Art, card, page, teddy, thing

from chb.figlib import FULL, figure

COLOURS = "real"


def sound(c, p, radii, wide=2.0):
    for r in radii:
        q = [(p[0] + r * math.cos(t), p[1] + r * math.sin(t)) for t in (1.0, 1.25, 1.5, 1.75, 2.0)]
        Art(c).stroke(q, INK, wide)


@figure("s1-02-knock-knock", size=(FULL, 2.35), kind="drawing",
        alt="Three cards. Teddy knocks on a wooden door with his paw, and the word is tock. He knocks on a pan of metal, and large curved lines run away from it: the word is ding. He knocks on a "
            "pillow, and no line runs away from it: the word is puff.")
def knock_knock(c):
    page(c, FULL, 2.35)
    x = [0.05 + 4.5 * k for k in range(3)]
    for k, w in enumerate(("tock", "ding", "puff")):
        card(c, x[k], 0.05, x[k] + 4.36, 5.9, w, fill="#FFF6E3")
    thing(Art(c, (x[0] + 3.2, 1.2), 1.18), "door", "wood")
    teddy(c, (x[0] + 1.2, 1.2), 0.5, left=(-1.5, 1.4), right=(2.3, 2.9), sit=False)
    sound(c, (x[0] + 2.35, 3.6), (0.95, 1.3))
    thing(Art(c, (x[1] + 3.45, 2.1), 0.85, turn=90), "pan", "metal")
    teddy(c, (x[1] + 1.1, 1.2), 0.5, left=(-1.5, 1.4), right=(2.55, 2.4), sit=False, mood="o")
    sound(c, (x[1] + 3.1, 3.2), (1.4, 1.7, 2.0, 2.3), 2.4)
    thing(Art(c, (x[2] + 3.15, 1.25), 0.95), "pillow", "cloth")
    teddy(c, (x[2] + 1.05, 1.2), 0.5, left=(-1.5, 1.4), right=(2.3, 1.7), sit=False)
