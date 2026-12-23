"""E1, Chapter 1, fig:soa-micelle-and-light. One wave of violet light and a ball of tails, on one scale, and the ball enlarged."""

import math

from _e1 import MINUS, TAIL, page
from _e1_01 import STRUT
from _e1_tails import ball

from chb.figlib import FULL, figure

WAVE, BALL = 400.0, 3.0                      # nm
LONG = 11.2                                  # cm for the wave
VIOLET = "#6D28D9"
assert WAVE / BALL > 100


@figure("e1-01-micelle-and-light", size=(FULL, 2.3), kind="drawing",
        alt="One wave of violet light, 400 nanometres long, across the whole picture. On the same scale the ball of tails is a dot of 3 nanometres that "
            "one can hardly see. A round window shows the dot enlarged, as a ball of tails.")
def micelle_and_light(c):
    page(c, FULL, 2.3)
    x0, y = 1.1, 2.1
    c.path([(x0 + LONG * k / 120, y + 1.05 * math.sin(2 * math.pi * k / 120)) for k in range(121)], color=VIOLET, width=1.8)
    c.segment((x0 - 0.4, y), (x0 + LONG + 0.4, y), color="light", width=0.6)
    c.arrow((x0, 0.65), (x0 + LONG, 0.65), both=True, width=1.0)
    c.text((x0 + LONG / 2, 0.3), STRUT + "one wave of violet light: 400 nm")
    dot = (x0 + 0.66 * LONG, y + 0.35)
    c.circle(dot, LONG * BALL / WAVE / 2, fill=MINUS, color=MINUS, width=0.2)
    eye = (10.6, 4.35)
    c.circle(eye, 1.3, color=TAIL, width=0.9, fill="white")
    ball(c, eye, 12, length=0.72, r=0.14, core=0.1)
    c.segment((dot[0] + 0.08, dot[1] + 0.12), (9.75, 3.33), color=TAIL, width=0.8)
    c.text((8.95, 4.75), STRUT + "a ball of tails: 3 nm", pos="left")
    c.text((8.95, 4.3), STRUT + "beside the wave it is this dot", pos="left", color="mutedtext")
