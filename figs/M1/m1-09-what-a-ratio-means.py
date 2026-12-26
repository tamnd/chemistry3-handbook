"""M1, Chapter 9, fig:cop-what-a-ratio-means. What the end A does at equal amounts of A and B for four values of its ratio."""

import math

from _m1_09 import GREY, TWO, page, tint, wheel, words
from chb.figlib import FULL, figure


@figure("m1-09-what-a-ratio-means", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Four wheels with two parts, for the ratios 0, 0.4, 1 and 10. The part for the own kind is nothing, 29 percent, 50 percent and 91 percent.")
def what_a_ratio_means(c):
    page(c, FULL, 2.9)
    for k, (r, a, b) in enumerate(((0, "never", "its own"), (0.4, "more often", "the other"), (1, "takes", "what comes"), (10, "nearly always", "its own"))):
        x = 1.75 + 3.3 * k
        s = r / (1 + r)
        words(c, x, 6.75, f"$r_1 = {r}$")
        wheel(c, x, 4.7, 1.3, s) if s else c.circle((x, 4.7), 1.3, n=72, fill=tint(TWO, 0.55), color=TWO, width=1.0)
        if s > 0.1:
            words(c, x + 0.78 * math.sin(math.pi * s), 4.7 + 0.78 * math.cos(math.pi * s), "A")
        if s < 0.9:
            words(c, x - (0.78 * math.sin(math.pi * (1 - s)) if s else 0), 4.7 + (0.78 * math.cos(math.pi * (1 - s)) if s else 0), "B")
        words(c, x, 2.75, f"A in {100 * s:.0f} of 100")
        words(c, x, 1.75, a, colour=GREY)
        words(c, x, 1.3, b, colour=GREY)
    words(c, 6.73, 0.45, "the end is A, and the mixture has as many A as B", colour=GREY)
