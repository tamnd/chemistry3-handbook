"""M1, Chapter 5, fig:flr-lab-digits-sheet. The sheet of the paper lab: 1000 random digits in 20 rows."""

from _m1_05 import GREY, cut, digit_row, page, sheet, words

from chb.figlib import FULL, figure


@figure("m1-05-lab-digits-sheet", size=(FULL, 3.6), kind="drawing",
        alt="A sheet with 1000 random digits in 20 rows of 50 digits each. The rows have numbers from 1 to 20 at the left side. The first row begins 3 4 6 0 3 3 6 9.")
def digits(c):
    page(c, FULL, 3.6)
    ds = sheet()
    lengths, left = cut(ds)
    assert (len(ds), len(lengths), sum(lengths), left, max(lengths)) == (1000, 96, 988, 12, 47)
    for r in range(20):
        y = 8.75 - 0.436 * r
        words(c, 0.45, y, str(r + 1), GREY)
        digit_row(c, 1.1, y, ds[50 * r:50 * r + 50], 0.2385)
