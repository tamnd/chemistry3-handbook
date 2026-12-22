"""P1, Chapter 3, fig:lim-grams-are-not-the-recipe. One gram of hydrogen against one gram of oxygen, in molecules."""

from _p1_03 import molar

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"

RATIO = molar("O2") / molar("H2")           # molecules of hydrogen for each molecule of oxygen, at equal mass
assert round(RATIO, 1) == 15.9 and round(1 / molar("H2"), 3) == 0.496 and round(1 / molar("O2"), 5) == 0.03125

ALT = ("Two boxes. The left one, 1 g of hydrogen, has 16 molecules and is 0.496 mol. The right one, 1 g of oxygen, has "
       "one molecule and is 0.031 mol.")


@figure("p1-03-grams-are-not-the-recipe", size=(FULL, 2.0), panels=2, alt=ALT, kind="particles")
def grams(a, b):
    for c, s, n, amount in ((a, "H2", 16, "0.496"), (b, "O2", 1, "0.031")):
        box = ch.box(c, 0, 0, 10, 5.4)
        ch.fill(c, box, {s: n}, r=0.42, seed=5)
        c.caption = f"1 g of ${ch.tex(s)}$: {amount} mol"
