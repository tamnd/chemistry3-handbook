"""T2, Chapter 10, fig:abx-slice-of-a-tower. The balance of the substance in a thin slice of a packed tower."""

from _t2 import BACK, GREY, MARK, WATER, flux, page, words
from _t2_10 import LINE, heap, random, rect, shell

from chb.figlib import FULL, figure


@figure("t2-10-slice-of-a-tower", size=(FULL, 3.2), kind="drawing",
        alt="A tower with one thin slice drawn out large. Gas comes into the slice from below with a little more of the substance "
            "than it takes along above. The difference goes through the two films into the water.")
def views(c):
    page(c, FULL, 3.2)
    rng = random.Random(8)
    shell(c, 0.8, 1.0, 2.9, 7.2)
    heap(c, rng, 0.85, 1.3, 2.85, 6.9, r=0.3)
    rect(c, 0.6, 3.9, 3.1, 4.4, colour=LINE, fill=None, width=1.8, layer=MARK)
    c.segment((3.1, 4.4), (4.9, 5.9), color=LINE, width=0.7)
    c.segment((3.1, 3.9), (4.9, 2.5), color=LINE, width=0.7)
    rect(c, 4.9, 2.5, 8.2, 5.9, colour=None, fill=GREY, k=0.94, width=0, layer=BACK)
    rect(c, 4.9, 2.5, 11.0, 5.9, colour=LINE, width=1.8, layer=MARK)
    rect(c, 8.2, 2.5, 8.8, 5.9, colour=None, fill=GREY, k=0.82, width=0, layer=BACK)
    rect(c, 8.8, 2.5, 9.4, 5.9, colour=None, fill=WATER, k=0.86, width=0, layer=BACK)
    rect(c, 9.4, 2.5, 11.0, 5.9, colour=None, fill=WATER, k=0.68, width=0, layer=BACK)
    c.segment((8.8, 2.5), (8.8, 5.9), color=WATER, width=1.4)
    c.arrow((6.2, 1.2), (6.2, 3.2), color=GREY, width=2.6)
    c.arrow((6.2, 5.2), (6.2, 7.2), color=GREY, width=1.7)
    flux(c, (7.1, 4.2), (10.3, 4.2), "molecules", width=1.5)
    c.text((6.45, 1.55), r"$y + \mathrm{d}y$", pos="right", gap=3, color=GREY)
    c.text((6.45, 6.75), r"$y$", pos="right", gap=3, color=GREY)
    c.arrow((10.4, 7.2), (10.4, 6.05), color=WATER, width=1.7)
    c.arrow((10.4, 2.35), (10.4, 1.2), color=WATER, width=1.7)
    c.arrow((11.35, 2.5), (11.35, 5.9), color="ink", width=0.8, both=True)
    c.text((11.4, 4.2), r"$\mathrm{d}z$", pos="right", gap=4)
    words(c, 5.95, 4.2, "gas", colour=GREY)
    words(c, 10.2, 5.4, "water", colour=WATER)
    words(c, 8.8, 1.9, "two films")
