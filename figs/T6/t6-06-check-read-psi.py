"""T6, Chapter 6, fig:rwy-check-read-psi. Check question: two vessels P and Q on the hump."""

from _t6 import MADE, REMOVED, curve, page, plot, says, words
from _t6_06 import hoop, hump, low, same

from chb.figlib import FULL, figure


@figure("t6-06-check-read-psi", size=(FULL, 3.0), kind="graph",
        alt="The hump with its top at 1 step and 0.368. Two level lines. The line of P at 0.15 meets the left side of the hump at "
            "0.18 steps. The line of Q at 0.34 meets the left side at 0.65 steps, close to the top.")
def views(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.6, 1.6, 9.2, 6.2), (0, 3), (0, 0.4), (0, 0.5, 1, 1.5, 2, 2.5, 3), (0, 0.1, 0.2, 0.3, 0.4), "rise of the temperature, in steps", "Semenov number", tick=lambda v: f"{v:g}", ytick=lambda v: f"{v:g}")
    curve(c, at, hump, 0, 3, colour=MADE, width=2.4)
    for name, v, r in (("P", 0.15, 0.18), ("Q", 0.34, 0.65)):
        same(low(v), r, 2)
        c.path([at(0, v), at(3, v)], color=REMOVED, width=1.3)
        hoop(c, at(low(v), v))
        words(c, 9.45, at(0, v)[1], name, colour=REMOVED)
    words(c, 10.1, 4.6, ["Two vessels,", "one curve"], pos="right", gap=0)
    says(c, 13.2, 0.35, "computed, invented vessels")
