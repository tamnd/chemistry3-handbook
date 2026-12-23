"""F3, Chapter 6, fig:prp-curve-bends. The half-life again, with a step of 0.01 and a step of 0.04."""

from math import log

from _f3_06 import LATER, MEAN, READ

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def half(k):
    return log(2) / k


assert f"{half(0.09):.1f} {half(0.11):.1f}" == "7.7 6.3"


@figure("f3-06-curve-bends", size=(FULL * 0.95, 2.5), panels=2, cols=2, aspect="auto", kind="graph",
        alt="The same falling curve and its slope at 0.10 two times. With a step of 0.01 the curve and the line lie on each other between the ends, 6.3 and 7.7. "
            "With a step of 0.04 the curve is above the line at both ends, and the range from 5.0 to 11.6 is one-sided.")
def curve_bends(cs):
    for c, d, words in zip(cs, (0.01, 0.04), ("a small step", "a large step"), strict=True):
        f = ph.Frame(c, (0.04, 0.17), (0, 14))
        f.axes("", "", xticks=(0.05, 0.10, 0.15), xticklabels=["0.05", "0.10", "0.15"], yticks=(0, 5, 10), over=(0, 0))
        c.path([f(0.051 + 0.0012 * i, half(0.051 + 0.0012 * i)) for i in range(98)], width=1.6)
        c.segment(f(0.05, half(0.1) * 1.5), f(0.16, half(0.1) * 0.4), color=LATER, width=1.0, dash="dashed")
        for k in (0.1 - d, 0.1 + d):
            c.segment(f(k, 0), f(k, half(k)), color=READ, width=0.8, dash="dashed")
            c.segment(f(k, half(k)), f(0.04, half(k)), color=MEAN, width=0.8, dash="dashed")
        c.segment(f(0.1 - d, 0), f(0.1 + d, 0), color=READ, width=3.4)
        c.segment(f(0.04, half(0.1 - d)), f(0.04, half(0.1 + d)), color=MEAN, width=3.4)
        c.point(f(0.1, half(0.1)), r=2.6)
        c.caption = words
