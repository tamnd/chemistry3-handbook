"""M1, Chapter 9, fig:cop-check-first-and-last. The question of the check: which of the two was born first?"""

from _m1_09 import beads, key, page, words
from chb.figlib import FULL, figure


@figure("m1-09-check-first-and-last", size=(FULL, 1.8), aspect="auto", kind="particles",
        alt="Two chains of sixteen units. The upper one has twelve A and four B, the lower one three A and thirteen B.")
def check_first_and_last(c):
    page(c, FULL, 1.8)
    beads(c, 4.3, 3.3, "aabaaaabaabaaaba", step=0.38, r=0.13)
    beads(c, 4.3, 1.9, "bbabbbbbabbbbabb", step=0.38, r=0.13)
    words(c, 3.7, 3.3, "one chain", pos="left")
    words(c, 3.7, 1.9, "another chain", pos="left")
    key(c, 4.3, 0.75)
