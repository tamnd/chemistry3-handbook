"""F5, Chapter 10: five cells come down on stairs, and the law runs between them."""

import math

from _f5_10 import LN2, MINUTE, Dice, Frame, page, says, steps

from chb.figlib import FULL, figure

LOOKS = (("#1D4ED8", "solid"), ("#0F6868", "dashed"), ("#6D28D9", "solid"), ("#B45309", "dashed"), ("#6B7280", "solid"))


@figure("f5-10-stairs-and-curve", size=(FULL, 2.9), kind="graph",
        alt="Copies left against time for one hour. Five thin stairs begin at 30 and come down in different ways: after ten minutes they stand "
            "between 11 and 17, and after an hour at 1, 0, 0, 2 and 0. A thick smooth curve, the law, runs between them from 30 to 15 at ten minutes "
            "and to 0.5 at the end.")
def stairs(c):
    page(c, FULL, 2.9)
    f = Frame(c, (1.0, 1.05, 13.2, 6.65), (0, 60), (0, 31), range(0, 61, 10), (0, 5, 10, 15, 20, 25, 30), xlabel="minutes", ylabel="copies left", grid=True)
    ends = []
    for seed, (color, dash) in zip(range(10, 15), LOOKS, strict=True):
        run = steps(30, 60, MINUTE, Dice(seed))
        ends.append((run[10], run[60]))
        f.stairs(run, color=color, width=1.0, dash=dash)
    assert ends == [(14, 1), (14, 0), (17, 0), (13, 2), (11, 0)]
    f.function(lambda t: 30 * math.exp(-LN2 * t / 10), 0, 60, color="ink", width=2.6)
    says(c, 6.4, 5.75, ["thick curve: the law", "five thin stairs: five cells"])
