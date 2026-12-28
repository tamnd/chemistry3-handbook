"""B3, Chapter 8, fig:cdn-check-solve. Check question: two messages that repeat, and their chains. The chains follow from data/B3/genetic-code."""

from _b3 import page
from _b3_01 import words
from _b3_08 import CODE, beads, word_strip
from chb.figlib import FULL, figure


@figure("b3-08-check-solve-a-word", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Message 1 repeats A and C: ACACACACACAC. It gives one chain with threonine and histidine in turn. Message 2 repeats CAA: CAACAACAACAA. It gives three different chains: only glutamine, only asparagine and only threonine.")
def solve(c):
    page(c, FULL, 2.7)
    for y, t, m in ((5.9, "message 1", "AC" * 6), (3.6, "message 2", "CAA" * 4)):
        words(c, 0.1, y, t, "right")
        word_strip(c, 2.1, y, m, w=0.42, frames=False)
        c.arrow((7.35, y), (8.15, y), color="ink", width=1.2)
    text = "AC" * 6
    beads(c, 8.75, 5.9, "".join(CODE[text[i:i + 3]] for i in range(0, 12, 3)), step=0.98, r=0.36)
    for k, y in enumerate((3.6, 2.2, 0.8)):
        beads(c, 8.75, y, CODE[("CAA" * 2)[k:k + 3]] * 4, step=0.98, r=0.36)
        if k:
            words(c, 7.9, y, "or", "left")
