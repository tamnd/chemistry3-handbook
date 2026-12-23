"""F3, Chapter 6, fig:prp-one-over. From the rate constant 0.10 ± 0.04 per hour to the half-life."""

from math import log

from _f3_06 import LATER, MEAN, READ

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def half(k):
    return log(2) / k


assert f"{half(0.10):.1f} {half(0.14):.1f} {half(0.06):.1f} {0.4 * half(0.10):.1f}" == "6.9 5.0 11.6 2.8"
assert f"{half(0.06) - half(0.10):.1f} {half(0.10) - half(0.14):.1f} {0.6 * half(0.1):.1f} {1.4 * half(0.1):.1f}" == "4.6 2.0 4.2 9.7"


@figure("f3-06-one-over", size=(WIDE * 1.1, 2.8), aspect="auto", kind="graph",
        alt="A falling, bent curve of the half-life against the rate constant. The step from 0.06 to 0.14 on the lower axis goes to the range from 5.0 to 11.6 "
            "hours at the side, with 6.9 far below its middle. A dashed line, the slope at 0.10, would give 4.2 to 9.7.")
def one_over(c):
    f = ph.Frame(c, (0, 0.2), (0, 14))
    f.axes("", "", xticks=(0, 0.05, 0.10, 0.15, 0.20), xticklabels=["0", "0.05", "0.10", "0.15", "0.20"], yticks=(0, 5, 10), over=(0, 0))
    c.text(f(0.1, -2.1), "rate constant $k$, in 1/h")
    c.text(f(0, 15.1), "half-life, in h", pos="right", gap=0)
    c.path([f(0.0505 + 0.0015 * i, half(0.0505 + 0.0015 * i)) for i in range(100)], width=1.7)
    c.segment(f(0.05, half(0.1) * 1.5), f(0.15, half(0.1) * 0.5), color=LATER, width=1.0, dash="dashed")
    for k in (0.06, 0.14):
        c.segment(f(k, 0), f(k, half(k)), color=READ, width=0.8, dash="dashed")
        c.segment(f(k, half(k)), f(0, half(k)), color=MEAN, width=0.8, dash="dashed")
    c.segment(f(0.06, 0), f(0.14, 0), color=READ, width=3.6)
    c.segment(f(0, half(0.06)), f(0, half(0.14)), color=MEAN, width=3.6)
    c.point(f(0.1, half(0.1)), r=3.0)
    c.text(f(0.004, half(0.06) + 0.75), "11.6", pos="right", gap=0, color=MEAN)
    c.text(f(0.004, half(0.14) - 0.75), "5.0", pos="right", gap=0, color=MEAN)
    c.text(f(0.106, half(0.1) + 0.6), "6.9", pos="right", gap=0)
    c.text(f(0.145, 0.8), "0.10 ± 0.04", pos="right", gap=0, color=READ)
