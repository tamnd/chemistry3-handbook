"""F2, Chapter 11, fig:air-blue. The warning sign: a pale blue liquid in a cold trap, plain in one and hidden by frost in the other. A drawing, no photograph."""

import math
import random

from _f2_11 import OXYGEN
from _f2_11_line import pipe, trap

from chb.figlib import WIDE, figure

COLOURS = "real"
BLUE = "#A9D3EE"


@figure("f2-11-blue-in-the-trap", size=(WIDE, 2.1), kind="drawing",
        alt="Two glass traps out of their cold bath. (a) At the bottom of the first one stands a pale blue liquid. (b) The second one is white with frost, and only a small part of a blue liquid can be guessed. "
            "Beside them a hand with a red bar: nobody touches it, the room is left, and the person in charge is called.")
def blue(c):
    c.view(0, 10.7, 0, 5.29)
    w = 0.62
    for x, letter in ((1.7, "a"), (4.4, "b")):
        def liquid(x=x):
            c.polygon([(x - w + 0.04, 1.75), (x - w + 0.04, 0.9), (x - 0.42, 0.55), (x, 0.4), (x + 0.42, 0.55), (x + w - 0.04, 0.9), (x + w - 0.04, 1.75)], fill=BLUE, color=None)
        trap(c, x, 0.35, 4.3, s=1.72, inside=liquid, tube=False)
        pipe(c, [(x, 4.95), (x, 2.3)], w=9.0)
        pipe(c, [(x + w, 4.0), (x + 1.1, 4.0)], w=9.0)
        c.text((x - 1.45, 4.7), f"({letter})", pos="right", gap=0, color="mutedtext")
    rng = random.Random(9)
    n = 0
    while n < 900:                               # frost follows the outline of the glass, thicker at the edge
        x, y = rng.uniform(-w - 0.1, w + 0.1), rng.uniform(0.25, 3.5)
        d = math.hypot(x, min(0.0, y - 0.35 - w))
        if d > w + 0.08 or (d < 0.8 * w and rng.random() < 0.45) or (y > 3.2 and rng.random() < 0.6):
            continue
        c.circle((4.4 + x, y), rng.uniform(0.03, 0.07), fill="#FFFFFF" if rng.random() < 0.6 else "#D5DFE6", color=None)
        n += 1
    for i, words in enumerate(("Nobody touches it.", "Everybody leaves the room.", "The person in charge is called.")):
        y = 3.75 - 1.05 * i
        c.circle((6.25, y), 0.16, fill=OXYGEN, color=None)
        c.text((6.6, y), words, pos="right", gap=0)

