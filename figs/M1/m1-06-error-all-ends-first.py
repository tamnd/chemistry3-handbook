"""M1, Chapter 6, fig:gel-error-all-ends-first. The wrong step and the right curve."""

from _m1_06 import GREY, ONE, WRONG, critical, cross, graph, loose, net, page, words

from chb.figlib import FULL, figure


@figure("m1-06-error-all-ends-first", size=(FULL, 2.6), kind="graph",
        alt="Two graphs of the share of the mass in the net against the conversion. Left, crossed out: zero up to 100 percent, and then a step up. Right: zero up to 58 percent, and then a steep climb that is nearly at the top at 80 percent.")
def error_all_ends_first(c):
    page(c, FULL, 2.6)
    for x in (1.2, 7.8):
        f = graph(c, (0, 1), (0, 100), (x, 1.25, x + 5.0, 5.5), [0, 0.2, 0.4, 0.6, 0.8, 1], [0, 50, 100], "conversion", "share of the net, percent")
        if x < 2:
            c.path([f(0, 0), f(1, 0), f(1, 100)], color=GREY, width=2.4)
            cross(c, *f(0.5, 50), 0.6, width=3)
        else:
            edge = critical(4, 1)
            c.path([f(0, 0), f(edge, 0)] + [f(edge + (1 - edge) * k / 60, 100 * (1 - loose(edge + (1 - edge) * k / 60, 4, True))) for k in range(1, 61)], color=ONE, width=2.4)
            c.segment(f(edge, 0), f(edge, 100), color=WRONG, width=1.3, dash="dotted")
            words(c, *f(edge - 0.03, 74), "gel point 0.58", WRONG, "left")
            assert loose(0.8, 4, True) < 0.06
