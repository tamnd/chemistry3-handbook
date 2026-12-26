"""O3, Chapter 8, fig:kie-two-ladders. One valley with the steps of C-H on the left and of C-D on the right."""

import math

import numpy as np
from _o3_08 import HEAVY, KAPPA, LIGHT, figure, num, page, say
W, H = 4.5, 3.1
X0, Y0, UP, WIDE = 5.7, 0.75, 0.066, 0.42                 # cm for one kJ/mol, cm for one root of a kJ/mol


@figure("o3-08-two-ladders-in-one-well", size=(W, H), aspect="auto", kind="graph",
        alt="One valley. On its left half the steps of C-H at 17.3, 52.0 and 86.8 kilojoules per mole above the ground. On its right half the "
            "steps of C-D at 12.6, 37.7 and 62.8. The lowest step of C-D lies 4.8 deeper than that of C-H.")
def two_ladders(c):
    page(c, W, H)
    s = np.linspace(-9.9, 9.9, 80)
    c.path([(X0 + WIDE * t, Y0 + UP * t * t) for t in s], color="ink", width=1.4)
    for nu, side, ink, words in ((2900, -1, LIGHT, "C−H"), (2100, 1, HEAVY, "C−D")):
        for k in range(3):
            e = KAPPA * nu * (k + 0.5)
            x = X0 + side * WIDE * math.sqrt(e)
            c.segment((X0 + side * 0.06, Y0 + UP * e), (x, Y0 + UP * e), color=ink, width=2.0 if k == 0 else 1.1)
            c.text((x + side * 0.1, Y0 + UP * e), num(e), pos="right" if side > 0 else "left", color=ink, gap=2)
        say(c, X0 + side * 1.35, 7.35, words, ink)
    a, b = Y0 + UP * KAPPA * 1050, Y0 + UP * KAPPA * 1450
    c.segment((X0 + 0.06, b), (X0 + 3.3, b), color=LIGHT, width=0.8, dash="dotted")
    c.arrow((X0 + 2.7, b + 0.5), (X0 + 2.7, b), color="ink", width=0.8)
    c.arrow((X0 + 2.7, a - 0.5), (X0 + 2.7, a), color="ink", width=0.8)
    say(c, X0 + 3.4, b + 0.12, "4.8 kJ/mol", pos="right")
    say(c, X0, 0.35, "the ground of the valley", "mutedtext")
