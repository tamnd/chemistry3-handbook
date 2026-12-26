"""M1, Chapter 9, fig:cop-check-which-end. The question of the check: the end A among two A and six B."""

from _m1_09 import GREY, bead, page, string, words
from chb.figlib import FULL, figure


@figure("m1-09-check-which-end", size=(FULL, 2.0), aspect="auto", kind="particles",
        alt="A chain of nine units ends in a full bead A. Around the end float six open beads B and two full beads A.")
def check_which_end(c):
    page(c, FULL, 2.0)
    text = "bababbaba"
    string(c, [(1.0 + 0.36 * k, 2.6 + 0.12 * (-1) ** k) for k in range(9)], text, r=0.14, width=1.0)
    bead(c, (1.0 + 0.36 * 9 + 0.03, 2.72 - 0.12), "*", r=0.075)
    spots = [(5.6, 3.7), (6.6, 2.0), (7.5, 3.3), (8.7, 2.2), (9.5, 3.6), (10.5, 2.4), (7.0, 4.3), (11.3, 3.5)]
    for p, kind in zip(spots, "babbbabb", strict=True):
        bead(c, p, kind, r=0.16)
    words(c, 1.0, 0.95, "$r_1 = 3$ for the end A", pos="right")
    words(c, 5.6, 0.95, "which one comes next, and how likely is it?", pos="right", colour=GREY)
