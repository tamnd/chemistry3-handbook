"""F3, Chapter 3, fig:sca-pairs-that-agree. How far apart the two results of one spot lie, for all 50 spots."""

from collections import Counter

from _f3_03 import MEAN, SPOTS, bars

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

APART = Counter(abs(a - z) for _, _, a, z in SPOTS)
assert [APART[k] for k in range(11)] == [4, 5, 11, 9, 6, 8, 3, 0, 0, 2, 2] and sum(APART.values()) == 50


@figure("f3-03-pairs-that-agree", size=(WIDE, 2.1), aspect="auto", kind="graph",
        alt="A histogram of the gap between the two results of a spot, in steps of 0.001 percent. Four pairs have no gap, "
            "and this bar is red. Then come 5, 11, 9, 6, 8 and 3 pairs with gaps of 1 to 6 steps, none with 7 or 8, and two "
            "each with 9 and 10.")
def pairs_that_agree(c):
    f = ph.Frame(c, (-0.8, 10.8), (0, 12.5))
    f.axes("", "", over=(0, 0), xticks=range(11), yticks=[0, 5, 10])
    c.text(f(-0.8, 13.5), "number of pairs", pos="right", gap=0)
    c.text(f(5, -3.1), "gap between the two results, in steps of 0.001 percent", pos="center")
    bars(f, {k: n for k, n in APART.items() if k})
    bars(f, {0: APART[0]}, colour=MEAN)
    c.text(f(-0.45, 6.0), "both equal", pos="right", gap=0, color=MEAN)
