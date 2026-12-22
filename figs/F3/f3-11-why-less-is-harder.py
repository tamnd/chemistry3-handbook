"""F3, Chapter 11, fig:man-why-less-is-harder. One dark straw among one, a hundred and ten thousand."""

import math
import random

from _f3_11 import OUT, tint

from chb.figlib import FULL, figure


@figure("f3-11-why-less-is-harder", size=(FULL, 1.95), kind="drawing",
        alt="Three squares. In the first lies one dark straw. In the second it lies among many pale straws and you can find it with some care. "
            "In the third the pale straws cover everything, and no dark one is in sight.")
def why_less_is_harder(c):
    draw = random.Random(11)
    side, straw = 1.75, 0.34
    for k, (n, words) in enumerate(((0, "1 straw"), (99, "100 straws"), (900, "a corner of 10 000 straws"))):
        x0 = 2.3 * k

        def one(color, width, x0=x0):
            a = draw.uniform(0, math.pi)
            dx, dy = straw / 2 * math.cos(a), straw / 2 * math.sin(a)
            x, y = x0 + draw.uniform(0.2, side - 0.2), draw.uniform(0.2, side - 0.2)
            c.segment((x - dx, y - dy), (x + dx, y + dy), color=color, width=width)
        for i in range(n):
            if i == 60 and n < 100:
                one(OUT, 1.6)
            one(tint("#8A5A00", 0.25 + 0.4 * draw.random()), 0.8)
        if n == 0:
            one(OUT, 1.6)
        c.polygon([(x0, 0), (x0 + side, 0), (x0 + side, side), (x0, side)], color="ink", width=0.7)
        c.text((x0 + side / 2, 0), words, pos="below", gap=6)
