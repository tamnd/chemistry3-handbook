"""E3, Chapter 11, fig:hur-milk-line. The two rules of the dairies, two lines of equal treatment and a band for Coxiella."""

from _e3_11 import BACK, COMPUTED, FULL, GREY, INK, PALE, SUGAR, dot, figure, graph, lines, math, page, tint, words


@figure("e3-11-milk-on-the-line", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Time in seconds on a scale with powers of ten against the temperature from 60 to 76 degrees. One point is 30 minutes at 63 "
            "degrees, the other one 15 seconds at 72 degrees. A solid line through the first point passes 72 degrees at 93 seconds. A "
            "dashed line goes through both points. Far under both points is a band that falls from two or three minutes to a few seconds.")
def milk(c):
    page(c, FULL, 3.0)
    f = graph(c, (60, 76), (0, 4), (1.6, 1.3, 9.9, 6.6), [60, 64, 68, 72, 76], [0, 1, 2, 3, 4], "temperature in °C", "time in seconds", yl=["1", "10", "100", "1000", r"$10^4$"])
    top = math.log10(1800)
    f.trace([60, 76], [top + 3 / 7, top - 13 / 7], COMPUTED, 1.8)
    z = 9 / math.log10(120)
    f.trace([60, 76], [top + 3 / z, top - 13 / z], INK, 1.6, "dashed")
    ts = [60 + 0.25 * k for k in range(65)]
    one = [math.log10(5 * 7.0) + (65 - t) / 6.4 for t in ts]
    two = [math.log10(5 * 7.6) + (65 - t) / 9.9 for t in ts]
    up, low = [max(0, max(p)) for p in zip(one, two, strict=True)], [max(0, min(p)) for p in zip(one, two, strict=True)]
    c.polygon([f.P(p) for p in zip(ts, up, strict=True)] + [f.P(p) for p in zip(ts[::-1], low[::-1], strict=True)], fill=tint(SUGAR, 0.6), color=SUGAR, width=0.8, layer=BACK)
    for p in ((63, top), (72, math.log10(15))):
        dot(c, f.P(p), r=0.11)
    x, y = f.P((63, top))
    words(c, x + 0.2, y + 0.3, "30 min at 63 °C", pos="right")
    lines(c, 10.1, 5.2, ["15 s at 72 °C"], pos="right")
    c.segment((10.05, 5.2), f.P((72.15, math.log10(15) + 0.08)), color=GREY, width=0.7)
    x, y = f.P((76, top - 13 / 7))
    words(c, 10.1, y, "$z = 7$ °C", pos="right", color=COMPUTED)
    words(c, 10.1, f.P((76, 0.25))[1], "$z = 4.3$ °C", pos="right")
    lines(c, *f.P((62.9, 0.95)), ["five powers of ten", "of a tough bacterium"], color=SUGAR)
    words(c, 10.1, 6.75, "a model", pos="right", color=PALE)
