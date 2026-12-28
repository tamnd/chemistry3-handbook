"""B3, Chapter 10, fig:swi-three-views. The switch for the eye, as a molecule and on paper. The share is the one of ten repressors in 1 fL with a constant of 1 nmol/L."""

from _b3 import page
from _b3_01 import glass, panel, words
from _b3_10 import BRAKE, GREY, LIGHT, ONE, dna, place, repressor, tint
from chb.figlib import FULL, figure


@figure("b3-10-three-views-switch", size=(FULL, 2.5), aspect="auto", kind="three-views",
        alt="Three panels. For the eye: a clear glass without milk sugar and a yellow one with it. The molecule: a protein of two chains with two heads on DNA. On paper: a bar that is dark for 94 percent, the time when the place is taken, and light for 6 percent, when it is free.")
def three_views(c):
    page(c, FULL, 2.5)
    for a, b, title in ((0.1, 4.2, "for the eye"), (4.4, 8.4, "the molecule"), (8.6, 13.4, "on paper")):
        panel(c, a, 0.15, b, 6.2, GREY, 0.96)
        words(c, (a + b) / 2, 5.8, title)
    glass(c, 1.2, 2.0, 1.25, 2.4)
    glass(c, 3.1, 2.0, 1.25, 2.4, fill="#FACC15")
    words(c, 1.2, 1.55, "without")
    words(c, 3.1, 1.55, "with")
    words(c, 2.15, 0.9, "milk sugar")
    dna(c, 4.7, 2.1, 3.4)
    place(c, 6.4, 2.1, 1.5, BRAKE)
    repressor(c, 6.4, 2.25, 1.35)
    words(c, 6.4, 0.9, "it sits on its place")
    free = 1 / (1 + 10 * ONE)
    x, w = 8.95, 4.1
    c.polygon([(x, 3.0), (x + w * (1 - free), 3.0), (x + w * (1 - free), 3.9), (x, 3.9)], fill=tint(BRAKE, 0.45), color="#4B5563", width=0.8)
    c.polygon([(x + w * (1 - free), 3.0), (x + w, 3.0), (x + w, 3.9), (x + w * (1 - free), 3.9)], fill=LIGHT, color="#4B5563", width=0.8)
    words(c, x + w * (1 - free) / 2, 3.45, f"taken, {100 * (1 - free):.0f} percent")
    c.arrow((x + w * (1 - free / 2), 2.3), (x + w * (1 - free / 2), 2.95), color=GREY, width=0.8)
    words(c, x + w, 2.0, f"free, {100 * free:.0f} percent", "left")
    words(c, x + w / 2, 0.9, "a share of the time")
