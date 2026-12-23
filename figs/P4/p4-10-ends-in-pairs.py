"""P4, Chapter 10, fig:whl-pairs. 4 carriers have 6 pairs, and 8 carriers in the same box have 28."""

import itertools

from _p4_10 import FULL, HIDDEN, USED, page, tint

from chb.figlib import figure

FOUR = ((1.1, 3.4), (4.6, 3.0), (2.0, 0.9), (4.9, 0.7))
EIGHT = (*FOUR, (3.1, 3.75), (0.8, 1.9), (3.4, 0.45), (5.3, 1.95))
for spots, n in ((FOUR, 6), (EIGHT, 28)):
    assert len(list(itertools.combinations(spots, 2))) == n


@figure("p4-10-ends-in-pairs", size=(FULL, 2.45), kind="particles",
        alt="Two boxes of the same size. The left one has 4 carriers and 6 lines between them. The right one has 8 carriers and 28 lines.")
def pairs(c):
    page(c, FULL, 2.45)
    for x0, spots, words in ((0.1, FOUR, "4 carriers, 6 pairs"), (7.25, EIGHT, "8 carriers, 28 pairs")):
        y0 = 1.05
        c.polygon([(x0, y0), (x0 + 6.1, y0), (x0 + 6.1, y0 + 4.3), (x0, y0 + 4.3)], width=1.0)
        at = [(x0 + x, y0 + y) for x, y in spots]
        for p, q in itertools.combinations(at, 2):
            c.segment(p, q, color=tint(USED, 0.35), width=0.6)
        for p in at:
            c.point(p, color=HIDDEN, r=3.8)
        c.text((x0 + 3.05, 0.55), words, pos="center")
