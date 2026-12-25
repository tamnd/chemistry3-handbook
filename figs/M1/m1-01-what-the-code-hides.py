"""M1, Chapter 1, fig:btl-what-the-code-hides. A lid and a rope, both with a 5."""

from _m1_01 import GREY, ONE, PP, bracketed, cap, coil_of_rope, lines, page, panel, triangle, words

from chb.figlib import FULL, figure


@figure("m1-01-what-the-code-hides", size=(FULL, 2.5), kind="map",
        alt="Left a lid and right a rope, each with a triangle and the number 5. The upper box says what both share: the repeat unit of polypropylene. The lower box says what the number does not tell: how long the chains are, what is mixed in, how it was shaped.")
def hides(c):
    page(c, FULL, 2.5)
    cap(c, 1.75, 3.6, 1.9, colour="#C8553D")
    triangle(c, 1.75, 2.35, 0.55, "5")
    coil_of_rope(c, 11.7, 4.1)
    triangle(c, 11.7, 2.35, 0.55, "5")
    panel(c, 3.6, 3.0, 9.86, 6.1, colour=ONE, k=0.92)
    words(c, 6.73, 5.75, "the number tells", ONE)
    bracketed(c, PP, 6.73, 4.35, bond=0.7, pad=0.28)
    panel(c, 3.6, 0.2, 9.86, 2.8, colour=GREY, k=0.92, dash="dashed")
    words(c, 6.73, 2.4, "the number does not tell", GREY)
    lines(c, 6.73, 1.15, ["how long the chains are", "what is mixed in", "how the thing was shaped"])
