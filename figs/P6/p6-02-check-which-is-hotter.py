"""P6, Chapter 2, fig:bol-check-hotter. Two samples whose bars fall by 0.3 and by 0.6 for each step."""

from _p6_02 import FULL, bars, page, shares, words

from chb.figlib import figure


@figure("p6-02-check-which-is-hotter", size=(FULL, 2.4), kind="graph",
        alt="Bars for five levels in two samples. In A they are 0.70, 0.21, 0.06, 0.02 and 0.01. In B they are "
            "0.43, 0.26, 0.16, 0.09 and 0.06.")
def f(c):
    page(c, FULL, 2.4)
    for x, share, s in ((1.0, 0.3, "A"), (7.8, 0.6, "B")):
        p = shares(range(5), share)
        bars(c, x, 1.3, p, 5.4, width=0.75, gap=0.18, names="01234", tops=[f"{v:.2f}" for v in p])
        words(c, x + 4.0, 4.9, s)
    words(c, 6.7, 0.4, "level")
