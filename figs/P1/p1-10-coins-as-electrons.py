"""P1, Chapter 10, fig:lew-coins-as-electrons. Eight coins, before and after two pairs are shared."""

import numpy as np
from _p1_10 import MARK, WATER

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib import tint

R, O, H = 0.17, el.word_colour("O"), "#4B5563"


def coin(c, p, color):
    c.circle(p, R, n=40, width=0.8, color=color, fill=tint(color, 0.75), layer=3)


def ring(c, p, r, name, color, dash="solid"):
    c.circle(p, r, n=90, width=1.1, color=color, dash=dash)
    c.text(p, name, pos="center", color=color)


@figure("p1-10-coins-as-electrons", size=(FULL, 2.5), kind="drawing",
        alt="Left: a large circle for oxygen with six coins, and two small circles for hydrogen with one coin each. Right: "
            "the circles overlap. In each of the two overlaps lie two coins, one from oxygen and one from hydrogen. Four "
            "coins lie in the oxygen circle only. So oxygen counts eight coins and each hydrogen counts two.")
def coins(c):
    c.fixed = 1.0
    a = np.array([1.5, 1.6])
    ring(c, a, 0.95, "O", O)
    for k in range(6):
        t = np.radians(60 * k + 30)
        coin(c, a + 0.62 * np.array([np.cos(t), np.sin(t)]), O)
    for x in (3.35, 4.75):
        ring(c, (x, 1.6), 0.5, "", H)
        c.text((x, 1.77), "H", pos="center", color=H)
        coin(c, (x, 1.42), H)
    c.arrow((5.75, 1.6), (6.75, 1.6), width=1.4)
    # the shared pairs lie on the lines from O to H
    o = np.array([9.7, 1.95])
    ring(c, o, 1.0, "O", O)
    for s in (-1, 1):
        u = np.array([s * np.sin(np.radians(58)), -np.cos(np.radians(58))])
        n = np.array([-u[1], u[0]])
        ring(c, o + 1.34 * u, 0.74, "", H)
        c.text(o + 1.58 * u, "H", pos="center", color=H)
        coin(c, o + 0.8 * u + 0.19 * n, O)
        coin(c, o + 0.8 * u - 0.19 * n, H)
        for k in (-1, 1):
            t = np.radians(90 + s * 38 + k * 15)
            coin(c, o + 0.72 * np.array([np.cos(t), np.sin(t)]), O)
    assert WATER.around(0) == 8 and WATER.around(1) == WATER.around(2) == 2 and WATER.electrons == 8
    c.text((2.9, 3.25), "each atom brings its own", pos="center", color=MARK)
    c.text((9.7, 3.25), "two pairs are shared", pos="center", color=MARK)
    c.text((2.9, 0.1), "6 + 1 + 1 = 8 coins", pos="center")
    c.text((9.7, 0.1), "O counts 8, each H counts 2", pos="center")
