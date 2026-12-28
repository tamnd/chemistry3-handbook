"""B3, Chapter 7, fig:rnp-keep. A gene with five exons, of which the three in the middle may stay or go: eight messages. The moving figure is interactive/keep-or-leave."""

import itertools

from _b3 import GREY, page, tint
from _b3_01 import words
from chb.figlib import FULL, figure

INK = ("#0F6868", "#1D4ED8", "#B45309", "#86198F", "#475569")
WIDE = (0.9, 0.6, 0.75, 0.6, 1.1)


def exon(c, x, y, k, h=0.42):
    c.rounded_rect(x, y - h / 2, x + WIDE[k], y + h / 2, 0.04, fill=tint(INK[k], 0.65), color=INK[k], width=1.0)
    words(c, x + WIDE[k] / 2, y, str(k + 1))


@figure("b3-07-keep-or-leave", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Above, a gene with five numbered boxes and lines between them. Below, eight messages in two columns: 12345, 1345, 1245, 1235, 145, 135, 125 and 15.")
def keep_or_leave(c):
    page(c, FULL, 2.55)
    y, x = 5.55, 1.7
    c.segment((x, y), (x + 9.9, y), color=GREY, width=1.8)
    for k in range(5):
        exon(c, x + 2.2 * k, y, k)
    words(c, 0.1, y, "the gene", "right")
    words(c, 0.1, 4.55, "eight messages", "right")
    ways = sorted(itertools.product((True, False), repeat=3), key=lambda t: -sum(t))
    if len(ways) != 8:
        raise ValueError("three switches give eight messages")
    for n, way in enumerate(ways):
        u, v = 1.7 + 6.0 * (n // 4), 3.65 - 0.85 * (n % 4)
        for k in range(5):
            if k in (0, 4) or way[k - 1]:
                exon(c, u, v, k)
                u += WIDE[k]
