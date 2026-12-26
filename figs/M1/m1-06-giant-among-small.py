"""M1, Chapter 6, fig:gel-giant-among-small. The ten largest molecules at three conversions."""

import math
import random

from _m1_06 import FILL, GREY, ONE, TWO, page, words

from chb.figlib import FULL, figure

def crowd(p, seed=4, n=3000):
    """The sizes of the molecules, the largest first. All arms are shuffled, and the share p of them is tied in pairs. Rings are allowed."""
    dice, up = random.Random(seed), list(range(n))

    def top(i):
        while up[i] != i:
            up[i] = up[up[i]]
            i = up[i]
        return i

    arms = [i for i in range(n) for _ in range(3)]
    dice.shuffle(arms)
    for k in range(int(p * len(arms) / 2)):
        up[top(arms[2 * k])] = top(arms[2 * k + 1])
    size = {}
    for i in range(n):
        size[top(i)] = size.get(top(i), 0) + 1
    return sorted(size.values(), reverse=True)


@figure("m1-06-giant-among-small", size=(FULL, 2.7), kind="graph",
        alt="Three rows of ten squares. The area of a square is the number of units. At 0.40 the largest molecule has 43 units, at 0.50 it has 157. At 0.55 the first square has 1399 units and is far larger than all others, and the second one has 35.")
def giant_among_small(c):
    page(c, FULL, 2.7)
    for k, (p, first, second) in enumerate([(0.40, 43, 38), (0.50, 157, 101), (0.55, 1399, 35)]):
        y, big = 4.95 - 1.95 * k, crowd(p)[:10]
        assert (big[0], big[1]) == (first, second)
        c.label((1.1, y + 0.55), rf"p = {p:.2f}", pos="center")
        c.segment((2.1, y - 0.12), (13.1, y - 0.12), color=GREY, width=0.8)
        for j, n in enumerate(big):
            s = 0.034 * math.sqrt(n)
            x = 3.6 + 1.0 * (j - 1) + 1.15 if j else 3.1
            c.polygon([(x - s / 2, y), (x + s / 2, y), (x + s / 2, y + s), (x - s / 2, y + s)], fill=TWO if j == 0 else ONE, color=None, layer=FILL)
            words(c, x, y - 0.4, str(n), TWO if j == 0 else "ink")
    words(c, 13.1, 6.55, "area of a square: number of units", pos="left", colour="mutedtext")
