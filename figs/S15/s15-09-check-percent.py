"""S15, Chapter 9, fig:mlr-check-percent. Three cups of sugar water with the masses that went into them."""

from _s15 import page
from _s15_09 import tumbler, words

from chb.figlib import FULL, figure

CUPS = [("A", 10, 90), ("B", 20, 80), ("C", 20, 200)]


@figure("s15-09-check-percent", size=(FULL, 2.0), kind="drawing",
        alt="Three cups. " + " ".join(f"Cup {n}: {s} g of sugar and {w} g of water." for n, s, w in CUPS))
def f(c):
    page(c, FULL, 2.0)
    for (name, sugar, water), x in zip(CUPS, (2.3, 6.67, 11.05), strict=True):
        tumbler(c, x, 1.55, 2.5, 2.8, 0.82 * (sugar + water) / 220)
        words(c, x, 4.65, name)
        words(c, x, 1.05, [f"{sugar} g of sugar", f"{water} g of water"])
