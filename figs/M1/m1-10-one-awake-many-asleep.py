"""M1, Chapter 10: one awake many asleep."""

import random

from _m1_10 import BACK, RADICAL, coil, page, tint, walk

from chb.figlib import FULL, figure


H = 2.3


@figure("m1-10-one-awake-many-asleep", size=(FULL, H), aspect="auto", kind="particles",
        alt="Thirty-two short chains of blue beads. Each one has a grey cap at its end, only one in the middle has a bright red end.")
def crowd(c):
    page(c, FULL, H)
    dice = random.Random(5)
    for j in range(4):
        for k in range(8):
            awake = (j, k) == (1, 4)
            x, y = 0.45 + 1.62 * k + (0.35 if j % 2 else 0), 0.75 + 1.35 * j
            if awake:
                c.circle((x + 0.6, y), 0.8, fill=tint(RADICAL, 0.86), color=None, layer=BACK)
            coil(c, walk(6, (x, y - 0.1 + 0.2 * dice.random()), step=0.215, turn=42, seed=100 + 8 * j + k, toward=dice.uniform(-28, 28)), "one" if awake else "cap", r=0.075)
