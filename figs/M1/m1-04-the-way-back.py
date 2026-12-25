"""M1, Chapter 4, fig:stg-the-way-back. One molecule of water opens one link in the middle of a chain."""

from _m1_04 import TWO, WARM, WATER, page, squares, words

from chb.figlib import BACK, FULL, MARK, figure

N, CUT, STEP = 24, 13, 0.48


@figure("m1-04-the-way-back", size=(FULL, 1.95), kind="particles",
        alt="Top: a chain of 24 units, and one molecule of water comes to a link in its middle. Bottom: there are two chains with 13 and 11 units, and at the cut one of them has an acid end and the other "
            "one an alcohol end.")
def back(c):
    page(c, FULL, 1.95)
    x0 = 0.95
    squares(c, x0, 3.3, N, step=STEP)
    cut = x0 + CUT * STEP
    c.circle((cut, 3.3), 0.36, fill=WARM, color=TWO, width=1.0, layer=BACK)
    words(c, cut, 4.6, r"H$_2$O", WATER)
    c.arrow((cut, 4.32), (cut, 3.72), color=WATER, width=1.2, layer=MARK)
    c.arrow((cut, 2.8), (cut, 2.0), color="muted")
    left = squares(c, x0 - 0.65, 1.25, CUT, step=STEP)
    squares(c, x0 + CUT * STEP + 0.65, 1.25, N - CUT, step=STEP)
    words(c, left, 0.5, "COOH")
    words(c, cut + 0.65, 0.5, "HO")
    words(c, 0.95, 4.6, "24 units, one chain", pos="right")
    words(c, 3.0, 0.5, "13 units")
    words(c, 11.0, 0.5, "11 units")
