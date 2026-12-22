"""F1, Chapter 12, fig:apx-repair. What each term adds for the polonium at 100 days, and what is still missing."""

import math

from _f1_12 import EXACT, MORE, SHORT, K, partial

from chb.figlib import FULL, figure

U = 100 * K
MISS = [partial(U, n) - math.exp(-U) for n in range(1, 6)]
assert [f"{m:+.4f}" for m in MISS] == ["+0.3940", "-0.1069", "+0.0186", "-0.0024", "+0.0002"]
NAMES = ("1", "- kt", r"+\frac{(kt)^2}{2}", r"-\frac{(kt)^3}{6}", r"+\frac{(kt)^4}{24}")
LEFT, WIDE, BIG = 10.0, 11.0, 20           # the zero of the bars, units for a miss of 1, and the enlargement on the right
ZERO2 = 18.3


@figure("f1-12-repair", size=(FULL, 2.75), kind="drawing",
        alt="Five rows, one for each term. The sums are 1, 0.4991, 0.6245, 0.6036 and 0.6062. The bars of the misses go right by 0.394, left by 0.107, "
            "right by 0.019, left by 0.002, and the last cannot be seen. Beside them the last three bars stand enlarged 20 times: right, left and "
            "a small one to the right.")
def repair(c):
    top = 8.6
    for x, words in ((1.4, "term"), (4.9, "sum so far"), (LEFT + 1.0, "too low or too high"), (ZERO2 + 0.6, "20 times larger")):
        c.text((x, top + 1.5), words, pos="center")
    c.segment((0, top + 0.85), (22.2, top + 0.85), color="ink", width=0.8)
    c.segment((LEFT, top + 0.5), (LEFT, -0.6), color=EXACT, width=1.3)
    c.segment((ZERO2, top - 3.3), (ZERO2, -0.6), color=EXACT, width=1.3)
    for n, (name, miss) in enumerate(zip(NAMES, MISS), 1):
        y = top - 0.35 - 1.95 * (n - 1)
        col = MORE if miss > 0 else SHORT
        c.label((1.4, y), name, pos="center")
        c.label((4.9, y), f"{partial(U, n):.4f}", pos="center", color=col)
        for zero, scale in ((LEFT, WIDE), (ZERO2, WIDE * BIG)):
            if zero == ZERO2 and n < 3:
                continue
            a, b = sorted((zero, zero + scale * miss))
            c.polygon([(a, y - 0.42), (b, y - 0.42), (b, y + 0.42), (a, y + 0.42)], fill=col, color=col, width=0.4)
