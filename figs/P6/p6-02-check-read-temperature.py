"""P6, Chapter 2, fig:bol-check-read. Five shares of a ladder with a step of 200 K, computed for 250 K."""

from _p6_02 import FULL, bars, exp, page, shares, words

from chb.figlib import figure


@figure("p6-02-check-read-temperature", size=(FULL, 2.3), kind="graph",
        alt="Five bars for the levels 0 to 4 with the shares 0.55, 0.25, 0.11, 0.05 and 0.02.")
def f(c):
    page(c, FULL, 2.3)
    p = shares(range(60), exp(-200 / 250))[:5]
    assert [round(v, 3) for v in p] == [0.551, 0.247, 0.111, 0.050, 0.022]
    bars(c, 3.6, 1.3, p, 6.6, width=0.95, gap=0.3, names="01234", tops=["0.55", "0.25", "0.111", "0.050", "0.022"])
    words(c, 6.6, 0.4, "level")
    words(c, 0.3, 4.9, "share", pos="right")
