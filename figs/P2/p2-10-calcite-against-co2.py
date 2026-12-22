"""P2, Chapter 10, fig:sto-against-co2. The limestone in a litre of water against the pressure of carbon dioxide."""

import math

from _p2_10 import MARK, cave

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


def held(p):
    return cave(p)["ca"] * 100090


PLACES = ((4.2e-4, "outside air", 49), (2.496e-3, "a cave", 88), (0.010, "air in a soil", 139),
          (0.10, "a thick forest soil", 299), (1.0, "sparkling water", 645))
for p, words, mg in PLACES:
    assert abs(held(p) - mg) < 0.6, words
assert abs(held(0.08) / held(0.01) - 2) < 0.02


@figure("p2-10-calcite-against-co2", size=(FULL, 2.9), kind="graph",
        alt="Log axes. The pressure of carbon dioxide from 0.0001 to 10 bar and the limestone in a litre from 10 to 1000 mg. "
            "A line rises slowly. Points on it: outside air 49 mg, the cave of Gibraltar 88, a soil 139, a thick forest "
            "soil 299, sparkling water at 1 bar 645.")
def against(c):
    f = pl.Frame(c, (-4, 0.6), (1, 3.4), box=(0, 0, 21, 7.6))
    f.axes("\\text{carbon dioxide}", "\\text{limestone}", xunit="\\text{bar}", yunit="\\text{mg for a litre}", xticks=[-4, -3, -2, -1, 0],
           yticks=[1, 2, 3], xticklabels=["0.0001", "0.001", "0.01", "0.1", "1"], yticklabels=["10", "100", "1000"])
    c.path([f(-4 + k / 20, math.log10(held(10 ** (-4 + k / 20)))) for k in range(93)], color=MARK, width=2.0)
    for p, words, mg in PLACES:
        q = f(math.log10(p), math.log10(held(p)))
        c.circle(q, 0.18, color=None, fill=MARK)
        c.text((q[0] + 0.25, q[1] - 0.55), f"{words}, {mg}", pos="right", gap=0)
    a, b = f(-3, math.log10(held(1e-3)) + 0.1), f(0, math.log10(held(1.0)) + 0.1)
    b = (b[0], f(0, 3.12)[1])
    c.path([a, (a[0], b[1]), (b[0], b[1]), f(0, math.log10(held(1.0)) + 0.1)], color="muted", width=0.8, dash="dashed")
    c.text(((a[0] + b[0]) / 2, b[1] + 0.45), "a thousand times the gas, ten times the stone", color="muted")
