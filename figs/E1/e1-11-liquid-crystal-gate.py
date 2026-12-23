"""E1, Chapter 11, fig:led-liquid-crystal-gate. One point with a gate: the molecules turn the light, or they stand up."""

import math

from _e1 import page
from _e1_11 import LIGHT, box, photon, words

from chb.figlib import FULL, figure, tint


@figure("e1-11-liquid-crystal-gate", size=(FULL, 2.95), kind="mechanism",
        alt="Two pictures of the same point. White light comes from below through a first film into a layer of long molecules. Left, no field: the molecules turn step "
            "by step from lying along the page to pointing at the reader, the light turns with them, passes the second film and a green window. Right, with a field: "
            "the molecules stand upright, the light is not turned, and the second film stops it.")
def gate(c):
    page(c, FULL, 2.95)
    for x, on in ((3.4, False), (9.0, True)):
        words(c, x, 0.4, "with a field" if on else "no field")
        for y, name in ((1.55, "first film"), (5.0, "second film")):
            box(c, x - 1.5, y, x + 1.5, y + 0.2, fill="#A1A1AA")
            if not on:
                words(c, x - 1.6, y + 0.1, name, pos="left", size="footnotesize")
        box(c, x - 1.5, 5.3, x + 1.5, 5.7, fill=tint(LIGHT["green"], 0.6 if not on else 0.45), color=LIGHT["green"])
        for i in range(5):
            for j in range(5):
                p = (x - 1.15 + 0.575 * i, 2.15 + 0.59 * j)
                if on:
                    q, a = 0.2, 90
                else:
                    q, a = 0.23 * math.cos(math.radians(22.5 * j)) + 0.03, 0
                d = (q * math.cos(math.radians(a)), q * math.sin(math.radians(a)))
                c.segment((p[0] - d[0], p[1] - d[1]), (p[0] + d[0], p[1] + d[1]), color="#7C3AED", width=4.0)
        c.arrow((x, 0.75), (x, 1.5), color=LIGHT["warm"], width=2.2)
        if on:
            c.arrow((x + 1.75, 2.0), (x + 1.75, 4.75), color="#B91C1C", width=1.4)
            words(c, x + 1.9, 3.4, ["electric", "field"], pos="right", size="footnotesize")
            words(c, x, 6.35, "dark")
        else:
            photon(c, (x, 5.8), (x, 6.75), LIGHT["green"], waves=3)
            words(c, x + 0.25, 6.35, "green light", pos="right")
            words(c, x - 1.6, 3.35, ["long", "molecules"], pos="left", size="footnotesize")
            words(c, x - 1.6, 5.5, "green window", pos="left", size="footnotesize")
            words(c, x + 0.25, 1.05, "white light", pos="right", size="footnotesize")
