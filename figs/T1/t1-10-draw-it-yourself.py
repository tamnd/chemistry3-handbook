"""T1, Chapter 10, Section 1. The flows of a tank for half an hour. The axes below are empty, for the reader."""

from _t1_10 import FULL, GREY, IN, OUT, WATER, dot, figure, page, plot, poly, words

H = 3.5
OUTS = ((0, 10, 4), (10, 20, 12), (20, 30, 8))
LEVELS = [30]
for a, b, q in OUTS:
    LEVELS.append(LEVELS[-1] + (8 - q) * (b - a))
assert LEVELS == [30, 70, 30, 30]             # the answer in the solutions


@figure("t1-10-draw-it-yourself", size=(FULL, H), kind="graph",
        alt="Two graphs over one axis of time from 0 to 30 minutes. Above: the inflow is 8 litres a minute all the time. The outflow is 4 for the first ten minutes, 12 for the next ten and 8 for the last ten. Below: empty axes for the content, with one dot at 30 litres at the start.")
def way(c):
    page(c, FULL, H)
    top = plot(c, (1.3, 5.2, 10.4, 7.75), (0, 30), (0, 14), (), (0, 4, 8, 12), "", "Flow, L/min")
    low = plot(c, (1.3, 1.05, 10.4, 3.9), (0, 30), (0, 80), (0, 10, 20, 30), (0, 20, 40, 60, 80), "Time, min", "Content, L", grid=True)
    poly(c, top, [(0, 8), (30, 8)], IN)
    pts = [p for a, b, q in OUTS for p in ((a, q), (b, q))]
    poly(c, top, pts, OUT, dash="dashed")
    words(c, top(4, 0)[0], top(0, 9.6)[1], "in", colour=IN)
    words(c, top(4, 0)[0], top(0, 2.4)[1], "out", colour=OUT)
    dot(c, low(0, 30), WATER, 0.11)
    words(c, 10.8, low(0, 40)[1], ["yours", "to draw"], pos="right", colour=GREY)
