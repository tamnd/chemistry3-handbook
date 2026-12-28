"""B3, Chapter 11, fig:gtl-three-views. A cut for the eye, as a molecule and on paper. The stripes are the six pieces of lambda after the cut at GAATTC, from data/B3/places-in-lambda."""

import math

from _b3 import page, tint
from _b3_01 import helix, panel, words
from _b3_11 import DNA, GREY, SEAM, block, knife, rows
from chb.figlib import FULL, figure

PLACES = sorted(int(r["first_letter"]) for r in rows("places-in-lambda/extract/places") if r["word"] == "GAATTC")
EDGES = [0, *PLACES, 48502]
PIECES = sorted((b - a for a, b in zip(EDGES, EDGES[1:], strict=False)), reverse=True)


@figure("b3-11-three-views-scissors", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Three panels. For the eye: a pale gel with five stripes in one lane, the longest piece at the top; one stripe is broader, for two pieces are nearly equally long. The molecule: a green protein of two equal halves that holds a blue double strand from both sides. On paper: the number 1 over 4096, and above it a long row of small squares with one red one.")
def three_views(c):
    page(c, FULL, 2.6)
    for a, b, title in ((0.1, 4.0, "for the eye"), (4.2, 8.9, "the molecule"), (9.1, 13.4, "on paper")):
        panel(c, a, 0.15, b, 6.45, GREY, 0.96)
        words(c, (a + b) / 2, 6.05, title)
    block(c, 0.7, 3.4, 1.5, 5.6, tint("#64748B", 0.82), "#94A3B8")
    block(c, 1.6, 2.5, 5.2, 5.35, "white", "#94A3B8")
    for size in PIECES:
        v = 1.8 + 3.0 * (math.log(size) - math.log(3000)) / (math.log(25000) - math.log(3000))
        block(c, 1.6, 2.5, v - 0.055, v + 0.055, tint(DNA, 0.15), None)
    words(c, 2.05, 0.85, "stripes in a gel")
    knife(c, 6.55, 3.55, 1.35)
    helix(c, 4.5, 3.55, 4.1, high=0.3, width=2.0)
    words(c, 6.55, 0.85, "it holds the thread")
    n, s = 12, 0.31
    for j in range(8):
        for k in range(n):
            hot = (j, k) == (3, 7)
            block(c, 9.4 + s * k, 9.4 + s * k + 0.24, 2.9 + s * j, 2.9 + s * j + 0.24, SEAM if hot else tint(DNA, 0.8), None)
    words(c, 11.25, 2.2, "one place in")
    words(c, 11.25, 1.7, "$4^6 = 4096$")
    words(c, 11.25, 0.85, "a number")
