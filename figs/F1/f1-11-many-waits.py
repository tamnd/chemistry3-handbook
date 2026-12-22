"""F1, Chapter 11, fig:cha-many-waits. The total of 1, 3, 10 and 50 waits, each of which is lopsided, on the way to the bell."""

import math

from _f1_11 import HEAVY, LIGHT, MARK, THIRD
from _f1_11e import bell

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


def total(n, t):
    """The density of the sum of n exponential waits with the mean 1 at the time t."""
    return math.exp((n - 1) * math.log(t) - t - math.lgamma(n)) if t > 0 else 0.0


@figure("f1-11-many-waits", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Five curves against the distance from the mean in units of the spread. The curve for one wait jumps up at minus 1 and falls to the right. The curve for 3 waits is a "
            "lopsided hill, the one for 10 is nearly even, and the one for 50 is close to the dashed bell.")
def many_waits(c):
    pl.plot_frame(c, -3.2, 4.2, 0, 1.05, x=r"\text{distance from the mean, in } \sigma", y="", xticks=range(-3, 5), yticks=())
    for n, color, spot in ((1, THIRD, (-0.72, 0.8)), (3, HEAVY, (1.2, 0.62)), (10, LIGHT, (1.2, 0.52)), (50, MARK, (1.2, 0.42))):
        r = math.sqrt(n)
        pts = [(-r + i / 100, r * total(n, i * r / 100)) for i in range(1, int(100 * (r + 4.3))) if -3.2 <= -r + i / 100 <= 4.2]
        assert abs(sum(y for _, y in pts) / 100 - 1) < 0.02
        c.path([(-1, 0), *pts] if n == 1 else pts, color=color, width=1.6)
        c.text(spot, "1 wait" if n == 1 else f"{n} waits", pos="right", color=color)
    c.text((1.2, 0.32), "the bell (dashed)", pos="right")
    c.path([(x / 20, bell(x / 20, 1)) for x in range(-64, 85)], color="ink", width=1.0, dash="dashed")
