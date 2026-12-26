"""T1, Chapter 10, Section 1. The still picture of the moving figure tim-flows-by-hand: two flows for each half of an hour."""

from _t1_10 import FULL, IN, OUT, WATER, between, dot, figure, page, plot, poly, words

H = 3.5
INS, OUTS, START = (8, 5), (3, 3), 300
MID = START + 30 * (INS[0] - OUTS[0])
END = MID + 30 * (INS[1] - OUTS[1])
assert (MID, END) == (450, 510)


@figure("t1-10-flows-by-hand", size=(FULL, H), kind="graph",
        alt="Two graphs over one axis of time from 0 to 60 minutes. Above: the inflow is 8 litres a minute in the first half hour and 5 in the second one. The outflow is 3 all the time. Below: the content rises from 300 to 450 litres and then more slowly to 510 litres. The inflow falls, and the content still rises.")
def way(c):
    page(c, FULL, H)
    top = plot(c, (1.4, 5.2, 9.6, 7.75), (0, 60), (0, 10), (), (0, 5, 10), "", "Flow, L/min")
    low = plot(c, (1.4, 1.05, 9.6, 3.9), (0, 60), (0, 600), (0, 30, 60), (0, 300, 600), "Time, min", "Content, L")
    for k in (0, 1):
        between(c, top, lambda t, k=k: INS[k], lambda t, k=k: OUTS[k], 30 * k, 30 * k + 30, WATER, 0.75)
    poly(c, top, [(0, 8), (30, 8), (30, 5), (60, 5)], IN)
    poly(c, top, [(0, 3), (60, 3)], OUT, dash="dashed")
    poly(c, low, [(0, START), (30, MID), (60, END)], WATER)
    for t, v in ((0, START), (30, MID), (60, END)):
        dot(c, low(t, v), WATER)
    c.segment(low(30, 0), top(30, 10), color="muted", width=0.6, dash="dashed")
    words(c, 9.9, top(0, 5)[1], "in: 8, then 5", pos="right", colour=IN)
    words(c, 9.9, top(0, 3)[1], "out: 3, then 3", pos="right", colour=OUT)
    words(c, low(30, 0)[0] - 0.15, low(0, 520)[1], "450 L", pos="left", colour=WATER)
    words(c, 9.9, low(0, END)[1], "510 L", pos="right", colour=WATER)
    words(c, low(3, 0)[0], low(0, 240)[1], "300 L", pos="right", colour=WATER)
