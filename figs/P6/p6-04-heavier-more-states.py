"""P6, Chapter 4, fig:mon-heavier. Two atoms in the same box, one with four times the mass."""

from _p6_04 import ENERGY, FULL, SMALL, WAY, disc, ladder_in_box, page, words

from chb.figlib import figure


@figure("p6-04-heavier-more-states", size=(FULL, 2.8), kind="drawing",
        alt="Two boxes of the same width with the levels of one direction. Left a light atom: four levels lie below the "
            "line kT. Right an atom with four times the mass: the levels lie four times closer, and eight of them lie "
            "below the same line.")
def f(c):
    page(c, FULL, 2.8)
    y0, step = 0.8, 0.255
    kt = 16.6 * step
    c.segment((1.2, y0 + kt), (12.6, y0 + kt), color=ENERGY, width=1.2, dash="dashed")
    words(c, 12.75, y0 + kt, "$kT$", pos="right", color=ENERGY)
    for x, k, n, s, r in ((1.6, 1, 4, "mass $m$", 0.13), (7.9, 4, 8, "mass $4m$", 0.26)):
        assert ladder_in_box(c, x, y0, 4.2, 5.0, step / k, below=kt, color=WAY) == n
        disc(c, x + 1.1, 6.45, r=r)
        words(c, x + 1.6, 6.45, s, pos="right")
        words(c, x + 2.1, 0.35, f"{n} levels below $kT$", size=SMALL, color=WAY)
