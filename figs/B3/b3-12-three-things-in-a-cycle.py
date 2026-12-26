"""B3, Chapter 12, fig:pcr-three-things. The three moves of one cycle."""

from _b3 import GREY
from _b3_01 import panel, words
from _b3_12 import LONG_ONE, OLD, TO_LEFT, TO_RIGHT, page, rungs, way
from chb.figlib import FULL, figure

A, B = 0.45, 3.95


@figure("b3-12-three-things-in-a-cycle", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Three panels. Apart: two strands without pairs between them. Find: a red primer sits on the lower strand and points to the right, a blue one sits on the upper strand and points to the left. Copy: from each primer a new strand grows along the old one, and there are two double strands.")
def three_things(c):
    page(c, FULL, 2.5)
    for k, (title, below) in enumerate((("1. apart", "the pairs are open"), ("2. find", "two primers sit down"), ("3. copy", "one double strand is two"))):
        d = 4.55 * k
        panel(c, d + 0.1, 0.1, d + 4.3, 6.2, GREY, 0.96)
        words(c, d + 2.2, 5.8, title)
        words(c, d + 2.2, 0.5, below, colour="mutedtext")
        way(c, d + A, d + B, 4.6, OLD)
        way(c, d + B, d + A, 1.6, OLD, under=True)
        c.text((d + A, 4.75), r"$5^\prime$", pos="above", gap=1)
        c.text((d + B, 4.8), r"$3^\prime$", pos="above", gap=1)
        c.text((d + A, 1.4), r"$3^\prime$", pos="below", gap=1)
        c.text((d + B, 1.45), r"$5^\prime$", pos="below", gap=1)
        if k:
            end = 0.9 if k == 1 else None
            left, right = d + A + 0.5, d + B - 0.5
            rungs(c, right - 0.75 if end else d + A, right, 4.26, 4.55)
            rungs(c, left, left + 0.75 if end else d + B, 1.66, 1.95)
            if not end:
                way(c, right, d + A, 4.2, LONG_ONE, under=True)
                way(c, left, d + B, 2.0, LONG_ONE)
            way(c, right, right - 0.8, 4.2, TO_LEFT, under=True)
            way(c, left, left + 0.8, 2.0, TO_RIGHT)
        if k == 0:
            c.arrow((2.2, 3.3), (2.2, 4.2), color=GREY, width=0.9)
            c.arrow((2.2, 2.9), (2.2, 2.0), color=GREY, width=0.9)
