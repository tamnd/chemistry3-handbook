"""P4, Chapter 10, fig:whl-lamp. Starts, carriers and chain length for a lamp that is 1, 4 and 16 times as bright."""

import math

from _p4_10 import FORWARD, FULL, HIDDEN, USED, page, tint

from chb.figlib import figure

SCALE = 0.225
NAMES = {1.0: "1", 2.0: "2", 4.0: "4", 16.0: "16", 0.5: "1/2", 0.25: "1/4"}


@figure("p4-10-brighter-lamp", size=(FULL, 2.75), kind="graph",
        alt="Three groups of three bars. Lamp 1: starts 1, carriers 1, chain length 1. Lamp 4 times as bright: starts 4, carriers 2, chain length "
            "one half. Lamp 16 times as bright: starts 16, carriers 4, chain length one quarter.")
def lamp(c):
    page(c, FULL, 2.75)
    for i, lit in enumerate((1.0, 4.0, 16.0)):
        x0 = 0.2 + 4.5 * i
        c.segment((x0, 1.65), (x0 + 4.0, 1.65), width=0.8)
        c.text((x0 + 2.0, 6.55), "the lamp" if lit == 1 else f"{lit:g} times as bright", pos="center")
        for k, (v, colour) in enumerate(((lit, USED), (math.sqrt(lit), HIDDEN), (1 / math.sqrt(lit), FORWARD))):
            x = x0 + 0.75 + 1.25 * k
            h = SCALE * v
            c.polygon([(x - 0.35, 1.65), (x + 0.35, 1.65), (x + 0.35, 1.65 + h), (x - 0.35, 1.65 + h)], color=colour, width=0.7,
                      fill=tint(colour, 0.35))
            c.text((x, 1.65 + h + 0.33), NAMES[v], pos="center", color=colour)
    for x, colour, words in ((2.0, USED, "starts"), (5.6, HIDDEN, "carriers and rate"), (10.2, FORWARD, "chain length")):
        c.polygon([(x - 0.45, 0.45), (x - 0.15, 0.45), (x - 0.15, 0.75), (x - 0.45, 0.75)], color=colour, fill=tint(colour, 0.35), width=0.7)
        c.text((x, 0.6), words, pos="right", gap=0, color=colour)
