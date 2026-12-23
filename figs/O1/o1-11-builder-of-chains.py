"""O1, Chapter 11, fig:cjg-builder. From ethyne to a longer chain, one side after the other: the still picture of the builder."""

from _o1_11 import FAR, NEAR, centred, page, way, words

from chb.figlib import FULL, figure

H = 2.3


@figure("o1-11-builder-of-chains", size=(FULL, H), aspect="auto", kind="structure",
        alt="Ethyne, an arrow with bromoethane to but-1-yne, a second arrow with bromoethane to hex-3-yne. Below it, two arrows to "
            "(Z)-hex-3-ene and to (E)-hex-3-ene.")
def builder(c):
    page(c, FULL, H)
    y, low = 4.75, 1.45
    for x, name, text in ((1.2, "ethyne", "ethyne"), (5.75, "but-1-yne", "but-1-yne"), (11.2, "hex-3-yne", "hex-3-yne")):
        centred(c, name, x, y)
        words(c, x, y - 0.95, text, "mutedtext")
    way(c, 2.2, y, 2.1, "$\\mathrm{NH_2^-}$, then", "bromoethane", NEAR)
    way(c, 7.25, y, 2.1, "$\\mathrm{NH_2^-}$, then", "bromoethane", FAR)
    c.path([(10.2, y - 1.25), (6.6, low + 0.35)], color="ink", width=0.8, arrow="->")
    c.path([(11.2, y - 1.25), (11.2, low + 0.75)], color="ink", width=0.8, arrow="->")
    centred(c, "3z-hex-3-ene", 5.1, low)
    centred(c, "3e-hex-3-ene", 11.2, low)
    words(c, 5.1, 0.45, "(Z)-hex-3-ene", "mutedtext")
    words(c, 11.2, 0.45, "(E)-hex-3-ene", "mutedtext")
