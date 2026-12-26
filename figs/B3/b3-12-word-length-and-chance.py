"""B3, Chapter 12, fig:pcr-word-length. Matches by chance of a word with L letters in 2 * 3.055e9 places: 6.11e9 / 4^L."""

import math

from _b3 import DNA, WRONG
from _b3_01 import plot, words
from _b3_numbers import LETTERS
from _b3_12 import page
from chb.figlib import FULL, figure


@figure("b3-12-word-length-and-chance", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Matches by chance on a log scale against the length of the word, from 10 to 20 letters. The points fall on a straight line, from 5800 at 10 letters to one in 180 at 20 letters. A dashed line at one match is crossed between 16 and 17 letters.")
def word_length(c):
    page(c, FULL, 2.7)
    at = plot(c, 2.3, 1.15, 10.4, 4.9, (9.5, 20.5), (-3, 4), list(range(10, 21)), [-3, -2, -1, 0, 1, 2, 3, 4], "letters of the word", "matches by chance", ywords=["0.001", "0.01", "0.1", "1", "10", "100", "1000", "10,000"])
    v = {n: 2 * LETTERS["human, one set"] / 4**n for n in range(10, 21)}
    c.segment(at(9.5, 0), at(20.5, 0), color=WRONG, width=1.2, dash="dashed")
    c.path([at(n, math.log10(a)) for n, a in v.items()], color=DNA, width=1.2)
    for n, a in v.items():
        c.circle(at(n, math.log10(a)), 0.1, fill=DNA, color=DNA)
    for n, t, d, e in ((10, "5800", 0.25, 0.02), (16, "1.4", 0.12, 0.28), (17, "0.36", -0.85, -0.25), (20, "1 in 180", -0.7, 0.42)):
        p = at(n, math.log10(v[n]))
        words(c, p[0] + d, p[1] + e, t, "right")
