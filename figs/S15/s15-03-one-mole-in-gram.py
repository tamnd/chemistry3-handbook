"""S15, Chapter 3, fig:tbl-one-mole-in-gram. One mole of atoms of H, C and O on a scale in grams."""

from _s15 import page
from _s15_03 import WALL, pyramid, weigh

from chb.figlib import FULL, figure


@figure("s15-03-one-mole-in-gram", size=(FULL, 1.85), kind="drawing",
        alt="Three scales, each with a pile of equal balls on its pan. The scale with one mole of hydrogen atoms shows 1.008 g, the one with one mole of carbon atoms 12.01 g, the one with one mole of oxygen atoms 16.00 g.")
def f(c):
    page(c, FULL, 1.85)
    for x, s in ((2.3, "H"), (6.73, "C"), (11.16, "O")):
        top = weigh(c, x, 0.65, f"{WALL[s]:.3f} g" if s == "H" else f"{WALL[s]:.2f} g", f"one mole of {s} atoms", w=3.0)
        pyramid(c, x, top, s, r=0.19 if s == "H" else 0.25)
    c.text((0.1, 4.4), "real scales, ten balls for one mole", pos="right", gap=0, color="mutedtext")
