"""F3, Chapter 3, fig:sca-root-of-n. The scatter of means of N results of the rod, foretold and found, on log axes."""

import math

from _f3_03 import MEAN, READ, S, deviation, groups

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

FOUND = {n: deviation(groups(n)) for n in (1, 2, 4, 5, 10)}
assert [round(v, 2) for v in FOUND.values()] == [3.04, 2.18, 1.27, 1.31, 0.91]


@figure("f3-03-root-of-n", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="A graph with two logarithmic axes. A straight line falls from 0.0030 percent for one reading to 0.0003 "
            "percent for 100 readings. Five dots for 1, 2, 4, 5 and 10 readings lie on it or close to it.")
def root_of_n(c):
    f = ph.Frame(c, (0, 2.05), (-0.6, 0.6))
    log = math.log10
    xt, yt = [1, 2, 5, 10, 20, 50, 100], [0.3, 1, 3]
    f.axes("N", "", xticks=[log(t) for t in xt], xticklabels=[str(t) for t in xt], yticks=[log(t) for t in yt],
           yticklabels=["0.0003", "0.001", "0.003"], over=(0.05, 0.03))
    c.text(f(0.02, 0.68), "scatter of the mean, in percent", pos="right", gap=2)
    c.path([f(0, log(S)), f(2, log(S / 10))], color=MEAN, width=1.5)
    c.label(f(1.45, log(S / math.sqrt(10 ** 1.45)) + 0.03), r"s/\sqrt{N}", pos="above right", color=MEAN, gap=2)
    for n, v in FOUND.items():
        c.point(f(log(n), log(v)), color=READ, r=2.8)
