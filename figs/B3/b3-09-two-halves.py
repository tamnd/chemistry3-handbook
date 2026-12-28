"""B3, Chapter 9, fig:rbs-two-halves. The two parts of the ribosome of E. coli, and what they are made of."""

from _b3 import RNA, page
from _b3_01 import lines, words
from _b3_09 import LARGE, PROTEIN, SMALL, ribosome
from chb.figlib import FULL, figure


@figure("b3-09-two-halves", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left: a large dome and a smaller flat part, drawn apart, with a line of 20 nanometres for the whole. Right: a list. The large half has two RNA chains with about 2900 and 120 letters and 31 proteins. The small half has one RNA chain with about 1540 letters and 21 proteins. A bar shows 65 percent RNA and 35 percent protein.")
def halves(c):
    page(c, FULL, 2.6)
    x = 2.75
    ribosome(c, x, 1.75, 0.85, lower=False)
    ribosome(c, x, 1.15, 0.85, upper=False)
    words(c, x, 3.95, "large half", colour=LARGE)
    words(c, x, 1.12, "small half", colour=SMALL)
    c.segment((x - 2.3, 5.9), (x + 2.3, 5.9), width=1.1)
    for d in (-2.3, 2.3):
        c.segment((x + d, 5.8), (x + d, 6.0), width=1.1)
    words(c, x, 6.2, "about 20 nm")
    lines(c, 5.8, 4.9, ("RNA of about 2900 letters", "RNA of 120 letters", "31 proteins"), "right")
    lines(c, 10.6, 4.7, ("makes the bond", "between amino acids"), "right", LARGE)
    lines(c, 5.8, 2.3, ("RNA of about 1540 letters", "21 proteins"), "right")
    lines(c, 10.6, 2.3, ("tests the word", "of the message"), "right", SMALL)
    c.segment((5.6, 3.05), (13.2, 3.05), color="#D5D9DE", width=0.8)
    a, b, w = 5.8, 0.7, 7.3
    c.polygon([(a, b), (a + 0.65 * w, b), (a + 0.65 * w, b + 0.5), (a, b + 0.5)], fill=RNA, color=None)
    c.polygon([(a + 0.65 * w, b), (a + w, b), (a + w, b + 0.5), (a + 0.65 * w, b + 0.5)], fill=PROTEIN, color=None)
    words(c, a + 0.325 * w, b + 0.25, "RNA, 65\\% of the mass", colour="white")
    words(c, a + 0.825 * w, b + 0.25, "protein, 35\\%", colour="white")
