"""B3, Chapter 11, fig:gtl-data-lambda. The places of four words along lambda, and how many of the 64 words that read the same twice have how many places. Counted by data/B3/places-in-lambda, with the counts of chance for equal letters."""

import math
from collections import Counter

from _b3 import DNA, EDGE, GREY, page, tint
from _b3_01 import plot, words
from _b3_11 import SEAM, block, rows
from chb.figlib import FULL, figure

LENGTH = 48502
SHOW = ("GTCGAC", "GAATTC", "AAGCTT", "CTGCAG")
COUNTS = {r["word"]: int(r["lambda"]) for r in rows("places-in-lambda/extract/counts")}
PLACES = {w: [int(r["first_letter"]) for r in rows("places-in-lambda/extract/places") if r["word"] == w] for w in SHOW}
MEAN = (LENGTH - 5) / 4 ** 6
assert len(COUNTS) == 64 and abs(MEAN - 11.84) < 0.01
assert [len(PLACES[w]) for w in SHOW] == [COUNTS[w] for w in SHOW] == [2, 5, 6, 28]


@figure("b3-11-data-map-of-lambda", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Above four lines for the 48,502 pairs of lambda with marks: GTCGAC 2, GAATTC 5, AAGCTT 6 and CTGCAG 28 places. Below a bar chart: most of the 64 words have 1 to 8 places, fewer than the grey curve of chance foretells, which has its top at 11 and 12. One word has 28.")
def lam(c):
    page(c, FULL, 3.4)
    x0, w = 2.0, 10.2
    for k, word in enumerate(SHOW):
        y = 8.1 - 0.6 * k
        words(c, 0.15, y, word, "right")
        c.segment((x0, y), (x0 + w, y), color=tint(DNA, 0.45), width=3.0)
        for p in PLACES[word]:
            v = x0 + w * p / LENGTH
            c.segment((v, y - 0.19), (v, y + 0.19), color=SEAM, width=1.6)
        words(c, x0 + w + 0.6, y, str(len(PLACES[word])))
    for n in (0, 10000, 20000, 30000, 40000):
        v = x0 + w * n / LENGTH
        c.segment((v, 5.95), (v, 5.83), color=EDGE, width=0.8)
        words(c, v, 5.58, f"{n:,}" if n >= 10000 else str(n), colour="mutedtext")
    at = plot(c, 1.1, 1.15, 12.0, 3.45, (-0.6, 29), (0, 10), [0, 5, 10, 15, 20, 25], [0, 5, 10], "places of a word in lambda", "words")
    many = Counter(COUNTS.values())
    assert sum(many.values()) == 64
    for n, m in many.items():
        p, q = at(n - 0.36, 0), at(n + 0.36, m)
        block(c, p[0], q[0], p[1], q[1], tint(DNA, 0.35), DNA, 0.8)
    c.path([at(n, 64 * math.exp(-MEAN) * MEAN ** n / math.factorial(n)) for n in range(30)], color=GREY, width=1.8)
    p = at(14.6, 6.1)
    words(c, p[0], p[1], "chance, equal letters: mean 11.8", "right", "mutedtext")
    p = at(28, 1)
    words(c, p[0], p[1] + 0.35, "CTGCAG")
