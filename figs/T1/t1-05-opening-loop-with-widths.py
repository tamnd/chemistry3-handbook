"""T1, Chapter 5, the opening. The ammonia loop with bands in true width."""

from _t1 import page, words
from _t1_05 import GONE, MASS, NH3, ROUND, S, block, pipe

from chb.figlib import FULL, figure

H, PER = 3.3, 230
Y = 2.9                                        # the middle of stream 2


@figure("t1-05-opening-loop-with-widths", size=(FULL, H), kind="drawing",
        alt="The gas of an ammonia plant as bands, each as wide as its flow. From the left a thin band of 100 mol of fresh gas comes in and joins a wide band. Together, 490 mol, they enter the reactor. 445 mol leave it. A thin band of 45 mol of ammonia leaves downwards. Of the 400 mol that are left, a hair-thin band of 10 mol leaves to the right, and a band of 390 mol turns up, runs back over the top and joins the fresh gas again.")
def way(c):
    page(c, FULL, H)
    t = {n: S.total(n) for n in S}
    wide = {n: v / PER for n, v in t.items()}
    low = Y - wide[2] / 2
    feed, back = low + wide[1] / 2, low + wide[1] + wide[7] / 2
    x_mix, x_split, top = 2.55, 11.6, 7.2
    pipe(c, [(0.3, feed), (3.4, feed)], t[1], PER)
    pipe(c, [(3.4, Y), (4.4, Y)], t[2], PER)
    pipe(c, [(6.0, Y), (7.4, Y)], t[3], PER)
    five = Y + wide[4] / 2
    pipe(c, [(9.0, five), (10.4, five)], t[5], PER)
    pipe(c, [(8.2, Y - 0.6), (8.2, 0.75)], t[4], PER, NH3, 0.45)
    top5 = five + wide[5] / 2
    pipe(c, [(10.4, top5 - wide[7] / 2), (x_split, top5 - wide[7] / 2), (x_split, top), (x_mix, top), (x_mix, back), (3.4, back)], t[7], PER, ROUND, 0.6)
    pipe(c, [(10.4, top5 - wide[7] - wide[6] / 2), (13.1, top5 - wide[7] - wide[6] / 2)], t[6], PER, GONE, 0.2)
    block(c, 5.2, Y, "reactor", 1.6, 2.6)
    block(c, 8.2, Y, ["ammonia", "is taken", "out"], 1.6, 2.6)
    words(c, 1.0, feed + 0.62, ["fresh gas", "100 mol"], colour=MASS, line=0.36)
    words(c, 3.9, Y, "490", colour="ink")
    words(c, 6.7, Y, "445", colour="ink")
    words(c, 9.7, five, "400", colour="ink")
    words(c, 7.1, top, "goes round again: 390 mol", colour="ink")
    c.arrow((4.9, top), (3.9, top), color=ROUND, width=2.0)
    c.arrow((10.4, top), (9.4, top), color=ROUND, width=2.0)
    words(c, 8.2, 0.4, "ammonia, 45 mol", colour=NH3)
    words(c, 12.25, five - wide[5] / 2 - 0.5, ["leaves the", "plant: 10 mol"], colour=GONE, line=0.36)
