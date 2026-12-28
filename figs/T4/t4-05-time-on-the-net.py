"""T4, Chapter 5: the yield against the time at the net"""

import math

from _t4_05 import arrow, BACK, curve, figure, FULL, GONE, mark, page, plot, rect, RIGHT, says, tint, words, WRONG

H = 2.7


@figure("t4-05-time-on-the-net", size=(FULL, H), kind="graph", aspect="auto",
        alt="The share of ammonia that leaves the net as nitrogen monoxide against the time at the net from 0 to 4 milliseconds. The curve goes up steeply, has its top of 95 percent at 0.9 milliseconds and then falls slowly to 83 percent.")
def f(c):
    page(c, FULL, H)
    def got(t):
        return 100 * 5 / 4.95 * (math.exp(-0.05 * t) - math.exp(-5 * t))


    assert round(got(math.log(100) / 4.95), 1) == 95.5 and round(math.log(100) / 4.95, 2) == 0.93
    at = plot(c, (1.4, 1.7, 12.6, 5.85), (0, 4), (0, 100), (0, 1, 2, 3, 4), (0, 25, 50, 75, 100), "time at the net in milliseconds", "NO that comes out, percent of the ammonia")
    rect(c, *at(0, 0), *at(0.45, 100), colour=None, width=0, fill=tint(WRONG, 0.88), layer=BACK)
    rect(c, *at(0.45, 0), *at(1.6, 100), colour=None, width=0, fill=tint(RIGHT, 0.86), layer=BACK)
    rect(c, *at(1.6, 0), *at(4, 100), colour=None, width=0, fill=tint(GONE, 0.88), layer=BACK)
    curve(c, at, got, 0, 4, RIGHT, 2.2, n=200)
    mark(c, *at(0.93, got(0.93)))
    words(c, *at(0.60, 38), ["too fast:", "ammonia slips", "through"], pos="right", colour=WRONG)
    arrow(c, [at(0.58, 38), at(0.3, 38)], colour=WRONG)
    words(c, *at(0.95, 78), "the top")
    words(c, *at(2.8, 60), ["too slow:", "NO becomes nitrogen"], colour=GONE)
    says(c, 13.3, 0.3, "model with two speeds that we chose")
