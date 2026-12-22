"""F1, Chapter 11, fig:cha-lab-many. The mean and the spread of 400 simulated labs with 25 throws of 20 coins each."""

import math

from _f1_11 import HEAVY, LIGHT, MARK
from _f1_11f import LABS, OURS, sample

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl


@figure("f1-11-lab-many", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A cloud of 400 dots. Each is one lab, with its mean from 8.2 to 11.3 to the right and its spread from 1.4 to 3.1 upward. The cloud is round and dense in the middle. A cross marks the "
            "exact values 10 and 2.24, and a red dot the lab of the table at 9.8 and 2.3.")
def lab_many(c):
    pl.plot_frame(c, 8, 12, 1.2, 3.35, x=r"\text{mean}", y=r"\text{spread } s", xticks=(9, 10, 11), yticks=(1.5, 2, 2.5, 3))
    c.polygon([(9.56, 1.91), (10.44, 1.91), (10.44, 2.52), (9.56, 2.52)], fill=tint(MARK, 0.8), color="none", width=0)
    dots = LABS[:400]
    assert all(8 < m < 12 and 1.2 < s < 3.35 for m, s in dots)
    c.points(dots, color=LIGHT, r=1.0)
    s = math.sqrt(5)
    c.segment((9.94, s), (10.06, s), color="ink", width=1.6)
    c.segment((10, s - 0.08), (10, s + 0.08), color="ink", width=1.6)
    c.point(sample(OURS), color=HEAVY, r=3)
