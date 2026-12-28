"""T3, Chapter 6, fig:nrj-look-here-first. One kilogram that leaves a box, and four arrows of energy."""

from _t3 import ENERGY, MASS, WATER, arrow, box, dotted_box, page, square, words
from _t3_06 import key
from chb.figlib import FULL, figure


@figure("t3-06-look-here-first", size=(FULL, 2.3), kind="drawing",
        alt="A chain of four boxes with a dotted line around them: warm, stir, part, dry. Into each one leads a red or blue wavy "
            "arrow from above. From the left comes the mixture, and to the right one kilogram of dry product leaves.")
def views(c):
    page(c, FULL, 2.3)
    for x, t, k in ((3.35, "warm", ENERGY), (5.75, "stir", WATER), (8.15, "part", ENERGY), (10.55, "dry", ENERGY)):
        box(c, x, 2.3, 1.7, 1.1, [t], strong=True)
        arrow(c, [(x, 4.75), (x, 2.88)], "energy", colour=k, width=1.5)
        words(c, x, 5.05, "MJ?", colour=k)
    for x in (4.2, 6.6, 9.0):
        arrow(c, [(x + 0.03, 2.3), (x + 0.67, 2.3)])
    dotted_box(c, 2.2, 1.45, 11.7, 3.15)
    arrow(c, [(1.1, 2.3), (2.47, 2.3)])
    words(c, 0.95, 3.2, "mixture", colour=MASS)
    arrow(c, [(11.4, 2.3), (12.35, 2.3)])
    square(c, 12.45, 2.05, 0.5, MASS)
    words(c, 12.7, 1.55, "1 kg", colour=MASS)
    words(c, 12.7, 1.1, "dry", colour=MASS)
    key(c, 4.6, 0.55, "heat")
