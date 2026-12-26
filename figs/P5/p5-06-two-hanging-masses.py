"""P5, Chapter 6, fig:nmd-two-masses. The energy goes from one ball to the other and back."""

import math

from _p5 import SHAKE, page, says
from _p5_06 import ball, spring

from chb.figlib import figure

SLOW, FAST = 1.0, 1.1                    # in step and against each other, in swings of the slower one


def both(t):
    a, b = math.cos(2 * math.pi * SLOW * t), math.cos(2 * math.pi * FAST * t)
    return (a + b) / 2, (a - b) / 2


assert abs(both(5)[0]) < 1e-9 and abs(both(5)[1] - 1) < 1e-9


@figure("p5-06-two-hanging-masses", size=(5.3, 2.35), kind="graph",
        alt="Left, two equal balls hang on two equal springs with a thin spring between them. Right, two curves over ten swings. The left ball starts with large swings, comes to rest after five swings, and swings fully again after ten. The right ball does the opposite.")
def hang(c):
    page(c, 5.3, 2.35)
    c.segment((0.4, 5.3), (3.3, 5.3), width=1.6)
    for x, name in ((1.0, "left"), (2.7, "right")):
        spring(c, (x, 5.3), (x, 3.05), turns=8, height=0.14)
        ball(c, x, 2.8, 0.28)
        c.text((x, 1.95), r"\strut " + name, size="small")
    spring(c, (1.28, 2.8), (2.42, 2.8), turns=6, height=0.07, width=0.6, lead=0.05)
    x0, wide = 5.0, 0.8
    for n, (y, name) in enumerate(((4.2, "left"), (2.2, "right"))):
        c.segment((x0, y), (x0 + 10 * wide, y), color="light", width=0.7)
        c.path([(x0 + 10 * wide * k / 900, y + 0.75 * both(10 * k / 900)[n]) for k in range(901)], color=SHAKE, width=1.1)
        c.text((x0 - 0.12, y), r"\strut " + name, pos="left", size="small", gap=0)
    for k in range(0, 11, 5):
        x = x0 + wide * k
        c.segment((x, 1.2), (x, 1.1), width=0.8)
        c.text((x, 1.08), r"\strut " + str(k), pos="below", size="small", gap=0)
    c.segment((x0, 1.2), (x0 + 10 * wide, 1.2), width=0.8)
    c.text((x0 + 5 * wide, 0.68), r"\strut time, in swings", pos="below", size="small", gap=0)
    c.text((x0 + 5 * wide, 5.4), r"\strut left rests, right swings", size="small")
    c.segment((x0 + 5 * wide, 5.2), (x0 + 5 * wide, 1.2), color="light", width=0.8, dash="dashed")
    says(c, 13.2, 0.3, "calculated")
