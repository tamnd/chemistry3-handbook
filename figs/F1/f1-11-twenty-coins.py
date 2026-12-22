"""F1, Chapter 11, fig:cha-twenty-coins. The exact chances for twenty coins, and 100 simulated throws."""

import math
import random

from _f1_11 import HEAVY, LIGHT, MARK
from _f1_11b import COINS20, bars, spread

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

RNG = random.Random(7)
THROWS = [sum(RNG.random() < 0.5 for _ in range(20)) for _ in range(100)]
SEEN = [THROWS.count(k) for k in range(21)]


@figure("f1-11-twenty-coins", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Bars for 2 to 18 heads of twenty coins. The highest bar is 17.6 at 10 heads. Dots for 100 simulated throws lie near the tops "
            "of the bars, some above and some below. A band reaches from 7.8 to 12.2 heads.")
def twenty_coins(c):
    mean, sigma = spread(COINS20)
    assert math.isclose(mean, 10) and math.isclose(sigma, math.sqrt(5)) and sum(SEEN) == 100
    m, s = spread(SEEN)
    assert abs(m - 10) < 3 * sigma / 10 and 1.8 < s < 2.7               # the simulated sample against the exact result
    c.polygon([(10 - sigma, 0), (10 + sigma, 0), (10 + sigma, 24), (10 - sigma, 24)], fill=tint(MARK, 0.85), color="none", width=0)
    pl.plot_frame(c, 1, 19, 0, 24, x=r"\text{heads}", y=r"\text{throws of 100}", xticks=range(2, 19, 2), yticks=(0, 5, 10, 15, 20), grid=False)
    bars(c, [100 * x for x in COINS20[2:19]], tint(LIGHT, 0.25), first=2)
    c.points([(k, n) for k, n in enumerate(SEEN) if 2 <= k <= 18], color=HEAVY, r=2.6)
    assert SEEN[0] + SEEN[1] + SEEN[19] + SEEN[20] == 0
    c.label((10 - sigma, 22.6), r"10 - \sigma", pos="left", gap=3, color=MARK)
    c.label((10 + sigma, 22.6), r"10 + \sigma", pos="right", gap=3, color=MARK)
