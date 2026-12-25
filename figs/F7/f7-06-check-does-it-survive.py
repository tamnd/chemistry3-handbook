"""F7, Chapter 6, fig:chr-does-survive. For the check: five patterns on the three hydrogen atoms."""

from _f7 import page
from _f7_06 import pattern

from chb.figlib import FULL, figure

PATTERNS = ((1, 1, 1), (3, 0, 0), (1, 1, 0), (2, -1, -1), (0, 1, -1))


@figure("f7-06-check-does-it-survive", size=(FULL, 1.6), kind="drawing",
        alt="Five patterns on three places, with the letters a to e. a: 1, 1, 1. b: 3, 0, 0. c: 1, 1, 0. d: 2, minus 1, minus 1. e: 0, 1, minus 1. The first number stands at the right, the second at the upper left and the third at the lower left.")
def survive(c):
    page(c, FULL, 1.6)
    for k, p in enumerate(PATTERNS):
        x = 1.35 + 2.65 * k
        pattern(c, (x, 2.35), p, 0.88, 0.4)
        c.text((x, 0.5), "abcde"[k])
