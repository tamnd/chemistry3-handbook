"""F2, Chapter 12, fig:nbk-raw. The display, the line in the book, and the sum on the other side."""

from _f2_12 import INK, OK, SALT, display, hand, page, said, title

from chb.figlib import FULL, figure

HIGH = 4.0
NET = round(SALT[0] - SALT[1], 1)
assert NET == 9.6


@figure("f2-12-raw-and-worked-out", size=(FULL, HIGH / 2.54), kind="drawing",
        alt="Two displays, 3.0 g and 12.6 g. An arrow goes from each to a line on the left page of an open book: dish, empty, 3.0 g; dish and salt 12.6 g. On the right page stands the sum: "
            "salt, 12.6 minus 3.0 is 9.6 g.")
def raw_and_worked_out(c):
    c.view(0, 13.46, 0, HIGH)
    display(c, 1.35, 2.45, "3.0 g")
    display(c, 1.35, 0.95, "12.6 g")
    left = page(c, 3.7, 0.1, 8.5, HIGH - 0.05, step=0.5, first=0.4)
    page(c, 8.5, 0.1, 13.3, HIGH - 0.05, step=0.5, first=0.4)
    title(c, 6.1, left(0), "raw")
    title(c, 10.9, left(0), "worked out")
    hand(c, 4.0, left(2), "dish, empty  3.0 g")
    hand(c, 4.0, left(5), "dish + salt  12.6 g")
    hand(c, 8.8, left(5), f"salt  12.6 - 3.0 = {NET} g")
    for y, i in ((2.45, 2), (0.95, 5)):
        c.arrow((2.65, y), (3.85, left(i)), color=OK, width=1.3)
    c.arrow((7.5, left(5)), (8.65, left(5)), color=INK, width=1.1)
    said(c, 6.1, left(6), "never touched again", pos="center", color="mutedtext")
    said(c, 10.9, left(6), "can be done again", pos="center", color="mutedtext")
