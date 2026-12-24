"""F7, Chapter 6, fig:chr-survives. Three patterns on the hydrogen atoms before and after the mean of the six moves."""

import numpy as np
from _f7 import page
from _f7_06 import ATOM, pattern

from chb.figlib import FULL, figure

CASES = {(1, 1, 1): "all of it is left", (3, 0, 0): "the even part is left", (2, -1, -1): "nothing is left"}


@figure("f7-06-what-survives-the-mean", size=(FULL, 2.9), kind="drawing",
        alt="Three patterns of numbers on three places, and their means under them. The pattern 1, 1, 1 stays 1, 1, 1. The pattern 3, 0, 0 becomes 1, 1, 1. The pattern 2, minus 1, minus 1 becomes 0, 0, 0.")
def survives(c):
    page(c, FULL, 2.9)
    for k, (start, words) in enumerate(CASES.items()):
        x = 2.2 + 4.48 * k
        after = sum(ATOM[n] @ np.array(start, float) for n in ATOM) / 6
        after = [round(v, 9) + 0.0 for v in after]
        pattern(c, (x, 5.6), start, 0.95, 0.42)
        c.arrow((x, 4.35), (x, 3.7), color="muted", width=1.4)
        c.text((x + 1.15, 4.02), "the mean", size="small")
        pattern(c, (x, 2.35), after, 0.95, 0.42)
        c.text((x, 0.6), words)
