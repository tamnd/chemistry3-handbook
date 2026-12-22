"""P1, Chapter 2, fig:mol-opening. Twenty coins on a kitchen scale, and a closed bag of the same coins."""

from _p1_02 import PACK, TWENTY, bag, scale, stack

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them


@figure("p1-02-opening", size=(FULL, 2.2), kind="drawing",
        alt="Two kitchen scales. On the left one stand four stacks of five coins, and it shows 150.6 g. On the right one "
            "stands a closed bag, and it shows 1879.9 g. Under the bag stands the question: how many coins?")
def opening(c):
    pan = scale(c, 0, 0, f"{TWENTY:.1f} g")
    for k in range(4):
        stack(c, -1.14 + 0.76 * k, pan, 5)
    c.text((0, -0.45), "20 coins")
    pan = scale(c, 5.6, 0, f"{PACK:.1f} g")
    bag(c, 5.6, pan)
    c.text((5.6, -0.45), "how many coins?")
