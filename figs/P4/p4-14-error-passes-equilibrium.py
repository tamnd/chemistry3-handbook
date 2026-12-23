"""P4, Chapter 14, fig:osc-error-balance. The wrong picture of a swing about the balance, and the model of the closed vessel."""

import math

from _p4_14 import BACK, E1, E2, E3, FORWARD, FULL, HIDDEN, closed, column, frame, page, trace

from chb.figlib import figure

RUN = closed(120, 25)
_l = (1.0, E1, E1 * E2, E1 * E2 * E3)
REST = [v / sum(_l) for v in _l]                       # A, X, Y, P at rest, parts of the start
LOW = min(r[2] for r in RUN if 5 < r[0] < 60)
assert f"{REST[1]:.1e}" == "1.0e-06" and 0.0095 < LOW < 0.0125


@figure("p4-14-error-passes-equilibrium", size=(FULL, 2.5), kind="graph",
        alt="Two graphs against the time. Left, crossed out: a wave that goes up and down through a dashed line with the word balance. Right, from the "
            "model, on a scale of powers of ten: the wave of X lies near 0.01 and the dashed line of its balance lies ten thousand times lower, at "
            "0.000001. They never meet.")
def error(c):
    page(c, FULL, 2.5)
    f = frame(c, (0, 10), (0, 1), (0.8, 1.0, 5.6, 4.7))
    f.axes("t", "\\mathrm{X}", "", "", xticks=(), yticks=(), over=0.15)
    f.curve(lambda t: 0.5 + 0.3 * math.sin(2 * t), 0, 9.6, color=HIDDEN)
    c.segment(f(0, 0.5), f(10, 0.5), color=FORWARD, width=1.1, dash="dashed")
    c.text(f(8.7, 0.08), "balance", pos="center", color=FORWARD)
    c.path([f(8.7, 0.15), f(8.7, 0.45)], color=FORWARD, width=0.7, arrow="->")
    c.segment((1.0, 1.2), (5.4, 4.6), color=BACK, width=1.6)
    c.text((3.2, 5.7), "the wrong picture", pos="center", color=BACK)
    g = frame(c, (0, 120), (-7, 0), (8.2, 1.0, 12.8, 4.7))
    g.axes("t", "\\mathrm{X}", "", "", xticks=(0, 60, 120), yticks=(-6, -4, -2, 0), yticklabels=["10^{-6}", "10^{-4}", "0.01", "1"], over=0.15)
    trace(c, g, column(RUN, 0), [math.log10(r[2]) for r in RUN], color=HIDDEN, width=1.5)
    y = math.log10(REST[1])
    c.segment(g(0, y), g(120, y), color=FORWARD, width=1.1, dash="dashed")
    c.text(g(60, y + 0.6), "balance", pos="center", color=FORWARD)
    c.text((10.5, 5.7), "the closed vessel", pos="center")
