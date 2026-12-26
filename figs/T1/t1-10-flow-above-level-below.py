"""T1, Chapter 10, Section 1. The inflow is turned down evenly, the pump takes 6 L/min. The content rises until the two cross."""

from _t1_10 import FULL, GREY, IN, OUT, WATER, between, curve, dot, figure, page, plot, poly, words

H = 3.55


def content(t):
    return 20 + 6 * t - 0.3 * t * t


assert [round(content(t), 1) for t in (5, 10, 15, 20)] == [42.5, 50, 42.5, 20]


@figure("t1-10-flow-above-level-below", size=(FULL, H), kind="graph",
        alt="Two graphs over one axis of time from 0 to 20 minutes. Above: the inflow falls evenly from 12 litres a minute to zero, the outflow stays at 6, and they cross at 10 minutes. The area between them is shaded. Below: the content rises from 20 litres to its top of 50 litres at 10 minutes and falls back to 20 litres. At 5 and at 15 minutes it is 42.5 litres.")
def way(c):
    page(c, FULL, H)
    X = (1.3, 10.2)
    top = plot(c, (X[0], 5.35, X[1], 7.9), (0, 20), (0, 12), (), (0, 6, 12), "", "Flow, L/min")
    low = plot(c, (X[0], 1.05, X[1], 3.95), (0, 20), (0, 60), (0, 5, 10, 15, 20), (0, 20, 40, 60), "Time, min", "Content, L")
    between(c, top, lambda t: 12 - 0.6 * t, lambda t: 6, 0, 10, WATER, 0.7)
    between(c, top, lambda t: 6, lambda t: 12 - 0.6 * t, 10, 20, OUT, 0.8)
    poly(c, top, [(0, 12), (20, 0)], IN)
    poly(c, top, [(0, 6), (20, 6)], OUT, dash="dashed")
    curve(c, low, content, 0, 20, WATER)
    for t in (5, 10, 15, 20):
        c.segment(low(t, 0), top(t, 12 - 0.6 * t), color="muted", width=0.6, dash="dashed")
        dot(c, low(t, content(t)), WATER)
    words(c, 10.5, top(0, 6)[1], "the pump takes", pos="right", colour=OUT)
    words(c, 10.5, top(0, 0.3)[1], "the tap brings", pos="right", colour=IN)
    words(c, top(2.6, 0)[0], top(0, 7.7)[1], "stored: 30 L", colour=WATER)
    words(c, top(17, 0)[0], top(0, 4.2)[1], "lost: 30 L", colour=OUT)
    words(c, low(9.8, 0)[0], low(0, 55.5)[1], "50 L", pos="left", colour=WATER)
    words(c, 10.5, low(0, 42)[1], ["the highest level is", "where the flows cross"], pos="right", colour=GREY)
