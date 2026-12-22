"""F1, Chapter 7, fig:req-tmax-map. The time of the top of B, in units of 1/k1, against the ratio k2/k1 on a logarithmic axis."""

import math

from _f1_07 import B, top

from chb.figlib import figure
from chb.figlib import physics as ph


def at(x):
    """k1 t_max for the ratio 10**x."""
    return 1.0 if abs(x) < 1e-9 else top(1, 10**x)


MARKS = {-1: 2.56, 0: 1.0, 1: 0.256, 2: 0.0465}
assert all(float(f"{at(x):.3g}") == v for x, v in MARKS.items())


@figure("f1-07-tmax-map", size=(4.55, 2.75), kind="graph",
        alt="A smooth curve that falls from 4.7 at the ratio 0.01 through 2.56 at 0.1 and 1 at the ratio 1 to 0.256 at 10 and 0.05 at 100.")
def tmax_map(c):
    f = ph.Frame(c, (-2, 2), (0, 5), box=(0, 0, 12.4, 7.4))
    f.axes("k_2/k_1", r"k_1\,t_\mathrm{max}", "", "", xticks=(-2, -1, 0, 1, 2), xticklabels=("0.01", "0.1", "1", "10", "100"), yticks=(0, 1, 2, 3, 4), over=0.3)
    c.helper(f(0, 0), f(0, 1))
    c.helper(f(-2, 1), f(0, 1))
    c.curve(f.fn(at), color=B, width=1.8)
    c.points([f(x, at(x)) for x in MARKS], color=B, r=3)
    c.text(f(-0.85, 2.72), "2.56", pos="right", gap=0)
    c.text(f(0.12, 1.22), "1", pos="right", gap=0)
    c.text(f(0.95, 0.62), "0.256", pos="right", gap=0)
    c.text(f(-1.2, 4.3), "slow second step: late top", pos="right", gap=0, color="muted")
    c.text(f(0.2, 2.2), "fast second step: early top", pos="right", gap=0, color="muted")
