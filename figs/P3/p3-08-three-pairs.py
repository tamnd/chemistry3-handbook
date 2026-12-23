"""P3, Chapter 8, fig:fug-three-pairs. A mixture of 3 dark and 7 light molecules, and the chance of each kind of pair."""

import math

from _p3_08 import page, rect, words

from chb.figlib import FULL, figure

DARK, PALE = "#1E3A8A", "#F6D9A8"
SPOTS = ((1.15, 4.75, 2), (2.65, 5.0, 1), (4.2, 4.55, 2), (0.95, 3.3, 2), (2.2, 3.55, 2), (3.55, 3.2, 1), (4.75, 3.35, 2), (1.4, 1.95, 1), (2.85, 2.0, 2), (4.4, 1.9, 2))


@figure("p3-08-three-pairs", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="A box with three dark molecules, gas 1, and seven light ones, gas 2. Beside it are the three kinds of pairs with their chances: two dark ones 0.3 times 0.3 is 0.09, one of each 2 "
            "times 0.3 times 0.7 is 0.42, two light ones 0.7 times 0.7 is 0.49.")
def pairs(c):
    page(c, FULL, 2.6)
    n1 = sum(k == 1 for *_, k in SPOTS)
    assert (n1, len(SPOTS)) == (3, 10) and abs(0.09 + 0.42 + 0.49 - 1) < 1e-12
    r = 0.25
    def ball(x, y, k):
        c.circle((x, y), r, n=40, fill=DARK if k == 1 else PALE, color="ink", width=0.7)
    rect(c, 0.4, 1.3, 5.3, 5.5, "white", "ink", 1.1)
    for x, y, k in SPOTS:
        ball(x, y, k)
    ball(0.75, 0.6, 1)
    words(c, 1.15, 0.6, "$x_1 = 0.3$", pos="right")
    ball(3.2, 0.6, 2)
    words(c, 3.6, 0.6, "$x_2 = 0.7$", pos="right")
    words(c, 6.9, 5.9, "pair", "mutedtext")
    words(c, 9.8, 5.9, "chance", "mutedtext")
    words(c, 12.6, 5.9, "its number", "mutedtext")
    for y, (i, j), text, b in ((4.8, (1, 1), r"$x_1 x_1 = 0.09$", "$B_{11}$"), (3.4, (1, 2), r"$2\,x_1 x_2 = 0.42$", "$B_{12}$"), (2.0, (2, 2), r"$x_2 x_2 = 0.49$", "$B_{22}$")):
        ball(6.9 - r, y, i)
        ball(6.9 + r, y, j)
        words(c, 9.8, y, text)
        words(c, 12.6, y, b)
    c.segment((6.1, 5.5), (13.3, 5.5), color="muted", width=0.7)
