"""M1, Chapter 9, fig:cop-error-copolymer-is-blend. A mixture of two plastics against a copolymer."""

import math

from _m1_09 import GREY, page, panel, string, words
from chb.figlib import FULL, figure


@figure("m1-09-error-copolymer-is-blend", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two boxes. Left a mixture of two plastics: some chains only of full beads, others only of open beads, in separate places. Right a copolymer: each chain has both kinds.")
def error_copolymer_is_blend(c):
    page(c, FULL, 2.5)
    for x0, title, texts in ((0.3, "a mixture of two plastics", ("a" * 13, "a" * 13, "b" * 13, "b" * 13)), (7.0, "a copolymer", ("aababbabaabab", "babaabbabaaba", "abbabaababbab", "babbabaabaabb"))):
        panel(c, x0, 1.2, x0 + 6.1, 5.5, k=0.97)
        words(c, x0 + 0.05, 5.9, title, pos="right")
        for k, text in enumerate(texts):
            string(c, [(x0 + 0.55 + 0.41 * j, 4.75 - 0.98 * k + 0.12 * math.sin(0.9 * j + k)) for j in range(13)], text, r=0.12, width=1.0)
    words(c, 3.35, 0.6, "each chain one kind", colour=GREY)
    words(c, 10.05, 0.6, "both kinds in each chain", colour=GREY)
