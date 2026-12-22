"""P2, Chapter 5, fig:far-both-faster. A mixture at rest gets warmer: both rates jump, the forward one by more. Made-up numbers."""

import math

from _p2_05 import BACKWARD

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

WARM = 4.0                                             # the time of the change
KF, KB = 0.2, 0.2                                      # before: half is B
HOT_F, HOT_B = 4 * KF, 2 * KB                          # after: K is twice as large
END = HOT_F / (HOT_F + HOT_B)
assert KF / KB == 1 and round(HOT_F / HOT_B, 9) == 2


def b(t):
    """The part of B: one half before the change, and then toward two thirds."""
    return 0.5 if t < WARM else END + (0.5 - END) * math.exp(-(HOT_F + HOT_B) * (t - WARM))


def forth(t):
    return (HOT_F if t >= WARM else KF) * (1 - b(t))


def back(t):
    return (HOT_B if t >= WARM else KB) * b(t)


assert forth(0) == back(0) == 0.1 and round(forth(WARM), 9) == 0.4 and round(back(WARM), 9) == 0.2 and abs(forth(60) - back(60)) < 1e-9


@figure("p2-05-both-faster", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="Two rates against the time. Before the change both lie on one line at 1. At the dashed line the bath gets warmer: the "
            "forward rate jumps to 4 and the backward rate to 2. Then the forward rate falls and the backward rate rises, and they "
            "meet at 2.7.")
def both_faster(c):
    pl.plot_frame(c, 0, 12, 0, 4.5, x="t", y="", xticks=(), yticks=(0, 1, 2, 3, 4))
    late = [WARM + i / 20 for i in range(161)]
    c.segment((WARM, 0), (WARM, 4.5), color="muted", width=0.8, dash="dashed")
    c.segment((0, 0.97), (WARM, 0.97), color=BACKWARD, width=1.2)
    c.segment((0, 1.03), (WARM, 1.03), color="accent", width=1.2)
    c.segment((WARM, 1.03), (WARM, 4), color="accent", width=1.2)
    c.curve([(t, 10 * forth(t)) for t in late], color="accent")
    c.curve([(t, 10 * back(t)) for t in late], color=BACKWARD)
    c.text((4.7, 3.7), "A turns into B", pos="right", gap=0, color="accent")
    c.text((4.7, 1.75), "B turns into A", pos="right", gap=0, color=BACKWARD)
    c.text((2, 1.0), "at rest", pos="above", gap=5)
    c.text((WARM, 4.5), "warmer", pos="above", gap=3)
    c.text((11, 10 * forth(11)), "at rest", pos="above", gap=5)
    c.text((0, 4.5), "rate", pos="above", gap=10)
