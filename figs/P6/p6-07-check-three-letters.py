"""P6, Chapter 7, fig:keq-three-letters. Three kinds of cards and nine empty corners."""

from _p6_07 import FULL, GREY, KIND, SMALL, arrow, page, pair, rect, words

from chb.figlib import figure


@figure("p6-07-check-three-letters", size=(FULL, 2.3), kind="drawing",
        alt="Left: three piles of 100 cards, AA, BB and CC. Right: a square with three columns A, B, C for the left half and three rows A, B, "
            "C for the right half. The nine fields are empty.")
def f(c):
    page(c, FULL, 2.3)
    for i, s in enumerate("ABC"):
        y = 4.55 - 1.5 * i
        for k in range(4):
            pair(c, 1.5 + 0.06 * k, y - 0.1 + 0.08 * k, s + s, a=0.62, blank=k < 3)
        words(c, 2.75, y, "100 cards", pos="right")
    arrow(c, (5.3, 3.0), (6.4, 3.0))
    words(c, 5.85, 3.35, "cut, shuffle, glue", size=SMALL, color=GREY)
    x0, y0, a = 8.5, 0.75, 1.3
    for i, s in enumerate("ABC"):
        for j in range(3):
            rect(c, x0 + a * i, y0 + a * j, x0 + a * (i + 1), y0 + a * (j + 1), width=0.9)
        words(c, x0 + a * (i + 0.5), y0 + 3 * a + 0.28, s, color=KIND[s])
        words(c, x0 - 0.28, y0 + a * (2.5 - i), s, color=KIND[s])
    words(c, x0 + 1.5 * a, y0 + 3 * a + 0.75, "left half", size=SMALL, color=GREY)
    words(c, x0 + 1.5 * a, 0.35, "upright: right half", size=SMALL, color=GREY)
