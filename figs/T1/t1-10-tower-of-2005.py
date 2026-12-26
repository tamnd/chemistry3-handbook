"""T1, Chapter 10, Section 1. The height of the liquid in the tower on 23 March 2005: our sum, the report, and the gauge."""

from _t1_10 import FULL, GREY, PALE, WATER, dot, figure, page, plot, poly, rect, words

H = 3.5
RISE = 20000 * 0.158987 / 24 / (3.14159265 / 4 * 3.81 ** 2)               # metres in an hour
START = 9 + 51 / 60
REPORT = ((11 + 16 / 60, 20.4), (11 + 50 / 60, 29.9), (12.7, 42.7), (13 + 4 / 60, 48.2))
GAUGE = ((START, 2.7), (11 + 16 / 60, 2.6), (11 + 50 / 60, 2.6), (12.7, 2.4), (13 + 4 / 60, 2.4))
TOP = 52
assert abs(RISE - 11.6) < 0.05 and abs(4.1 + RISE * 188 / 60 - 40.5) < 0.1


@figure("t1-10-tower-of-2005", size=(FULL, H), kind="graph",
        alt="A graph of the height of the liquid in metres against the time of day from 9:30 to 13:15. A straight line, our sum, goes from 4.1 metres at 9:51 to 40 metres at 12:59. Four points of the report: 20.4 metres at 11:16 on the line, then 29.9 at 11:50, 42.7 at 12:42 and 48.2 at 13:04, all above the line. A flat row of five points near 2.5 metres is what the gauge showed. Beside the graph stands the tower to the same scale, 52 metres high and nearly full.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.2, 1.1, 9.9, 7.8), (9.5, 13.25), (0, 55), (10, 11, 12, 13), (0, 10, 20, 30, 40, 50), "Time of day", "Height, m", grid=True, tick=lambda h: f"{h}:00")
    poly(c, at, [(START, 4.1), (12 + 59 / 60, 4.1 + RISE * 188 / 60)], WATER)
    for u, v in REPORT:
        dot(c, at(u, v), WATER, 0.12)
    for u, v in GAUGE:
        dot(c, at(u, v), GREY, 0.1, "white")
    words(c, at(11.05, 0)[0], at(0, 14)[1], "our sum", pos="right", colour=WATER)
    words(c, at(11.45, 0)[0], at(0, 38)[1], "the report", colour=WATER)
    words(c, at(12.2, 0)[0], at(0, 6)[1], "the gauge", colour=GREY)
    x0, x1 = 11.25, 11.7                                                   # the tower: 52 m high, drawn wider than it is
    rect(c, x0, at(0, 0)[1], x1, at(0, 48.2)[1], colour=None, fill=PALE)
    rect(c, x0, at(0, 0)[1], x1, at(0, TOP)[1], width=1.2)
    c.segment((x0, at(0, 48.2)[1]), (x1, at(0, 48.2)[1]), color=WATER, width=1.2)
    rect(c, x0 - 0.1, at(0, 0)[1], x1 + 0.1, at(0, 2.7)[1], colour=GREY, width=1.6)
    words(c, 11.95, at(0, 48.2)[1], "at 13:04", pos="right", colour=WATER)
    words(c, 11.95, at(0, 27)[1], ["the", "tower"], pos="right")
    words(c, 11.95, at(0, 3)[1], ["here the", "gauge sees"], pos="right", colour=GREY)
