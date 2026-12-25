"""M1, Chapter 4, fig:stg-check-what-conversion. Three samples on the scale of the free ends."""

import math

from _m1_04 import ONE, dot, page, words

from chb.figlib import FULL, figure

W = FULL * 0.9


@figure("m1-04-check-what-conversion", size=(W, 1.25), kind="graph",
        alt="One axis with the free ends in percent, from 20 on the left to 0.1 on the right, in equal factors. The marks are 20, 10, 5, 2, 1, 0.5, 0.25 and 0.1. The sample R stands at 10, "
            "S at 2 and T at 0.25.")
def three(c):
    page(c, W, 1.25)

    def x(percent):
        return 0.6 + 4.7 * math.log10(20 / percent)

    c.arrow((0.4, 1.5), (11.8, 1.5), width=0.9)
    for p in (20, 10, 5, 2, 1, 0.5, 0.25, 0.1):
        c.segment((x(p), 1.4), (x(p), 1.6), width=0.8)
        words(c, x(p), 1.05, f"{p:g}")
    words(c, 6.0, 0.35, "free ends, percent of all ends")
    for name, p in (("R", 10), ("S", 2), ("T", 0.25)):
        c.segment((x(p), 1.6), (x(p), 2.1), color=ONE, width=0.8)
        dot(c, (x(p), 2.1), colour=ONE, r=0.11)
        words(c, x(p), 2.6, name)
