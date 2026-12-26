"""M1, Chapter 5, fig:flr-check-count-from-digits. Forty digits for a check question."""

from _m1_05 import cut, digit_row, page, sheet

from chb.figlib import FULL, figure

W = FULL * 0.95


@figure("m1-05-check-count-from-digits", size=(W, 0.65), kind="drawing",
        alt="One row of forty random digits: 7838207163 7398701484 4194654528 6944859016.")
def row(c):
    page(c, W, 0.65)
    ds = sheet(134, 40)
    assert cut(ds) == ([13, 10, 9, 5], 3)
    digit_row(c, 0.55, 0.82, ds, 0.293)
