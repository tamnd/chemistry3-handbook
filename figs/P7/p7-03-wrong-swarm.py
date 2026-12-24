"""P7, Chapter 3, fig:com-wrong-swarm. Not a swarm that stays: six moments, and their mean."""

import math
import random

from _p7 import ANION, CATION, STRUT, ion, page
from _p7_03 import haze, moment, thick

from chb.figlib import FULL, MARK, figure

RNG = random.Random(7)
MOMENTS = [moment(RNG) for _ in range(6)]


@figure("p7-03-wrong-swarm", size=(FULL, 2.7), kind="drawing",
        alt="Left, crossed out: a plus ion with a ring of eight minus ions. Middle: six small circles with an ion in the middle. "
            + "They hold " + ", ".join(str(len(m)) for m in MOMENTS[:-1]) + f" and {len(MOMENTS[-1])} other ions, at other places each time. "
            "Right: a smooth haze round the ion.")
def swarm(c):
    page(c, FULL, 2.7)
    y = 3.3
    x = 1.95
    c.circle((x, y), 1.15, color="muted", width=0.7, dash="dashed")
    for k in range(8):
        t = math.radians(45 * k)
        ion(c, x + 1.15 * math.cos(t), y + 1.15 * math.sin(t), -1, 0.17)
    ion(c, x, y, 1, 0.22)
    c.segment((x - 1.45, y - 1.45), (x + 1.45, y + 1.45), width=2.0)
    c.text((x, 6.2), STRUT + "wrong: it stays")
    size, r = thick(0.01), 0.78
    for n, found in enumerate(MOMENTS):
        px, py = 4.95 + 1.8 * (n % 3), 4.3 - 2.0 * (n // 3)
        c.circle((px, py), r, color="muted", width=0.7, dash="dashed")
        c.circle((px, py), 0.09, color=CATION, fill=CATION, width=0.3, layer=MARK)
        for sign, dx, dy, _ in found:
            ion(c, px + r * dx / size, py + r * dy / size, sign, 0.1)
    c.text((6.75, 6.2), STRUT + "six moments, simulated")
    x = 11.7
    haze(c, x, y, 0.78, out=2.1, dark=0.75)
    c.circle((x, y), 0.78, color="muted", width=0.7, dash="dashed")
    c.circle((x, y), 0.09, color=CATION, fill=CATION, width=0.3, layer=MARK)
    c.text((x, 6.2), STRUT + "the mean")
    c.text((x, 0.95), STRUT + "of all moments", color=ANION)
    c.text((6.75, 0.6), STRUT + "dashed: one Debye length", color="mutedtext")
