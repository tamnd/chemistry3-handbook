"""M1, Chapter 9, fig:cop-which-goes-next. The two wheels of the pair 0.1 and 0.1 at equal amounts: which one is turned depends on the end."""

import math
import random

from _m1_09 import GREY, ONE, TWO, bead, page, string, wheel, words
from chb.figlib import FULL, figure


@figure("m1-09-which-goes-next", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Left: a chain with the end A and below it a bag with as many A as B. Middle and right: two wheels. When the end is A, the part for A is 9 percent. When the end is B, the part for A is 91 percent.")
def which_goes_next(c):
    page(c, FULL, 2.95)
    f, r1, r2 = 0.5, 0.1, 0.1
    text = "abababa"
    string(c, [(0.6 + 0.34 * k, 5.9) for k in range(7)], text, r=0.13, width=1.0)
    bead(c, (0.6 + 0.34 * 7 + 0.02, 5.9), "*", r=0.07)
    words(c, 0.4, 6.75, "the end is A", pos="right")
    c.path([(0.9, 4.1), (0.55, 3.4), (0.55, 1.6), (0.9, 1.25), (3.2, 1.25), (3.55, 1.6), (3.55, 3.4), (3.2, 4.1)], color=GREY, width=1.6)
    dice = random.Random(3)
    kinds = list("ab" * 12)
    dice.shuffle(kinds)
    for k, kind in enumerate(kinds):
        bead(c, (0.95 + 0.44 * (k % 6) + 0.06 * (k // 6 % 2), 1.65 + 0.46 * (k // 6)), kind, r=0.13)
    words(c, 2.05, 0.6, "as many A as B")
    for x, title, s, colour in ((6.4, "if the end is A", r1 * f / (r1 * f + 1 - f), ONE), (11.0, "if the end is B", f / (f + r2 * (1 - f)), TWO)):
        words(c, x, 6.75, title, colour=colour)
        wheel(c, x, 4.05, 1.75, s)
        turn = math.pi * s
        words(c, x + 1.15 * math.sin(turn), 4.05 + 1.15 * math.cos(turn), "A")
        words(c, x - 1.15 * math.sin(turn), 4.05 - 1.15 * math.cos(turn), "B")
        c.polygon([(x - 0.16, 6.2), (x + 0.16, 6.2), (x, 5.75)], fill="ink", color="ink", width=0.6)
        words(c, x, 1.55, f"A in {100 * s:.0f} of 100")
    words(c, 8.7, 0.6, "$r_1 = r_2 = 0.1$")
