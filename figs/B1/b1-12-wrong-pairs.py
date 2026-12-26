"""B1, Chapter 12, fig:dna-wrong-pairs. Two large bases, two small ones, and A with C in the frame of a right pair."""

from _b1 import DNA, cross, page
from _b1_12 import BAD, GREY, SECOND, frame, heading, mark, plate, say
from chb.figlib import FULL, figure

H, S = 2.55, 0.33


@figure("b1-12-wrong-pairs", size=(FULL, H), kind="drawing",
        alt="Three pairs of flat plates, each with two upright dashed lines for the width of a right pair. Left, A and G: both are large, and the end of G stands far outside the frame. Middle, C and T: both are small, both sit at their lines, and a wide gap is between them. Right, A and C: they fill the frame, but at the top two full marks meet and below them two open marks, and a red cross stands at each place.")
def f(c):
    page(c, FULL, H)
    half = 5.37 * S
    for x, a, b, words, more in ((2.1, "A", "G", "too wide", "large + large"), (7.0, "C", "T", "out of reach", "small + small"), (11.3, "A", "C", "wrong edges", "large + small")):
        y = 3.7
        push = 0.95 if a + b == "AG" else 0.0
        one = plate(c, a, frame((x, y), S), DNA)
        two = plate(c, b, frame((x + push, y), S, True), SECOND, 0.7)
        for u in (-1, 1):
            c.segment((x + u * half, 2.1), (x + u * half, 5.0), color=GREY, width=0.8, dash="dashed")
        for q in (one[0]["C1'"], two[0]["C1'"]):
            c.circle(q, 0.07, color=None, fill="ink")
        if a + b == "AC":
            for m, n in (("N6", "N4"), ("N1", "N3")):
                p = (one[1][m] + two[1][n]) / 2
                cross(c, p[0], p[1] + (0.42 if m == "N6" else -0.42), 0.13)
        heading(c, x, 5.75, more)
        say(c, x, 1.55, words, BAD)
    mark(c, (3.6, 0.6), "give", GREY)
    say(c, 3.85, 0.6, "gives H", GREY, "right")
    mark(c, (5.9, 0.6), "take", GREY)
    say(c, 6.15, 0.6, "takes H", GREY, "right")
    c.segment((8.2, 0.35), (8.2, 0.85), color=GREY, width=0.8, dash="dashed")
    say(c, 8.4, 0.6, "place of a sugar", GREY, "right")
