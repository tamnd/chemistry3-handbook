"""F1, Chapter 7, fig:req-steady-state. B for k2/k1 = 100, exact and by the short formula (k1/k2)[A], in percent of the start."""

import math

from _f1_07 import B, FIELD, middle

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

R = 100


def exact(t):
    return 100 * middle(t, 1, R)


def short(t):
    return 100 / R * math.exp(-t)


assert (round(exact(1), 4), round(short(1), 4)) == (0.3716, 0.3679) and round(exact(1) / short(1), 4) == 1.0101
assert math.exp(-5) < 0.01


@figure("f1-07-steady-state", size=(FULL, 2.8), kind="graph",
        alt="Left, from 0 to 0.1 of the time 1/k1: the short formula starts at 1 percent and falls a little, the exact curve starts at zero and reaches it at 0.05. "
            "Right, from 0 to 4: both curves fall together from 1 percent toward zero and look like one line.")
def steady_state(c):
    f = ph.Frame(c, (0, 0.1), (0, 1.12), box=(0, 0, 8.2, 6.2))
    f.axes("k_1t", "B", "", r"\%", xticks=(0, 0.05, 0.1), xticklabels=("0", "0.05", "0.1"), yticks=(0, 0.5, 1), yticklabels=("0", "0.5", "1"), over=0.3)
    g = ph.Frame(c, (0, 4), (0, 1.12), box=(11.4, 0, 19.6, 6.2))
    g.axes("k_1t", "B", "", r"\%", xticks=(0, 1, 2, 3, 4), yticks=(0, 0.5, 1), yticklabels=("0", "0.5", "1"), over=0.3)
    for h, end in ((f, 0.1), (g, 4)):
        c.curve(h.fn(exact, n=600), color=B, width=2.2)
        c.curve(h.fn(short), color=FIELD, width=1.2, dash="dashed")
    c.helper(f(0.05, 0), f(0.05, exact(0.05)))
    c.text(f(0.022, 0.62), "exact", pos="right", gap=0, color=B)
    c.text(f(0.052, 1.06), "short formula", pos="right", gap=0, color=FIELD)
    c.text(f(0.053, 0.2), r"$5/k_2$", pos="right", gap=0, color="muted")
    c.text(g(1.3, 0.62), "both", pos="right", gap=0)
