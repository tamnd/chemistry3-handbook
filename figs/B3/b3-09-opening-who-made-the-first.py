"""B3, Chapter 9, fig:rbs-opening. A circle: a machine makes proteins, and the machine must be made too."""

import math

from _b3 import EDGE, GREY, PROTEIN, page, tint
from _b3_01 import chain, lines, panel, words
from chb.figlib import FULL, figure


@figure("b3-09-opening-who-made-the-first", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A circle of two boxes. An arrow goes from a box with the words the machine that makes proteins to a chain of beads with the word protein. A second arrow, with a question mark, goes from the protein back to the machine.")
def opening(c):
    page(c, FULL, 2.2)
    panel(c, 0.9, 1.75, 4.7, 3.85, EDGE, 0.88, 1.4)
    lines(c, 2.8, 3.02, ("the machine that", "makes proteins"))
    chain(c, 9.3, 2.8, 2.9, n=11, r=0.17, high=0.25)
    words(c, 10.75, 2.05, "a protein", colour=PROTEIN)
    for sign, t, ink in ((1, "makes", "ink"), (-1, "is it made of this too?", GREY)):
        mid, a, b = 7.0, 2.35, 1.5
        pts = [(mid - sign * a * math.cos(math.pi * k / 40), 2.8 + sign * (0.55 + b * math.sin(math.pi * k / 40))) for k in range(41)]
        pts = pts[3:-3]
        c.path(pts[:-1], color=ink, width=1.6, dash="solid" if sign > 0 else "dashed")
        c.arrow(pts[-2], pts[-1], color=ink, width=1.6)
        words(c, mid, 2.8 + (1.55 if sign > 0 else -1.2), t, colour=ink)
    words(c, mid, 2.8, "and who made the first one?")
    _ = tint
