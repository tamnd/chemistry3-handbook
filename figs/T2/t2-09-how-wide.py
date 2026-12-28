"""T2, Chapter 9, fig:dst-how-wide. The same height for one, two and ten times the feed, and the width that goes with it."""

import math

from _t2_09 import FULL, GREY, WATER, page, tint, tower, words

from chb.figlib import figure


@figure("t2-09-how-wide", size=(FULL, 3.3), kind="drawing",
        alt="Three towers of the same height with eight floors each. The second is 1.4 times as wide as the first and the third is 3.2 times "
            "as wide. Under each stands its round area, one, two and ten times as large.")
def views(c):
    page(c, FULL, 3.3)
    d = 0.9
    for m, k, name in ((2.0, 1, "1 feed"), (5.4, 2, "2 feeds"), (10.4, 10, "10 feeds")):
        w = d * math.sqrt(k)
        tower(c, m - w / 2, 3.0, w, 4.1, 8, vapours=False, drop=False, chan=0.12)
        words(c, m, 7.1 + 0.2 * w + 0.3, name)
        c.path([(m + w / 2 * math.cos(t), 1.75 + 0.28 * w / 2 * math.sin(t)) for t in [math.pi * i / 40 for i in range(81)]], closed=True,
               color=WATER, fill=tint(WATER, 0.8), width=1.1)
        c.arrow((m - w / 2, 1.1), (m + w / 2, 1.1), color=GREY, width=0.8, both=True)
        words(c, m, 0.65, f"{math.sqrt(k):.1f} wide" if k > 1 else "1 wide")
        words(c, m + w / 2 + 0.12, 1.75, f"area {k}", pos="right", colour=WATER)
