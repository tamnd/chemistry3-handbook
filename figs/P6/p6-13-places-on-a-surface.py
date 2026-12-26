"""P6, Chapter 13, fig:nei-places. The 16 ways to fill a ring of four places, with their weights."""

import itertools

from _p6_13 import FACTOR, FULL, MANY, loop, page, words
from chb.figlib import figure


@figure("p6-13-places-on-a-surface", size=(FULL, 2.7), kind="drawing",
        alt="Five columns of rings with four places. None full: 1 way. One full: 4 ways. Two full: 4 ways as neighbours, with a "
            "short thick line, and 2 ways across. Three full: 4 ways with two lines. All four full: 1 way with four lines. Below "
            "stand the weights 1, x, b x squared, x squared, b squared x cubed, b to the fourth x to the fourth.")
def f(c):
    page(c, FULL, 2.7)
    lots = {n: [] for n in range(5)}
    for s in itertools.product((1, -1), repeat=4):
        pairs = sum(s[i] > 0 and s[i - 1] > 0 for i in range(4))
        lots[s.count(1)].append((-pairs, s))
    names = {0: ("1 way", "$1$"), 1: ("4 ways", "$x$"), 2: ("4 + 2 ways", "$b\\,x^2$ and $x^2$"), 3: ("4 ways", "$b^2x^3$"), 4: ("1 way", "$b^4x^4$")}
    for n, lot in lots.items():
        x = (0.95, 3.45, 6.55, 9.65, 12.3)[n]
        lot.sort(key=lambda p: p[0])
        words(c, x, 6.35, f"{n} full")
        for i, (_, s) in enumerate(lot):
            u = x if len(lot) == 1 else x + (0.6 if i % 2 else -0.6)
            loop(c, u, 5.15 - 1.25 * (i // 2), s, a=0.36, gap=0.2, joints="pair")
        words(c, x, 1.1, names[n][0], color=MANY)
        words(c, x, 0.45, names[n][1], color=FACTOR)
    assert [len(v) for v in lots.values()] == [1, 4, 6, 4, 1]
