"""M1, Chapter 4, fig:stg-length-is-a-line-in-time. Conversion and mean length of one reaction of second order against time."""

from _m1_04 import ONE, dot, graph, length, page

from chb.figlib import FULL, figure


@figure("m1-04-length-is-a-line-in-time", size=(FULL, 2.95), kind="graph",
        alt="Two graphs against the time from 0 to 20 halves of the first step. Left: the conversion rises to 50 percent at the time 1, to 80 percent at 4 and to 95 percent at 19; the curve creeps "
            "toward 100. Right: the mean length is a straight line from 1 to 21 units.")
def line(c):
    page(c, FULL, 2.95)
    f = graph(c, (0, 20), (0, 100), (1.2, 1.25, 6.0, 6.55), range(0, 21, 5), range(0, 101, 25), "time, in units of the first half", "conversion, percent")
    f.curve(lambda t: 100 * t / (1 + t), width=1.8, color=ONE, n=400)
    g = graph(c, (0, 20), (0, 25), (8.0, 1.25, 12.8, 6.55), range(0, 21, 5), range(0, 26, 5), "time, in units of the first half", "mean length, units")
    g.curve(lambda t: 1 + t, width=1.8, color=ONE)
    for t in (1, 4, 9, 19):
        p = t / (1 + t)
        assert abs(length(p) - 1 - t) < 1e-9
        dot(c, f(t, 100 * p), colour=ONE)
        dot(c, g(t, 1 + t), colour=ONE)
