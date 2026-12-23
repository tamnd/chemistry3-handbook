"""O1, Chapter 13, fig:oxy-check-boiling. Five molecules of nearly one mass, for the check question."""

from _o1_13 import mass, page, shape, words

from chb.figlib import FULL, figure

FIVE = ("butan-1-ol", "butan-2-ol", "2-methylpropan-2-ol", "ethoxyethane", "pentane")
assert max(map(mass, FIVE)) - min(map(mass, FIVE)) < 2.1
H = 1.2


@figure("o1-13-check-order-boiling", size=(FULL, H), aspect="auto", kind="structure",
        alt="Five skeletal formulas with their names: butan-1-ol, butan-2-ol, 2-methylpropan-2-ol, ethoxyethane and pentane.")
def five(c):
    page(c, FULL, H)
    for k, n in enumerate(FIVE):
        x = 1.4 + 2.67 * k
        shape(c, n, x, 1.9)
        words(c, x, 0.4, n)
