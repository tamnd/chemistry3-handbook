"""M1, Chapter 7: life of one radical."""

import math

import numpy as np
from _m1_07 import FILL, GREY, LIVES, RADICAL, bead, living, page, tint, words

from chb.figlib import FULL, figure


H = 2.5
SHOTS = ((0, "0", "born"), (1, "4", "one unit"), (4, "18", "four units"), (9, "39", "nine units"), (None, "42", "two chains meet"))


@figure("m1-07-life-of-one-radical", size=(FULL, H), aspect="auto", kind="story",
        alt="Five rows, one for each moment of a life. At 0 thousandths of a second a grey square with a red dot, then the same with one, four and nine blue "
            "beads at 4, 18 and 39 thousandths, and at 42 thousandths it meets a second chain. A round clock at each row shows how much of the life has gone.")
def life_steps(c):
    page(c, FULL, H)
    whole = 42.4
    assert abs(1000 * LIVES["styrene"][1] - whole) < 0.1 and round(1000 / LIVES["styrene"][2], 1) == 4.4
    for k, (n, t, what) in enumerate(SHOTS):
        y = 5.75 - 1.18 * k
        part = float(t) / 42
        c.circle((0.75, y), 0.36, color="ink", width=1.0)
        if part > 0.99:
            c.circle((0.75, y), 0.34, fill=tint(RADICAL, 0.6), color=None, layer=FILL)
        elif part:
            c.polygon([(0.75, y), *((0.75 + 0.34 * math.sin(a), y + 0.34 * math.cos(a)) for a in np.linspace(0, 2 * math.pi * part, 40))], fill=tint(RADICAL, 0.6), color=None, layer=FILL)
        words(c, 1.35, y, f"0.0{int(t):02d} s" if t != "0" else "0 s", pos="right")
        words(c, 13.4, y, what, "mutedtext", "left")
        if n is not None:
            living(c, 3.1, y, n, step=0.34, r=0.12)
        else:
            p = living(c, 3.1, y, 9, step=0.34, r=0.12, end="")
            c.path([p, (p[0] + 0.5, y)], color=RADICAL, width=2.4)
            q = [(p[0] + 0.5 + 0.34 * j, y) for j in range(7)]
            c.path([*q, (q[-1][0] + 0.34, y)], color="ink", width=1.0)
            for z in q:
                bead(c, z, "a", 0.12)
            z = (q[-1][0] + 0.34, y)
            c.polygon([(z[0] - 0.12, y - 0.12), (z[0] + 0.12, y - 0.12), (z[0] + 0.12, y + 0.12), (z[0] - 0.12, y + 0.12)], fill=GREY, color=GREY, width=0.6)
