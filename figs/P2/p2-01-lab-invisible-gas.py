"""P2, Chapter 1, fig:eqp-lab-invisible-gas. The calm cup is still full of carbon dioxide, and the scale weighs it."""

import random

from _p2_01 import CO2, scale, tumbler
from _p2_01_lab import END, INVISIBLE

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

BEFORE = END[1] + INVISIBLE
ALT = (f"Two times the same cup on the scale after the foam is gone. Left, blue dots of carbon dioxide fill the cup above the water, and the scale "
       f"shows {BEFORE:.2f} g. In the middle an arrow with a hand fan. Right, the dots have left the cup, and the scale shows {END[1]:.2f} g.")


def gas(c, x, y, w, h, n, seed, spread=False):
    rnd = random.Random(seed)
    for i in range(n):
        if spread:
            p = (x + w * (0.75 + 1.1 * rnd.random()), y + h * (0.1 + 1.3 * rnd.random()))
        else:
            p = (x - 0.43 * w + 0.86 * w * ((i % 8) + 0.2 + 0.6 * rnd.random()) / 8, y + h * ((i // 8) + 0.2 + 0.6 * rnd.random()) / (n // 8))
        c.circle(p, 0.045, n=16, color=CO2, fill=CO2, width=0.3)


@figure("p2-01-lab-invisible-gas", size=(FULL, 2.1), alt=ALT, kind="drawing")
def invisible_gas(c):
    for x, words, spread in ((0, f"{BEFORE:.2f} g", False), (7.0, f"{END[1]:.2f} g", True)):
        pan = scale(c, x, 0, words, w=3.6)
        tumbler(c, x, pan, w=2.0, h=2.4, level=0.17)
        gas(c, x, pan + 0.17 * 2.4, 2.0, 0.83 * 2.4, 40, 3, spread)
    c.arrow((2.5, 1.9), (4.6, 1.9), width=1.2)
    c.text((3.55, 2.35), "wave a card", pos="center")
    c.text((3.55, 1.45), "over the cup", pos="center")
    c.text((0, -0.45), "calm, and still full of gas", pos="center")
    c.text((7.0, -0.45), "now with air in it", pos="center")
