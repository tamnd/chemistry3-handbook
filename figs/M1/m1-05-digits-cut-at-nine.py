"""M1, Chapter 5, fig:flr-digits-cut-at-nine. Sixty random digits with a cut after each 9."""

from _m1_05 import ONE, TWO, cut, cut_row, page, sheet

from chb.figlib import FULL, figure


@figure("m1-05-digits-cut-at-nine", size=(FULL, 1.75), kind="drawing",
        alt="Two rows of thirty random digits each. A line stands after each 9. Above each finished chain is its length: 8, 17, 7, 2, 4, 1 and 2 units in the order of the digits. The digits after the last 9 are not yet a complete chain.")
def cuts(c):
    page(c, FULL, 1.75)
    ds = sheet()[:60]
    lengths, _ = cut(ds)
    assert lengths[:7] == [8, 17, 7, 2, 4, 1, 2]
    cut_row(c, 0.55, 3.0, ds, 30, 0.41, 2.0, ONE, TWO)
