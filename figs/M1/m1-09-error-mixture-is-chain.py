"""M1, Chapter 9, fig:cop-error-mixture-is-chain. The wrong and the right chain from a mixture of equal amounts, model pair."""

from _m1_09 import GREY, RIGHT, WRONG, bead, beads, cross, page, words
from chb.figlib import FULL, figure


@figure("m1-09-error-mixture-is-chain", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="A bag with six A and six B, then a crossed-out chain with six of each in turn, and a right chain with ten A and two B.")
def error_mixture_is_chain(c):
    page(c, FULL, 2.4)
    for k, kind in enumerate("abbaabbaabab"):
        bead(c, (0.9 + 0.5 * (k % 4), 2.4 + 0.55 * (k // 4)), kind, r=0.15)
    c.rounded_rect(0.45, 1.95, 2.85, 3.95, 0.12, color=GREY, width=1.4)
    words(c, 1.65, 1.4, "the mixture")
    for y, text, note, colour in ((4.4, "abbabaabbaab", "“the chain is as the mixture”", WRONG), (1.9, "aaabaaaaabaa", "the end chooses: four A for one B", RIGHT)):
        c.arrow((3.3, 3.2 if y > 3 else 2.8), (4.6, y), color=colour, width=1.3)
        beads(c, 5.2, y, text, step=0.4, r=0.14)
        words(c, 5.1, y - 0.65, note, pos="right", colour=colour)
    cross(c, 10.4, 4.4)
