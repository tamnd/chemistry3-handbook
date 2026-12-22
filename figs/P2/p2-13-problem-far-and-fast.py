"""P2, Chapter 13, for exr:sea-far-and-fast. Three reactions: how long they take, and how far they go by themselves.

Times: a millionth of a second for a step with a proton, 19 s from johnson1982, hundreds of thousands of years from ciais2013. The height
has no numbers, only the order.
"""

import math

from _p2_13 import MARK

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

YEAR = 365.25 * 24 * 3600
TICKS = ((1e-6, "1 µs"), (1, "1 s"), (3600, "1 h"), (YEAR, "1 year"), (1e3 * YEAR, "1000 years"))
SPOTS = (("A", 1e-6, 0.8), ("B", 19, 0.18), ("C", 2e5 * YEAR, 0.92))


@figure("p2-13-problem-far-and-fast", size=(FULL, 2.4), kind="graph", aspect="auto",
        alt="A chart with time across on a logarithmic scale and how far a reaction goes up, without numbers. A is far up at a millionth of "
            "a second. B is low at 19 seconds. C is highest, far to the right, beyond 100,000 years.")
def problem_far_and_fast(c):
    f = pl.Frame(c, (-7.5, 14), (0, 1.05), box=(0.9, 0.6, 12.6, 4.5))
    f.axes("\\text{time}", "\\text{how far}", xticks=[math.log10(t) for t, _ in TICKS], xticklabels=[f"\\text{{{w}}}" for _, w in TICKS], yticks=())
    for name, t, y in SPOTS:
        p = f(math.log10(t), y)
        c.points([p], color=MARK, r=5)
        c.text(p, name, pos="right", gap=7)
