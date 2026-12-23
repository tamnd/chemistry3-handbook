"""E1, Chapter 13, the figure of exr:cla-hundred-tests. A hundred tests of a cream that does nothing, thrown by a computer."""

import random

from _e1 import page
from _e1_13 import BACK_SIDE, note, quad

from chb.figlib import FULL, figure, tint

_coin = random.Random(2)
TESTS = [sum(_coin.random() < 0.5 for _ in range(20)) for _ in range(100)]
COUNT = [TESTS.count(k) for k in range(21)]
assert COUNT[4:16] == [1, 2, 5, 7, 12, 15, 18, 18, 8, 8, 5, 1] and sum(COUNT[4:16]) == 100


@figure("e1-13-problem-hundred-tests", size=(FULL, 2.35), kind="graph",
        alt="A bar chart of a hundred tests with twenty people each. The bars from 4 to 15 people who say yes have the heights 1, 2, 5, 7, 12, 15, 18, 18, 8, 8, 5, 1.")
def chart(c):
    page(c, FULL, 2.35)
    x0, y0, step, up = 0.9, 1.1, 0.59, 0.205
    c.segment((x0 - 0.35, y0), (x0 + 20.6 * step, y0), width=1.0)
    for k, n in enumerate(COUNT):
        x = x0 + step * k
        if n:
            quad(c, x - 0.23, y0, x + 0.23, y0 + up * n, color=BACK_SIDE, width=0.9, fill=tint(BACK_SIDE, 0.55))
            note(c, x, y0 + up * n + 0.24, str(n), "center")
        note(c, x, y0 - 0.28, str(k), "center")
    note(c, x0 + 10 * step, 0.35, "how many of 20 say smoother", "center", "mutedtext")
    note(c, x0 - 0.3, y0 + up * 18 + 0.1, "number of tests", colour="mutedtext")
