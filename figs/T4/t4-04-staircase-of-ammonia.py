"""T4, Chapter 4, Section 6. Temperature and ammonia through three beds, with the line of equilibrium and the line of the best temperature."""

from _t4_04 import BAR, FAR, FAST, FULL, RIGHT, beds, best, figure, mark, page, plot, poly, rests, words

H = 3.3


@figure("t4-04-staircase-of-ammonia", size=(FULL, H), kind="graph",
        alt="A graph of the ammonia in percent against the temperature from 380 to 640 degrees Celsius. The line of equilibrium at 200 bar falls to the right, and the line of the best temperature runs beside it, about 40 kelvin cooler. The way of the gas is a zigzag: bed 1 from 400 degrees and 3 percent to 523 and 10.7, cooling to 430, bed 2 to 487 and 14.6, cooling to 410, bed 3 to 460 and 18.2 percent.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.2, 1.2, 10.6, 7.3), (380, 640), (0, 25), (400, 450, 500, 550, 600), (0, 5, 10, 15, 20, 25), "temperature, °C", "ammonia, percent", grid=True)
    ys = [4.9 + 0.35 * k for k in range(58)]
    poly(c, at, [(rests(y, BAR), y) for y in ys], FAR, width=2.0)
    poly(c, at, [(best(rests(y, BAR)), y) for y in ys if best(rests(y, BAR)) < 600], RIGHT, width=1.6, dash="dashed")
    way_ = beds()
    for k, (t0, y0, t1, y1) in enumerate(way_):
        poly(c, at, [(t0, y0), (t1, y1)], FAST, width=2.4)
        if k < 2:
            poly(c, at, [(t1, y1), (way_[k + 1][0], y1)], "#1864AB", width=1.4, dash="dotted")
        for p in ((t0, y0), (t1, y1)):
            mark(c, *at(*p), FAST)
    words(c, *at(471, 5.6), "bed 1", pos="right", colour=FAST)
    words(c, *at(462, 11.6), "bed 2", pos="right", colour=FAST)
    words(c, *at(428, 17.4), "bed 3", pos="left", colour=FAST)
    words(c, 9.0, 6.6, ["line of", "equilibrium"], pos="right", colour=FAR)
    c.segment((8.9, 6.4), at(446, 23.9), color=FAR, width=0.6)
    words(c, 9.0, 5.2, ["line of the best", "temperature"], pos="right", colour=RIGHT)
    c.segment((8.9, 5.2), at(471, 14.4), color=RIGHT, width=0.6)
    words(c, *at(436, 9.7), "cooling", pos="right", colour="#1864AB")
    words(c, 13.3, 7.85, "model at 200 bar", pos="left", colour="mutedtext")
