"""M2, Chapter 1, fig:cub-opening. Thirty grains of salt and twenty-five of sugar on dark paper, drawn from their angles."""

import random

from _m2_01 import FULL, NIGHT, W, body, page, salt_heap, sugar_heap, words
from chb.figlib import figure


@figure("m2-01-opening-salt-on-dark-paper", size=(FULL, 2.75), kind="drawing",
        alt="Dark paper with two groups of grains. The thirty grains on the left are small boxes, some of them broken. The twenty-five grains on the right are blocks with slanted corners.")
def f(c):
    page(c, FULL, 2.75)
    c.polygon([(0.05, 0.05), (W - 0.05, 0.05), (W - 0.05, 6.93), (0.05, 6.93)], fill=NIGHT, color=NIGHT)
    dice = random.Random(12)
    for heap, x0, across, down, size in ((salt_heap(5, 30), 0.65, 6, 5, 0.62), (sugar_heap(8, 25), 7.05, 5, 5, 0.6)):
        dx, dy = 6.3 / across, 5.85 / down
        for k, (planes, spin) in enumerate(heap):
            x = x0 + dx * (k % across + 0.42) + dice.uniform(-0.09, 0.09) + (0.12 if (k // across) % 2 else -0.12)
            y = 0.6 + dy * (k // across + 0.35) + dice.uniform(-0.12, 0.12)
            body(c, (x, y), planes, size, spin, colour="#F1F5F9" if across == 6 else "#FBF6EA")
    words(c, 0.4, 6.55, "salt", "white", "right")
    words(c, 7.15, 6.55, "sugar", "white", "right")
