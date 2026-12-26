"""T2, Chapter 1, fig:stw-history-graham-fick. Two vessels with their years: a gas behind a porous plug, and salt that climbs a tube to pure water."""

from _t2 import GREY, MOLECULES, STILL, SUGAR, WATER, flux, hatch, words
from _t2_01 import BACK, page, rect

from chb.figlib import FULL, figure


@figure("t2-01-history-graham-fick", size=(FULL, 2.8), kind="drawing",
        alt="On the left a tube with gas that stands in water and is closed above by a porous plug, with the name Graham and the "
            "years from 1828. On the right a tube that stands on salt and opens into a vessel of pure water, with a straight profile, "
            "with the name Fick and the year 1855.")
def views(c):
    page(c, FULL, 2.8)
    words(c, 3.3, 6.7, "Thomas Graham, from 1828")
    words(c, 10.0, 6.7, "Adolf Fick, 1855")
    # Graham
    rect(c, 1.4, 0.9, 4.6, 2.3, colour=GREY, fill=WATER, k=0.8, width=0, layer=BACK)
    c.path([(1.4, 2.75), (1.4, 0.9), (4.6, 0.9), (4.6, 2.75)], color=GREY, width=1.4)
    rect(c, 2.5, 1.35, 3.5, 5.2, colour=GREY, fill=MOLECULES, k=0.86, width=1.3)
    rect(c, 2.52, 1.35, 3.48, 2.75, colour=None, fill=WATER, k=0.8, width=0)
    hatch(c, 2.5, 5.2, 3.5, 5.6)
    flux(c, (2.8, 5.65), (2.8, 6.35), "molecules")
    flux(c, (3.2, 6.35), (3.2, 5.65), "molecules", colour=WATER)
    words(c, 3.7, 5.4, "porous plug", pos="right", colour=STILL)
    words(c, 3.7, 4.1, "gas", pos="right", colour=MOLECULES)
    words(c, 4.75, 1.6, "water", pos="right", colour=WATER)
    # Fick
    x = 8.3
    rect(c, x - 0.9, 0.9, x + 2.1, 1.7, colour=SUGAR, fill=SUGAR, k=0.7, width=1.2)
    words(c, x + 0.6, 1.3, "salt")
    rect(c, x, 1.7, x + 1.2, 4.7, colour=GREY, fill=WATER, k=0.85, width=1.3)
    c.path([(x, 4.7), (x - 0.9, 4.7), (x - 0.9, 6.0)], color=GREY, width=1.4)
    c.path([(x + 1.2, 4.7), (x + 2.1, 4.7), (x + 2.1, 6.0)], color=GREY, width=1.4)
    rect(c, x - 0.88, 4.7, x + 2.08, 5.8, colour=None, fill=WATER, k=0.93, width=0, layer=BACK)
    words(c, x + 0.6, 5.3, "pure water", colour=WATER)
    flux(c, (x + 0.6, 1.95), (x + 0.6, 4.45), "molecules")
    f0 = (11.1, 1.7)
    c.segment(f0, (11.1, 4.7), color="ink", width=0.8)
    c.segment(f0, (12.9, 1.7), color="ink", width=0.8)
    c.segment((12.6, 1.7), (11.1, 4.7), color=SUGAR, width=1.9)
    words(c, 12.0, 1.3, ["how much salt"], colour=SUGAR)
    words(c, 12.35, 3.9, ["a straight", "fall"], colour=SUGAR)
    words(c, 13.2, 0.3, "schematic, not to scale", pos="left", colour="mutedtext")
