"""F2, Chapter 4, fig:wei-share-of-the-step. The share of the error of the step in a mass by difference, for three scales."""

import math

from _f2_04 import PUSH, STEEL, WATER

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

K = math.sqrt(2) / math.sqrt(12)              # two readings, each with step/sqrt(12)


def share(m, step):
    return 100 * K * step / m


assert [round(share(m, 1), 2) for m in (5, 50, 250)] == [8.16, 0.82, 0.16] and round(share(5, 0.01), 3) == 0.082


@figure("f2-04-share-of-the-step", size=(WIDE, 2.95), aspect="auto", kind="graph",
        alt="A graph with logarithmic axes. Three parallel lines fall from left to right, for steps of 1, 0.1 and 0.01 grams. A dashed level line "
            "marks 1 percent. The line for 1 gram crosses it at 41 grams, the line for 0.1 gram at 4.1 grams. A dot at 5 grams on the upper line has 8 percent.")
def share_of_the_step(c):
    f = ph.Frame(c, (0, 3), (-2, 1.5))
    log = math.log10
    xt, yt = [1, 10, 100, 1000], [0.01, 0.1, 1, 10]
    f.axes("", "", xticks=[log(t) for t in xt], xticklabels=[str(t) for t in xt], yticks=[log(t) for t in yt], yticklabels=["0.01", "0.1", "1", "10"],
           over=(0.08, 0.1))
    c.text(f(0.02, 1.68), "share of the error, in percent", pos="right", gap=2)
    c.text(f(3.05, -2), "mass, g", pos="right", gap=4)
    c.path([f(0, 0), f(3, 0)], color=PUSH, width=0.9, dash="dashed")
    for step, colour, at in ((1, WATER, 1.5), (0.1, "ink", 1.5), (0.01, STEEL, 1.0)):
        lo, hi = max(0, log(share(1, step) / 10 ** 1.5)), min(3, log(share(1, step)) + 2)
        c.path([f(x, log(share(10 ** x, step))) for x in (lo, hi)], color=colour, width=1.5)
        c.text(f(at, log(share(10 ** at, step))), f"step {step} g", pos="above right", color=colour, gap=1)
    f.point(log(5), log(share(5, 1)), color=WATER, r=3)
    c.text(f(log(5), log(share(5, 1))), "5 g", pos="below left", gap=4, color=WATER)
