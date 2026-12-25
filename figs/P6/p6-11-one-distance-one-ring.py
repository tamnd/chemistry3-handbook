"""P6, Chapter 11, fig:rdf-pair-wave. The mean wave of a pair over all directions."""

from _p6_11 import GREY, MARK, NARROW, WAY, graph, page, sin, words

from chb.figlib import figure


@figure("p6-11-one-distance-one-ring", size=(NARROW, 2.4), kind="graph",
        alt="A curve against Q times r from 0 to 20. It begins at one, falls through zero at 3.1, has a valley of minus 0.22 "
            "at 4.49 and a top of 0.13 at 7.73, and then smaller waves.")
def fig(c):
    page(c, NARROW, 2.4)
    f = graph(c, (1.3, 1.3, 11.3, 5.2), (0, 20), (-0.6, 1.1), (0, 5, 10, 15, 20), (0, 0.5, 1), "$Qr$", "mean of the wave")
    c.segment(f(0, 0), f(20, 0), color=GREY, width=0.8)
    f.curve(lambda x: sin(x) / x if x else 1.0, 0, 20, color=WAY, width=1.8)
    s = {k / 1000: sin(k / 1000) / (k / 1000) for k in range(3000, 10000)}
    low, high = min(s, key=s.get), max((k for k in s if k > 6), key=s.get)
    assert abs(low - 4.493) < 0.002 and abs(high - 7.725) < 0.002
    for x, name, dy in ((low, "4.49", -0.32), (high, "7.73", 0.32)):
        c.circle(f(x, s[x]), 0.07, color=WAY, fill=WAY, layer=MARK)
        words(c, f(x, 0)[0], f(0, s[x])[1] + dy, name)
