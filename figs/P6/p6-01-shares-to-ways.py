"""P6, Chapter 1, fig:thr-shares-to-ways. The logarithm of the number of ways for each thing, counted and from the shares."""

from _p6_01 import FACTOR, FULL, MANY, ln_ways, log, page, pl, shares_sum, words

from chb.figlib import figure


@figure("p6-01-shares-to-ways", size=(FULL, 2.5), kind="graph",
        alt="Four points for 10, 100, 1000 and a million things at 0.94, 1.21, 1.27 and 1.28. They rise to a "
            "dashed line at 1.280, the sum over the shares 40, 30, 20 and 10 percent.")
def f(c):
    page(c, FULL, 2.5)
    p = (0.4, 0.3, 0.2, 0.1)
    h = shares_sum(p)
    size = (10, 100, 1000, 10**6)
    each = [ln_ways(*(round(n * x) for x in p)) / n for n in size]
    assert round(h, 3) == 1.280 and [round(e, 3) for e in each] == [0.944, 1.213, 1.270, 1.280]
    f = pl.Frame(c, (0.5, 6.5), (0.8, 1.4), box=(1.3, 1.3, 11.6, 5.3))
    f.axes("", "", xticks=(1, 2, 3, 4, 5, 6), xticklabels=["10", "100", "1000", "10^4", "10^5", "10^6"],
           yticks=(0.8, 1.0, 1.2, 1.4), yticklabels=["0.8", "1.0", "1.2", "1.4"], over=0.2)
    c.label((1.3, 5.75), r"\ln W\text{ for each thing}", pos="right")
    words(c, 6.45, 0.35, "number of things")
    c.segment(f(0.5, h), f(6.5, h), color=FACTOR, width=1.3, dash="dashed")
    words(c, *(f(0.6, h) + (0, 0.1)), "from the shares: 1.280", pos="above right", color=FACTOR)
    for n, e in zip(size, each):
        c.point(f(log(n) / log(10), e), color=MANY, r=2.5)
    for n, e, s in zip(size, each, ("0.944", "1.213", "1.270", "1.280")):
        words(c, *(f(log(n) / log(10), e) + (0.05, -0.1)), s, pos="below right", color=MANY)
    words(c, *f(2.2, 0.91), "points: the count", pos="right", color=MANY)
