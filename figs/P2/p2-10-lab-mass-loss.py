"""P2, Chapter 10, fig:sto-lab-mass-loss. What water can take from the shell, and simulated readings of the shell in vinegar."""

import math

from _p2_10 import MARK, bar, cave, tint
from _p2_10_lab import HOURS, READ, left

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

SPARK = cave(1.0)["ca"] * 100.09 * 0.1              # g in 100 mL
MOST = (("A, water", 0.0049), ("B, sparkling water", 0.065), ("vinegar", 4.2))
assert round(cave(4.2e-4)["ca"] * 100.09 * 0.1, 4) == 0.0049 and round(SPARK, 3) == 0.065 and round(0.1 * 0.83 / 2 * 100.09, 1) == 4.2
assert READ == [0.22, 0.2, 0.15, 0.06, 0.02]


@figure("p2-10-lab-mass-loss", size=(FULL, 2.9), kind="graph",
        alt="Left three bars on a log axis: the most calcite that 100 mL can take, 0.005 g for water in outside air, 0.065 g "
            "for sparkling water, 4.2 g for vinegar. A dashed line marks 0.01 g, one step of the scale. Right, simulated "
            "readings: the mass of shell in vinegar falls from 0.25 g along a straight line to nearly zero at 10 hours.")
def mass_loss(c):
    f = pl.Frame(c, (0, 3), (-3, 1.4), box=(0, 0, 8.4, 7.0))
    f.axes("", "\\text{most that 100 mL can take}", yunit="\\text{g}", xticks=[], yticks=[-3, -2, -1, 0, 1],
           yticklabels=["0.001", "0.01", "0.1", "1", "10"])
    for k, (words, g) in enumerate(MOST):
        bar(c, f, k + 0.2, -3, k + 0.8, math.log10(g), tint(MARK, 0.55))
        c.text(f(k + 0.5, math.log10(g) + (0.25 if k else -0.3)), f"{g:.1g}" if g < 0.01 else f"{g:g}")
        c.text(f(k + 0.5, -3.35), words.split(", ")[-1].replace("sparkling water", "sparkling"))
    c.segment(f(0, -2), f(3.15, -2), color="#B3372B", width=1.0, dash="dashed")
    c.text(f(3.2, -1.87), "one step", pos="right", gap=0, color="#B3372B")
    c.text(f(3.2, -2.13), "of the scale", pos="right", gap=0, color="#B3372B")
    g = pl.Frame(c, (0, 25), (0, 0.3), box=(13.6, 0, 25.0, 7.0))
    g.axes("t", "\\text{shell in vinegar}", xunit="\\text{h}", yunit="\\text{g}", xticks=[0, 5, 10, 15, 20, 25], yticks=[0, 0.1, 0.2, 0.3])
    c.path([g(t, left(t)) for t in (0, 10, 25)], color="muted", width=1.2)
    c.circle(g(0, 0.25), 0.18, color=None, fill=MARK)
    for t, m in zip(HOURS, READ, strict=True):
        c.circle(g(t, m), 0.18, color=None, fill=MARK)
    c.text(g(9, 0.2), "simulated readings", pos="right", gap=0)
