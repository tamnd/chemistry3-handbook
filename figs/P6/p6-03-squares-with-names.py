"""P6, Chapter 3, fig:prt-squares. All states of two molecules at fixed places as a table."""

from _p6_03 import FACTOR, FULL, GREY, SMALL, levels, page, rect, words

from chb.figlib import figure


@figure("p6-03-squares-with-names", size=(FULL, 3.0), kind="drawing",
        alt="A table with two columns for molecule A, down and up, and two rows for molecule B. The fields have the "
            "factors 1 times 1, a times 1, 1 times a and a times a. On the right the sum of the four, one plus two "
            "a plus a squared, which is the square of one plus a.")
def f(c):
    page(c, FULL, 3.0)
    x0, y0, w, h = 2.6, 0.7, 2.5, 2.3
    names = {(0, 0): "$1\\times1$", (1, 0): "$a\\times1$", (0, 1): "$1\\times a$", (1, 1): "$a\\times a$"}
    for (i, j), s in names.items():
        x, y = x0 + w * i, y0 + h * j
        rect(c, x, y, x + w, y + h, color=FACTOR, fill=FACTOR, k=0.80 + 0.06 * (i + j), width=0.9)
        for n, up in ((0, i), (1, j)):
            levels(c, x + 0.35 + 1.0 * n, x + 1.15 + 1.0 * n, y + 0.95, 0.65, (0, 1), (1 - up, up), r=0.11)
            words(c, x + 0.75 + 1.0 * n, y + 2.05, "AB"[n], color=GREY, size=SMALL)
        words(c, x + w / 2, y + 0.42, s, color=FACTOR)
    for i, s in enumerate(("A down", "A up")):
        words(c, x0 + w * (i + 0.5), y0 + 2 * h + 0.35, s)
        words(c, x0 - 0.25, y0 + h * (i + 0.5), s.replace("A", "B"), pos="left")
    words(c, 8.3, 4.2, "all four together:", pos="right")
    words(c, 8.3, 3.4, "$1 + a + a + a^2$", pos="right", color=FACTOR)
    words(c, 8.3, 2.6, "$= (1 + a)\\times(1 + a)$", pos="right", color=FACTOR)
    words(c, 8.3, 1.8, "$= q\\times q$", pos="right", color=FACTOR)
