"""P6, Chapter 1, fig:thr-peak-in-logarithm. The logarithm of the ways for one square, against the share of marks."""

from _p6_01 import FACTOR, FULL, GREY, MANY, WAY, ln_ways, log, page, pl, shares_sum, words

from chb.figlib import figure


@figure("p6-01-peak-in-logarithm", size=(FULL, 2.7), kind="graph",
        alt="Round hills over the share of marks from 0 to 1. The curve for 10 squares has its top at 0.55, for "
            "100 squares at 0.67, for 1000 squares at 0.69, and the dashed limit has its top at 0.693.")
def f(c):
    page(c, FULL, 2.7)
    f = pl.Frame(c, (0, 1), (0, 0.8), box=(1.3, 1.3, 9.7, 6.0))
    f.axes("", "", xticks=(0, 0.25, 0.5, 0.75, 1), xticklabels=["0", "0.25", "0.5", "0.75", "1"],
           yticks=(0, 0.2, 0.4, 0.6, 0.8), over=0.2)
    c.label((1.3, 6.45), r"(\ln W)/N", pos="right")
    words(c, 5.5, 0.35, "share of marks")
    for n, col in ((10, WAY), (100, MANY), (1000, GREY)):
        ks = range(0, n + 1, 1 if n < 200 else 10)
        ys = [ln_ways(k, n - k) / n for k in ks]
        c.path([f(k / n, y) for k, y in zip(ks, ys)], color=col, width=1.3)
        if n == 10:
            for k, y in zip(ks, ys):
                c.point(f(k / n, y), color=col, r=1.9)
    f.curve(lambda x: shares_sum((x, 1 - x)), 0, 1, color=FACTOR, dash="dashed", width=1.3, n=300)
    tops = [ln_ways(n // 2, n // 2) / n for n in (10, 100, 1000)]
    assert [round(t, 2) for t in tops] == [0.55, 0.67, 0.69] and round(log(2), 3) == 0.693
    for y, s, col, dash in ((5.3, "the limit", FACTOR, "dashed"), (4.7, "1000 squares", GREY, "solid"), (4.1, "100 squares", MANY, "solid"),
                            (3.5, "10 squares", WAY, "solid")):
        c.segment((10.1, y), (10.8, y), color=col, width=1.5, dash=dash)
        words(c, 10.9, y, s, pos="right", color=col)
