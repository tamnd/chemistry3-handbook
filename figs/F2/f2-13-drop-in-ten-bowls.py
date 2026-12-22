"""F2, Chapter 13, fig:was-ten-bowls. One drop of colour, ten bowls, a tenth carried on each time."""

from _f2_01 import bend
from _f2_13 import STEEL, WATER, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
RED = "#C0204A"
SHARE = ["1", "0.1", "0.01", "0.001"]


@figure("f2-13-drop-in-ten-bowls", size=(FULL, 2.0), kind="drawing",
        alt="Ten bowls in a row, joined by arrows. A red drop falls into the first. The first bowl is strongly red, the second pale, the third hardly coloured, and the others look like "
            "water. Under the first four stand the shares of the colour that came in, 1, 0.1, 0.01 and 0.001; under the last one stands ten to the power of minus nine.")
def bowls(c):
    c.view(0, 13.4, 0, 4.45)
    w = 1.3
    for i in range(10):
        x, y = 0.8 + w * i, 1.35
        k = (0.25, 0.78, 0.95, 0.985)[i] if i < 4 else None
        c.path([(x - 0.5, y + 0.55), (x - 0.42, y + 0.2), (x - 0.22, y), (x + 0.22, y), (x + 0.42, y + 0.2), (x + 0.5, y + 0.55)], closed=True, fill=tint(RED, k) if k else tint(WATER, 0.9), color=None)
        c.path([(x - 0.58, y + 0.8), (x - 0.42, y + 0.2), (x - 0.22, y), (x + 0.22, y), (x + 0.42, y + 0.2), (x + 0.58, y + 0.8)], width=1.1)
        if i < 9:
            bend(c, (x + 0.18, y + 0.95), (x + w - 0.18, y + 0.95), 0.32, STEEL, 0.9)
        words(c, x, 0.95, str(i + 1))
        if i < 4:
            words(c, x, 0.42, SHARE[i])
    words(c, 0.8 + w * 6.5, 0.42, r"$\ldots$")
    words(c, 0.8 + w * 9, 0.42, r"$10^{-9}$")
    c.path([(0.8, 3.75), (0.68, 3.45), (0.72, 3.32), (0.8, 3.28), (0.88, 3.32), (0.92, 3.45)], closed=True, fill=RED, color=None)
    c.arrow((0.8, 3.15), (0.8, 2.45), color=RED, width=1.0)
    words(c, 7.1, 3.55, "20 g go on, into 180 g of fresh water, each time", color=STEEL)
