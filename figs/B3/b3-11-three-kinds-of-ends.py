"""B3, Chapter 11, fig:gtl-three-kinds. Three words that read the same twice, each cut: GAATTC behind one letter, CTGCAG behind five, CAGCTG behind three."""

from _b3 import page
from _b3_01 import words
from _b3_11 import halves, piece
from chb.figlib import FULL, figure

ROWS = (("GAATTC", 1, r"5$^\prime$ end longer"), ("CTGCAG", 5, r"3$^\prime$ end longer"), ("CAGCTG", 3, "blunt"))
P = 0.62


@figure("b3-11-three-kinds-of-ends", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="Three rows, each with a cut double strand. GAATTC: each piece has four free letters, AATT, on the strand that ends in 5 prime. CTGCAG: each piece has four free letters, TGCA, on the strand that ends in 3 prime. CAGCTG: both strands of each piece end together.")
def kinds(c):
    page(c, FULL, 3.5)
    for j, (word, cut, name) in enumerate(ROWS):
        y = 6.35 - 2.95 * j
        words(c, 0.15, y + 1.0, name, "right")
        words(c, 0.15, y + 0.52, word, "right", "mutedtext")
        one, two = halves(word, cut)
        piece(c, 4.3, y, *one, pitch=P)
        piece(c, 4.3 + abs(len(word) - 2 * cut) * P + 1.9, y, *two, pitch=P)
