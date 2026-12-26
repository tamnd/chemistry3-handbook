"""M1, Chapter 6, fig:gel-gel-share. The share of the net after the gel point."""

from _m1_06 import ONE, TWO, WRONG, dot, graph, net, page, words

from chb.figlib import FULL, figure


@figure("m1-06-gel-share", size=(FULL, 3.0), kind="graph",
        alt="Share of the mass in the net in percent against the conversion from 0.3 to 1. It is zero up to 0.5, climbs steeply to 45 percent at 0.55 and to 70 percent at 0.6, and reaches 100 percent at the right end. Four simulated points lie on the curve.")
def gel_share(c):
    page(c, FULL, 3.0)
    f = graph(c, (0.3, 1), (0, 100), (1.3, 1.25, 12.8, 6.8), [0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1], range(0, 101, 20), "conversion of the arms", "share of the mass in the net, percent")
    c.path([f(0.3, 0)] + [f(0.5 + k / 400, 100 * (1 - ((0.5 - k / 400) / (0.5 + k / 400)) ** 3)) for k in range(201)], color=ONE, width=2.2)
    for p, share in ((0.45, 0), (0.55, 44.3), (0.60, 70), (0.70, 92.2)):
        assert abs(100 * (1 - min(1, (1 - p) / p) ** 3) - share) < 1.1
        dot(c, f(p, share), "square", TWO, 0.1)
    c.segment(f(0.5, 0), f(0.5, 100), color=WRONG, width=1.4, dash="dotted")
    words(c, *f(0.49, 90), "gel point", WRONG, "left")
    words(c, *f(0.63, 38), "squares: 200{,}000 units, simulated", TWO, "right")
    words(c, *f(0.63, 50), "line: the count", ONE, "right")
