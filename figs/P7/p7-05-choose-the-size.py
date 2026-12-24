"""P7, Chapter 5, fig:nst-choose-the-size. How many of the 77 voltages come right for each size."""

from _p7 import page
from _p7_05 import graph, inside, say

from chb.figlib import FULL, MARK, figure

SIZES = (0, 0.1, 0.2, 0.3, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7)
COUNT = {a: inside(a) for a in SIZES}
assert [COUNT[a] for a in (0, 0.3, 0.4, 0.5, 0.55, 0.6, 0.65, 0.7)] == [29, 44, 52, 76, 77, 77, 75, 70]


@figure("p7-05-choose-the-size", size=(FULL, 2.6), kind="graph",
        alt="Bars for the count of the 77 voltages within 1 millivolt, against the size of the ions from 0 to 0.7 nanometres. The bars grow from 29 at zero to 52 at 0.4, 76 at 0.5 "
            "and 77 at 0.55 and 0.6, and fall to 70 at 0.7. A line stands at 77.")
def choose(c):
    page(c, FULL, 2.6)
    f = graph(c, (-0.05, 0.75), (0, 90), (1.5, 1.25, 11.9, 5.7), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7), (0, 20, 40, 60, 80), "size of the ions, nm", "voltages within 1 mV")
    c.segment(f(-0.05, 77), f(0.75, 77), width=0.8, dash="dashed")
    say(c, f(0.75, 77), "all 77", gap=3)
    for a in SIZES:
        n, x = COUNT[a], f(a, 0)[0]
        ours = a == 0.5
        c.path([(x - 0.2, f(a, 0)[1]), (x + 0.2, f(a, 0)[1]), (x + 0.2, f(a, n)[1]), (x - 0.2, f(a, n)[1])], closed=True, width=0.8,
               fill="accent" if ours else "#D9DEE4", layer=MARK)
        say(c, f(a, max(n, 77) if n > 65 else n), str(n), pos="above", gap=2, color="accent" if ours else "ink")
