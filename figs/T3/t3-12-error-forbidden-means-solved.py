"""T3, Chapter 12, fig:gwr-error-forbidden-means-solved. The model of Section 12.1: the use is zero from year 40 on, and the store needs 22 years more to fall to a tenth."""

from _t3 import BACK, GONE, GREY, page, says, tint, words
from _t3_03 import Paper
from _t3_12 import leaky

from chb.figlib import FULL, figure


@figure("t3-12-error-forbidden-means-solved", size=(FULL, 3.0), kind="graph",
        alt="Two curves over 80 years. The use is flat at 100 and falls to zero in year 40. The store is at 571 in year 40 and at "
            "56 in year 62. The time between is marked as 22 years.")
def views(c):
    page(c, FULL, 3.0)
    use, store, _ = leaky(80)
    f = Paper(c, (1.5, 9.4), (1.65, 6.6), (0, 80), (0, 1000))
    f.bottom([0, 20, 40, 62, 80], "years")
    f.left([0, 250, 500, 750, 1000], "amount in tonnes, invented", grid=True)
    a, b = f.at(40, 0), f.at(62, 0)
    c.polygon([a, b, (b[0], 6.6), (a[0], 6.6)], fill=tint(GONE, 0.9), color=None, layer=BACK)
    c.path([f.at(*p) for p in enumerate(store)], color=GONE, width=2.2)
    c.path([f.at(*p) for p in enumerate(use)], color=GREY, width=2, dash="dashed")
    assert round(store[40]) == 571 and round(store[62]) == 56 and store[61] > 57.1 > store[62]
    for t in (40, 62):
        c.circle(f.at(t, store[t]), 0.09, fill=GONE, color=GONE)
    words(c, *f.at(51, 900), "22 years", colour=GONE)
    words(c, 9.6, f.at(0, 640)[1], ["the store: 571 in", "year 40, and 56", "in year 62"], pos="right", colour=GONE)
    words(c, 9.6, f.at(0, 230)[1], ["the use: zero", "from year 40 on"], pos="right", colour=GREY)
    says(c, 13.2, 0.35, "computed with our round numbers")
