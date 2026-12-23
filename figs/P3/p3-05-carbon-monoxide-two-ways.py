"""P3, Chapter 5, fig:low-co. Two layers of rods: in order, and each as it liked."""

import math
import random

from _p3_05 import CARBON, OXYGEN, ball, page, rod, words

from chb.figlib import FULL, figure

COLOURS = "real"
NX, NY = 7, 5


@figure("p3-05-carbon-monoxide-two-ways", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Two layers of 35 rods of carbon and oxygen. On the left the oxygen end is on the same side in every rod. On the right some rods lie the other way round, without any order.")
def layers(c):
    page(c, FULL, 2.6)
    rng = random.Random(2)
    flips = [rng.random() < 0.5 for _ in range(NX * NY)]
    assert 14 <= sum(flips) <= 21
    for side, x0 in ((0, 0.9), (1, 7.75)):
        for j in range(NY):
            for i in range(NX):
                turn = math.radians(38 if j % 2 else -38)
                if side and flips[NX * j + i]:
                    turn += math.pi
                rod(c, x0 + 0.8 * i, 1.7 + 0.88 * j, turn)
    words(c, 3.3, 0.55, "one pattern")
    words(c, 10.15, 0.55, r"one of $2^{35}$ patterns")
    ball(c, 4.4, 6.2, 0.2, CARBON)
    words(c, 4.75, 6.2, "carbon", pos="right")
    ball(c, 7.2, 6.2, 0.2, OXYGEN)
    words(c, 7.55, 6.2, "oxygen", pos="right")
