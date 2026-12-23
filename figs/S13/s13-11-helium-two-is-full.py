"""S13, Chapter 11, fig:fam-helium-two-is-full. Two outer electrons in two atoms: helium is full, beryllium is not."""

from _s13 import page, shells
from _s13_11 import card, core

from chb.figlib import FULL, figure

THREE = (("helium", 2, (2,), "the first shell is full"), ("beryllium", 4, (2, 2), "two of eight places"), ("neon", 10, (2, 8), "the second shell is full"))
PRICE = {"helium": card("He").price, "neon": card("Ne").price}


@figure("s13-11-helium-two-is-full", size=(FULL, 2.0), kind="particles",
        alt="Three shell pictures. Helium has one ring with 2 electrons: the first shell is full. Beryllium has rings with 2 and 2: two of eight places. Neon has rings with 2 and 8: the second shell is full.")
def two(c):
    page(c, FULL, 2.0)
    for k, (name, z, counts, words) in enumerate(THREE):
        x, y = 2.4 + 4.5 * k, 3.3
        shells(c, x, y, counts, first=0.65, step=0.55, r=0.1)
        core(c, x, y, z, 0.32)
        c.text((x, 1.5), name, pos="center")
        c.text((x, 1.0), words, pos="center", size="footnotesize", color="mutedtext")
