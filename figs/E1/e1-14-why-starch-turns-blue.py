"""E1, Chapter 14, fig:day-starch-blue. A coil of starch with iodine in its tunnel."""

import math

from _e1 import page
from _e1_14 import BLUE, IODINE, say

from chb.figlib import WIDE, figure


@figure("e1-14-why-starch-turns-blue", size=(WIDE, 1.95), kind="drawing",
        alt="A chain that winds into a coil like a spring that lies on its side. In the tunnel in the middle of the coil lies a row of iodine atoms.")
def why_starch(c):
    page(c, WIDE, 1.95)
    x0, step, turns, r, y = 1.6, 1.12, 7, 1.0, 2.9

    def at(t):
        return x0 + step * t / (2 * math.pi) + 0.26 * math.sin(t), y + r * math.cos(t)
    for front in (False, True):
        for k in range(turns + 1):
            a = 2 * math.pi * k + (0 if front else -math.pi)
            if not front and k == 0:
                continue
            c.path([at(a + math.pi * j / 24) for j in range(25)], color=BLUE if front else "#A9B3D6", width=3.4 if front else 2.6)
        if not front:
            for j in range(11):
                c.circle((x0 + 0.35 + 0.73 * j, y), 0.33, color="ink", width=0.7, fill=IODINE)
    c.segment((3.1, 0.95), (3.4, 1.85), color="muted", width=0.7)
    say(c, 3.1, 0.65, "the chain of starch")
    c.segment((7.6, 0.95), (7.35, 2.5), color="muted", width=0.7)
    say(c, 7.6, 0.65, "iodine in the tunnel")
