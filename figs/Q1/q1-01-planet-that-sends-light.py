"""Q1, Chapter 1, fig:col-planet-that-sends-light. The circle from the front, the same charge from the side, and an aerial."""

import math

from _q1 import GREY, KINETIC, page, tint
from _q1_01 import electron, nucleus

from chb.figlib import FULL, figure

LIGHT = "#B45309"


def ripple(c, x0, x1, y, h, length, color=LIGHT):
    n = 90
    c.path([(x0 + (x1 - x0) * i / n, y + h * math.sin(2 * math.pi * (x1 - x0) * i / n / length)) for i in range(n + 1)],
           color=color, width=1.2, arrow="->")


@figure("q1-01-planet-that-sends-light", size=(FULL, 2.15), kind="drawing", aspect="auto",
        alt="Left, an electron runs on a circle that shrinks to a spiral around the nucleus. In the middle, the same electron from the "
            "side: it swings up and down between two ends, and a wave leaves it to the right. Right, an aerial, a rod in which a "
            "current swings up and down, with the same wave leaving it.")
def planet(c):
    page(c, FULL, 2.15)
    p = (2.2, 2.85)
    c.path([(p[0] + r * math.cos(t), p[1] + r * math.sin(t)) for k in range(481)
            for t in [2 * math.pi * 4 * k / 480] for r in [1.75 * (1 - k / 480 * 0.93) ** (1 / 3)]], color=KINETIC, width=0.9)
    nucleus(c, p, 0.16)
    electron(c, (p[0] + 1.75, p[1]), 0.15)
    c.arrow((p[0] + 1.78, p[1] + 0.25), (p[0] + 1.62, p[1] + 0.85), color=KINETIC, width=1.2)
    c.text((2.2, 0.35), "from the front", pos="center")
    x = 6.0
    c.segment((x, 1.1), (x, 4.6), color=tint(KINETIC, 0.5), width=1.0, dash="dashed")
    nucleus(c, (x, 2.85), 0.16)
    electron(c, (x, 4.0), 0.15)
    c.arrow((x - 0.32, 3.45), (x - 0.32, 4.5), color=KINETIC, width=1.0)
    c.arrow((x - 0.32, 2.25), (x - 0.32, 1.2), color=KINETIC, width=1.0)
    ripple(c, x + 0.4, x + 2.9, 2.85, 0.32, 0.8)
    c.text((x + 0.9, 0.35), "from the side", pos="center")
    x = 10.0
    c.segment((x, 1.1), (x, 2.7), color="ink", width=2.6)
    c.segment((x, 3.0), (x, 4.6), color="ink", width=2.6)
    c.path([(x, 2.7), (x - 0.5, 2.7)], color=GREY, width=1.0)
    c.path([(x, 3.0), (x - 0.5, 3.0)], color=GREY, width=1.0)
    c.arrow((x + 0.26, 3.2), (x + 0.26, 4.4), color=KINETIC, width=1.0, both=True)
    ripple(c, x + 0.55, x + 3.0, 2.85, 0.32, 0.8)
    c.text((x + 0.9, 0.35), "an aerial", pos="center")
