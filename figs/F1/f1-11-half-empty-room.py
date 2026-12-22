"""F1, Chapter 11, fig:cha-half-empty-room. Molecules in a box with two halves, and the chance that the right half is empty."""

import math
import random

from _f1_11 import HEAVY, LIGHT

from chb.figlib import FULL, figure, tint

SETS = ((4, r"1 \text{ in } 16"), (20, r"1 \text{ in } 1{,}048{,}576"), (100, r"1 \text{ in } 1.3\times10^{30}"))


@figure("f1-11-half-empty-room", size=(FULL, 1.9), kind="particles",
        alt="Three boxes, each with a dashed line in its middle. The first has 4 molecules, the second 20 and the third 100, spread over both halves. "
            "The chance that all are in the left half is 1 in 16, 1 in 1,048,576 and 1 in 1.3 times ten to the 30.")
def half_empty_room(c):
    assert 2 ** 4 == 16 and 2 ** 20 == 1048576 and f"{2 ** 100:.1e}" == "1.3e+30"
    rng, w, h = random.Random(6), 4.1, 2.3
    for i, (n, words) in enumerate(SETS):
        x = i * 4.85
        c.polygon([(x, 0), (x + w, 0), (x + w, h), (x, h)], fill=tint(LIGHT, 0.92), color="ink", width=1.0)
        c.segment((x + w / 2, 0), (x + w / 2, h), color="muted", width=0.8, dash="dashed")
        spots = []
        while len(spots) < n:
            p = (rng.uniform(0.12, w - 0.12), rng.uniform(0.12, h - 0.12))
            if all(math.dist(p, q) > 0.17 for q in spots) and abs(p[0] - w / 2) > 0.1:
                spots.append(p)
        for p in spots:
            c.circle((x + p[0], p[1]), 0.07, fill=LIGHT, color="none", width=0)
        c.text((x + w / 2, h + 0.35), f"{n} molecules", pos="center")
        c.label((x + w / 2, -0.4), words, pos="center", color=HEAVY)
