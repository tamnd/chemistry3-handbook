"""B3, Chapter 11, fig:gtl-ends-that-fit. Six ends after a cut, three from the left and three from the right, and the pairs that fit. The program finds the pairs from the letters."""

from _b3 import EDGE, RIGHT, page
from _b3_01 import words
from _b3_11 import halves, piece
from _b3_strand import APART, partner
from chb.figlib import FULL, figure

P = 0.56
LEFT = (("GAATTC", 1), ("CAATTG", 1), ("CTGCAG", 5))
RIGHTS = (("GAATTC", 1), ("GGATCC", 1), ("CTGCAG", 5))


def free(word, cut):
    """The free letters from 5' to 3', and True when they belong to the end 5'. Both ends of such a word have the same."""
    a, b = min(cut, len(word) - cut), max(cut, len(word) - cut)
    if partner(word)[::-1] != word:
        raise ValueError(word)
    return word[a:b], cut < len(word) - cut


PAIRS = [(i, j) for i, a in enumerate(LEFT) for j, b in enumerate(RIGHTS) if free(*a)[1] == free(*b)[1] and partner(free(*a)[0])[::-1] == free(*b)[0]]
if PAIRS != [(0, 0), (1, 0), (2, 2)]:
    raise ValueError(PAIRS)


@figure("b3-11-ends-that-fit", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Three ends on the left and three on the right, with arrows between the pairs that fit. The ends of GAATTC and of CAATTG on the left both fit the end of GAATTC on the right. The two ends of CTGCAG fit each other. The end of GGATCC with the letters GATC fits none of them.")
def fit(c):
    page(c, FULL, 3.4)
    ys = (6.1, 3.45, 0.8)
    x, z = 0.75, 9.7
    for j, (w, k) in enumerate(LEFT):
        piece(c, x, ys[j], *halves(w, k)[0], pitch=P)
        words(c, x + 1.75 * P, ys[j] + (APART if k < 3 else 0.0), w, "right", "mutedtext")
    for j, (w, k) in enumerate(RIGHTS):
        piece(c, z - P, ys[j], *halves(w, k)[1], pitch=P)
        words(c, z - 0.35, ys[j] + (0.0 if k < 3 else APART), w, "right", "mutedtext")
    for i, j in PAIRS:
        c.arrow((4.5, ys[i] + 0.65), (8.85, ys[j] + 0.65), color=RIGHT, width=1.8, both=True)
    words(c, 8.75, ys[1] + 0.65, "no partner here", "left", EDGE)
