"""P5, Chapter 9, fig:cfl-summary-map. From the structure to the colour."""

from _p5_09 import CAROTENE, FULL, GREEN_A, GREY, JUMP, figure, page
from _p5_ideas import box, link

H = 3.0


@figure("p5-09-summary-map", size=(FULL, H), kind="drawing",
        alt="A map of ideas. A row of double bonds, a lone pair, and an ion with a metal lead to the size of the jump and to the strength of the jump. The size gives the place of the band, and the strength gives its area. Both make the spectrum. The spectrum gives the colour, and this arrow goes one way only. Below, films, drops and crystals lead to the colour directly, without a band.")
def draw(c):
    page(c, FULL, H)
    a = box(c, 1.85, 4.6, 3.0, 1.75, ["a row of bonds,", "a lone pair,", "a metal ion"], GREY)
    b = box(c, 6.15, 6.1, 2.7, 1.05, ["size of the", "jump"], JUMP)
    d = box(c, 6.15, 3.55, 2.7, 1.05, ["swing of the", "charge"], JUMP)
    e = box(c, 10.9, 6.1, 3.4, 1.05, ["place of the band"], CAROTENE)
    f = box(c, 10.9, 3.95, 3.4, 1.05, ["area of the band"], CAROTENE)
    g = box(c, 10.9, 1.25, 3.4, 1.3, ["the light that is left:", "the colour"], GREEN_A, strong=True)
    h = box(c, 3.6, 1.25, 4.6, 1.05, ["films, small drops, grains"], GREY)
    link(c, a, b, "levels", 1)
    link(c, a, d, "signs", -1)
    link(c, b, e, "photon", 1)
    link(c, d, f, "strength", 1)
    link(c, e, f)
    link(c, f, g, "one way only", 1)
    link(c, h, g, "waves add up or cancel", 1)
