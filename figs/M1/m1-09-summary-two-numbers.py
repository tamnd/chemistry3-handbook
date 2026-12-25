"""M1, Chapter 9, fig:cop-summary-two-numbers. The chapter in one picture: two numbers tell the first chains, the drift and the order."""

from _m1_09 import GREY, MODEL, ONE, beads, curve, drift, frame, page, tint, words
from chb.figlib import FULL, figure


@figure("m1-09-summary-two-numbers", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="On the left stand the two ratios. Three arrows lead to three small pictures: the square diagram for the first chains, the falling curve for the drift, and three beads chains for the order.")
def summary_two_numbers(c):
    page(c, FULL, 2.9)
    c.rounded_rect(0.3, 2.6, 2.9, 5.0, 0.15, fill=tint(ONE, 0.88), color=ONE, width=1.3)
    words(c, 1.6, 4.25, "$r_1$ and $r_2$")
    words(c, 1.6, 3.35, "two ratios")
    for y in (6.0, 3.8, 1.6):
        c.arrow((3.1, 3.8 + 0.2 * (y - 3.8)), (4.8, y), color="ink", width=1.2)
    g = frame(c, (5.1, 5.1, 6.9, 6.9))
    c.segment(g(0, 0), g(1, 1), color=GREY, width=0.9, dash="dashed")
    curve(c, g, *MODEL, width=1.6)
    g = frame(c, (5.1, 2.9, 6.9, 4.7))
    c.path([g(r[0], r[2]) for r in drift(0.5, *MODEL, [k / 60 for k in range(60)])], color=ONE, width=1.6)
    for k, text in enumerate(("ababababa", "aabbabaab", "aaaabbbbb")):
        beads(c, 5.15, 2.2 - 0.6 * k, text, step=0.215, r=0.08)
    for y, a, b in ((6.2, "the first chains", "above or below the diagonal"), (4.0, "the drift", "the last chains are not like the first"), (1.8, "the order", "the product of the ratios, from 0 up")):
        words(c, 7.4, y, a, pos="right", colour=ONE)
        words(c, 7.4, y - 0.5, b, pos="right")
