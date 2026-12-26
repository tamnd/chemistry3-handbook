"""M1, Chapter 9, fig:cop-opening. Chains by lot from the drift of the model pair 4 and 0.25 in the middle of each twenty-fourth part of the conversion."""

import random

from _m1_09 import GREY, MODEL, draw_chain, drift, key, page, string, words
from chb.figlib import FULL, figure


@figure("m1-09-opening-coloured-strip", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="Twenty-four chains of twenty units stand side by side in the order of their birth. In the first ones four of five units are full beads. The share of the open beads grows to the right, and the last five chains have hardly any full bead. The mixture at the start is half and half.")
def opening_coloured_strip(c):
    page(c, FULL, 2.75)
    dice, n, high = random.Random(4), 24, 20
    rows = drift(0.5, *MODEL, [(k + 0.5) / n for k in range(n)])
    for k, (_, f, _, _) in enumerate(rows):
        text = draw_chain(high, max(f, 1e-6), *MODEL, dice.randrange(10**6))
        x = 1.0 + 0.5 * k
        string(c, [(x, 1.35 + 0.235 * j) for j in range(high)], text, r=0.092, width=0.8)
    c.arrow((0.8, 0.85), (12.75, 0.85), color="ink", width=1.1)
    words(c, 0.8, 0.4, "born first", pos="right")
    words(c, 12.75, 0.4, "born last", pos="left")
    key(c, 5.75, 0.4)
    words(c, 0.8, 6.5, "each column is one chain; the mixture at the start: as many A as B", pos="right", colour=GREY)
