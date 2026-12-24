"""P6, Chapter 4, fig:mon-error. Speed is not the count: helium and xenon in one box."""

from _p6_04 import ENERGY, FULL, GREY, MASS, SMALL, WAY, arrow, disc, ladder_in_box, page, words

from chb.figlib import figure


@figure("p6-04-error-heavier-is-lazier", size=(FULL, 3.0), kind="drawing",
        alt="Left, under the word wrong: a small atom of helium with a long arrow and a large atom of xenon with a short arrow, "
            "and the claim that fast means more entropy, crossed out. Right, the count: in the same box helium has two levels "
            "below kT and xenon has twelve.")
def f(c):
    page(c, FULL, 3.0)
    words(c, 2.6, 7.2, "the wrong idea", color=ENERGY)
    disc(c, 0.9, 5.7, r=0.14)
    arrow(c, (1.15, 5.7), (4.6, 5.7), width=1.6)
    words(c, 0.75, 6.15, "helium: fast", pos="right", size=SMALL)
    disc(c, 0.9, 4.2, r=0.32)
    arrow(c, (1.3, 4.2), (1.9, 4.2), width=1.6)
    words(c, 0.75, 4.85, "xenon: slow", pos="right", size=SMALL)
    words(c, 2.6, 2.6, "faster, so more entropy?")
    c.segment((0.5, 2.35), (4.7, 2.85), color=ENERGY, width=1.6)
    c.segment((5.5, 0.4), (5.5, 7.4), color=GREY, width=0.5)
    words(c, 9.4, 7.2, "the count", color=WAY)
    y0, kt = 0.95, 4.0
    step = kt / 2.12**2
    c.segment((6.2, y0 + kt), (12.5, y0 + kt), color=ENERGY, width=1.2, dash="dashed")
    words(c, 12.6, y0 + kt, "$kT$", pos="right", color=ENERGY)
    for x, name, heavier, n in ((6.5, "helium", 1, 2), (9.7, "xenon", MASS["Xe"] / MASS["He"], 12)):
        assert ladder_in_box(c, x, y0, 2.5, 5.0, step / heavier, below=kt, color=WAY) == n
        words(c, x + 1.25, 6.4, name)
        words(c, x + 1.25, 0.5, f"{n} levels below $kT$", size=SMALL, color=WAY)
