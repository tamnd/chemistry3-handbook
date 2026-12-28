"""B3, Chapter 14, fig:cpr-near-matches. Expected places in our genome for guides of 10 to 20 letters with at most 0 to 4 wrong letters. The moving figure is interactive/near-matches."""

import math

from _b3 import GREY, page
from _b3_01 import plot, words
from _b3_numbers import LETTERS
from chb.figlib import FULL, figure

INKS = ("#1E3A8A", "#0E7490", "#4D7C0F", "#B45309", "#BE123C")


def expected(k, m, pairs=LETTERS["human, one set"]):
    return 2 * pairs / 16 * sum(math.comb(k, i) * 3**i for i in range(m + 1)) / 4**k


@figure("b3-14-near-matches", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Expected places in our genome on a log scale against the length of the guide, from 10 to 20 letters. Five falling lines for at most 0, 1, 2, 3 and 4 wrong letters. For 20 letters they end at 0.00035, 0.02, 0.6, 11 and 150. A dashed line marks one place.")
def near_matches(c):
    page(c, FULL, 3.0)
    at = plot(c, 2.1, 1.1, 8.9, 5.7, (10, 20), (-4, 8), list(range(10, 21, 2)), [-4, -2, 0, 2, 4, 6, 8], "letters of the guide", "places that fit by chance",
              ywords=["0.0001", "0.01", "1", "100", "10,000", "1 million", "100 million"])
    c.segment(at(10, 0), at(20, 0), color=GREY, width=1.2, dash="dashed")
    for m, ink in enumerate(INKS):
        pts = [at(k, math.log10(expected(k, m))) for k in range(10, 21)]
        c.path(pts, color=ink, width=1.6)
        for p in pts:
            c.circle(p, 0.05, fill=ink, color=ink)
        v = expected(20, m)
        words(c, pts[-1][0] + 0.15, pts[-1][1], f"{('none wrong', 'one', 'two', 'three', 'four')[m]}: {(f'{v:.2g}' if v < 100 else '150')}", "right", ink)
    words(c, at(20, 0)[0] + 0.15, at(20, 3.05)[1], "wrong, at most", "right", GREY)
