"""M1, Chapter 10: block by block."""

import random

from _m1_10 import arrow, bead, page, strand, words

from chb.figlib import FULL, figure


H = 2.2


@figure("m1-10-block-by-block", size=(FULL, H), aspect="auto", kind="particles",
        alt="Three moments. First four chains of six light beads, three with a bright living end and one with a black dead end. Then dark beads lie between the same chains. At the end the three "
            "living chains have six dark beads more behind the light ones, and the dead chain is as it was.")
def blocks(c):
    page(c, FULL, H)
    for x, what in ((1.35, "first monomer gone"), (5.9, "the second one comes"), (11.1, "each living end goes on")):
        words(c, x, 5.1, what)
    ends = ("pair", "pair", "dead", "pair")
    for j, end in enumerate(ends):
        y = 4.2 - 1.05 * j
        strand(c, 0.35, y, "b" * 6, end)
        strand(c, 4.6, y, "b" * 6, end)
        strand(c, 9.2, y, "b" * 6 + ("aaaaaa" if end == "pair" else ""), end)
    dice = random.Random(5)
    for j in range(18):
        bead(c, (4.7 + 0.48 * (j % 6) + dice.uniform(-0.09, 0.09), 3.68 - 1.05 * (j // 6) + dice.uniform(-0.1, 0.1)), "a", 0.09)
    for x in (2.75, 7.75):
        arrow(c, (x, 2.6), (x + 1.0, 2.6))
