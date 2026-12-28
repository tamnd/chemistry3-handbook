"""B3, Chapter 11, fig:gtl-problem-end. Four drawings of the cut GAATTC behind the G. A ring at the end of a strand is an OH group when it is open and a phosphate when it is filled."""

from _b3 import DNA, PHOSPHORUS, page
from _b3_01 import panel, words
from _b3_strand import partner
from chb.figlib import FULL, figure

WORD = "GAATTC"
LOW = partner(WORD)
CASES = ((5, 1, False), (1, 5, False), (1, 5, True), (3, 3, False))      # cut above, cut below, OH and phosphate changed
assert LOW == "CTTAAG"


def drawing(c, x, y, k, above, below, swapped):
    panel(c, x, y, x + 6.5, y + 2.55)
    words(c, x + 0.3, y + 2.2, str(k + 1))
    p, gap = 0.47, 1.0
    x0 = x + 1.35
    for text, cut, v, d, upper in ((WORD, above, y + 1.55, 0.36, True), (LOW, below, y + 0.98, -0.36, False)):
        for j, t in enumerate(text):
            words(c, x0 + j * p + (gap if j >= cut else 0), v, t)
        a, b = x0 + (cut - 1) * p + 0.2, x0 + cut * p + gap - 0.2
        w = v + d
        c.segment((x0 - 0.55, w), (a, w), color=DNA, width=2.2)
        c.segment((b, w), (x0 + 5 * p + gap + 0.55, w), color=DNA, width=2.2)
        for q, three in ((a, upper), (b, not upper)):
            c.circle((q, w), 0.11, fill="#FFFFFF" if three != swapped else PHOSPHORUS, color=PHOSPHORUS, width=1.2)
        words(c, x0 - 0.65, w, r"5$^\prime$" if upper else r"3$^\prime$", "left", "mutedtext")
        words(c, x0 + 5 * p + gap + 0.65, w, r"3$^\prime$" if upper else r"5$^\prime$", "right", "mutedtext")


@figure("b3-11-problem-which-end", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Four drawings of GAATTC after a cut. 1: GAATT and C above, C and TTAAG below. 2: G and AATTC above, CTTAA and G below, open rings at the 3 prime ends and filled ones at the 5 prime ends. 3: the same letters with the rings changed. 4: both strands cut in the middle.")
def ends(c):
    page(c, FULL, 2.55)
    for k, case in enumerate(CASES):
        drawing(c, 0.1 + 6.7 * (k % 2), 3.85 - 2.7 * (k // 2), k, *case)
    c.circle((3.6, 0.6), 0.11, fill="#FFFFFF", color=PHOSPHORUS, width=1.2)
    words(c, 3.85, 0.6, "OH group", "right")
    c.circle((7.4, 0.6), 0.11, fill=PHOSPHORUS, color=PHOSPHORUS, width=1.2)
    words(c, 7.65, 0.6, "phosphate", "right")
