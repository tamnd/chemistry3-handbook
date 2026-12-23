"""P4, Chapter 6, fig:nev-small-and-busy. One loaf on the shelf, and a hundred in an hour that go over it."""

from _p4_06 import FORMED, FULL, HIDDEN, USED, WOOD, loaf, page, tint

from chb.figlib import figure

assert 3600 / 100 == 36


@figure("p4-06-small-and-busy", size=(FULL, 1.75), kind="drawing",
        alt="In the middle a shelf with a single loaf. From the left a broad arrow with four loaves leads to it: 100 come in an hour. To the right "
            "a broad arrow with four loaves leads away: 100 go in an hour. Below the shelf: stock 1, stay 36 seconds.")
def busy(c):
    page(c, FULL, 1.75)
    c.path([(5.4, 1.35), (8.05, 1.35), (8.05, 1.55), (5.4, 1.55)], closed=True, width=0.8, color=WOOD, fill=tint(WOOD, 0.5))
    loaf(c, 6.73, 1.57, 0.62)
    for x0, col in ((0.3, USED), (8.6, FORMED)):
        c.path([(x0, 1.5), (x0 + 3.7, 1.5), (x0 + 3.7, 1.15), (x0 + 4.55, 2.05), (x0 + 3.7, 2.95), (x0 + 3.7, 2.6), (x0, 2.6)], closed=True,
               color=col, width=0.8, fill=tint(col, 0.88))
        for k in range(4):
            loaf(c, x0 + 0.55 + 0.9 * k, 1.85, 0.35)
    c.text((2.3, 3.5), "100 come in an hour", pos="center", color=USED)
    c.text((10.9, 3.5), "100 go in an hour", pos="center", color=FORMED)
    c.text((6.73, 3.5), "one is there", pos="center", color=HIDDEN)
    c.text((6.73, 0.72), "each stays for 36 s", pos="center", color=HIDDEN)
