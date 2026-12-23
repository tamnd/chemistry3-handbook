"""E1, Chapter 2, fig:hai-pack. Minus heads at the surface of water, without and with a betaine between them."""

from _e1 import MINUS, PLUS, page, polar, sign, surfactant, tail, water
from _e1_02 import STRUT

from chb.figlib import FULL, figure


def betaine(c, p, length=1.05, r=0.13):
    """A betaine at the surface: the plus next to the tail, and the minus on a short arm below it."""
    c.segment(p, polar(p, 270, 0.42), color="#6B7280", width=1.1)
    tail(c, polar(p, 90, 0.9 * r), 90, length)
    for q, s, colour in ((p, 1, PLUS), (polar(p, 270, 0.42), -1, MINUS)):
        c.circle(q, r, fill=colour, color="white", width=0.5)
        sign(c, q, 0.55 * r, s)


@figure("e1-02-two-heads-pack-better", size=(FULL, 1.8), kind="particles",
        alt="The surface of water, two times. On the left five molecules with a minus head stand far from each other. On the right the same five minus heads "
            "stand with six betaines between them, eleven molecules on the same length.")
def pack_better(c):
    page(c, FULL, 1.8)
    w = 6.3
    for k, words in enumerate(("minus heads: 5 on this length", "with betaines between: 11")):
        x = 0.15 + 6.9 * k
        water(c, x, 0.75, x + w, 2.3)
        for j in range(5):
            surfactant(c, (x + w * (2 * j + 2) / 12, 2.2), length=1.05, r=0.17, bend=(12 if j % 2 else -14) if k == 0 else 0)
        if k:
            for j in range(6):
                betaine(c, (x + w * (2 * j + 1) / 12, 2.2))
        else:
            for j in range(4):
                a, b = x + w * (2 * j + 2) / 12 + 0.27, x + w * (2 * j + 4) / 12 - 0.27
                c.arrow(((a + b) / 2, 1.75), (a, 1.75), color="muted", width=0.8)
                c.arrow(((a + b) / 2, 1.75), (b, 1.75), color="muted", width=0.8)
        c.text((x + w / 2, 0.38), STRUT + words)
