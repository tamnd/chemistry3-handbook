"""P8, Chapter 10, fig:stl-check-sizes. Two glasses after a long rest."""

import math
import random

from _p8_10 import WATER, grains, page, vessel, words

from chb.figlib import figure


@figure("p8-10-check-two-sizes", size=(5.3, 2.9), kind="drawing",
     alt="Two glasses with grains, marked left and right. In the left one the crowd stands low and is thin at half height. In the right one the grains reach up to the top, and only a little fewer are there than below.")
def check_two_sizes(c):
    page(c, 5.3, 2.9)
    rng = random.Random(29)
    for x0, lg, n, name in ((2.2, 1.1, 115, "left"), (7.9, 8.8, 115, "right")):
        vessel(c, x0, 0.9, 3.3, 5.6, 5.1, WATER, 0.86)
        put = []
        while len(put) < n:
            z = -lg * math.log(1 - rng.random() * (1 - math.exp(-5.0 / lg)))
            q = (rng.uniform(x0 + 0.14, x0 + 3.16), 1.0 + z)
            if q[1] < 5.88 and all(math.hypot(q[0] - a, q[1] - b) > 0.15 for a, b in put):
                put.append(q)
        grains(c, put, 0.07)
        words(c, x0 + 1.65, 0.45, name)
