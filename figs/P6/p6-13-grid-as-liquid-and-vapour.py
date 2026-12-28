"""P6, Chapter 13, fig:nei-liquid-vapour. One large sheet, read as a liquid and as a vapour."""

from _p6_13 import BACK, DARK, FULL, GREY, MANY, SMALL, big, large, page, rect, words
from chb.figlib import figure


@figure("p6-13-grid-as-liquid-and-vapour", size=(FULL, 2.75), kind="drawing",
        alt="The same grid of 100 times 100 squares twice. Left the dark squares are full places, blue, and most are full. Right "
            "the light squares of the left picture are full places, drawn brown, and they are single ones and small drops in a wide empty space.")
def f(c):
    page(c, FULL, 2.75)
    a, rows = 5.0, large(2.0)
    big(c, 1.0, 1.25, a, rows)
    x = 7.45
    rect(c, x, 1.25, x + a, 1.25 + a, color=None, fill=DARK, k=0.85, layer=BACK)
    big(c, x, 1.25, a, rows, turn=True, color=MANY)
    words(c, 1.0 + a / 2, 6.6, "as a liquid")
    words(c, x + a / 2, 6.6, "as a vapour")
    for x0, first, one, second in ((1.0, DARK, "dark: full", None), (x, MANY, "brown: full", DARK)):
        rect(c, x0 + 0.1, 0.4, x0 + 0.4, 0.7, color=GREY, width=0.5)
        c.path([(x0 + 0.1, 0.4), (x0 + 0.4, 0.4), (x0 + 0.4, 0.7), (x0 + 0.1, 0.7)], closed=True, color=GREY, width=0.5, fill=first)
        words(c, x0 + 0.55, 0.55, one, pos="right", size=SMALL)
        rect(c, x0 + 2.6, 0.4, x0 + 2.9, 0.7, color=GREY, width=0.5, fill=second, k=0.85)
        words(c, x0 + 3.05, 0.55, "light: empty" if second is None else "pale: empty", pos="right", size=SMALL)
