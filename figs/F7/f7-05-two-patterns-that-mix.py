"""F7, Chapter 5, fig:mtx-two-mix. Two patterns with the sum zero, and what a turn makes of each."""

import numpy as np
from _f7 import TURN, page
from _f7_05 import ATOM, TEX, pattern

from chb.figlib import FULL, figure

FIRST, SECOND = np.array([2, -1, -1]), np.array([0, 1, -1])
ROWS = ((FIRST, (-0.5, 1.5), (r"=-\tfrac12\;\cdot", r"+\tfrac32\;\cdot")), (SECOND, (-0.5, -0.5), (r"=-\tfrac12\;\cdot", r"-\tfrac12\;\cdot")))


@figure("f7-05-two-patterns-that-mix", size=(FULL, 2.4), kind="drawing",
        alt="Two rows of patterns on three atoms. Blue filled balls are numbers above zero, orange open ones are below zero. Above, the pattern 2, minus 1, minus 1 becomes minus 1, 2, minus 1 under the turn C 3. This is minus one half times the first pattern plus three halves times the second. Below, the pattern 0, 1, minus 1 becomes minus 1, 0, 1. This is minus one half times the first pattern minus one half times the second.")
def mix(c):
    page(c, FULL, 2.4)
    for k, (start, (a, b), words) in enumerate(ROWS):
        y = 4.55 - 3.0 * k
        after = ATOM["C3"] @ start
        assert np.allclose(after, a * FIRST + b * SECOND) and after.sum() == 0
        for x, values in ((1.3, start), (5.0, after), (8.6, FIRST), (12.2, SECOND)):
            pattern(c, (x, y), values, 0.72, 0.42)
        c.arrow((2.6, y), (3.65, y), color=TURN, width=1.5)
        c.label((3.12, y + 0.4), TEX["C3"], pos="center", color=TURN)
        c.label((6.95, y), words[0], pos="center")
        c.label((10.55, y), words[1], pos="center")
