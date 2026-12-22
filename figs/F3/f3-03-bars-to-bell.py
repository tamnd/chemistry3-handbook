"""F3, Chapter 3, fig:sca-bars-to-bell. The heads of 2, 10 and 50 coins in units of their standard deviation."""

import math

from _f3_03 import MEAN, bars, bell

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f3-03-bars-to-bell", size=(FULL, 1.9), panels=3, cols=3, aspect="auto", kind="graph",
        alt="Three histograms with the same bell curve over them. Two coins give three wide bars that miss the curve. Ten "
            "coins give a staircase that follows it. Fifty coins give narrow bars that the curve nearly covers.")
def bars_to_bell(cs):
    for c, n in zip(cs, (2, 10, 50), strict=True):
        s = math.sqrt(n) / 2
        f = ph.Frame(c, (-3.6, 3.6), (0, 0.43))
        f.axes("", "", xticks=range(-3, 4), yticks=[], grid=False, over=(0.12, 0.01))
        shares = {(k - n / 2) / s: math.comb(n, k) / 2 ** n for k in range(n + 1)}
        assert abs(sum(shares.values()) - 1) < 1e-12
        # A bar is 1/s wide in these units, so its height is the share times s, and all the areas add to 1.
        bars(f, {x: p * s for x, p in shares.items() if abs(x) < 3.5}, width=1 / s)
        f.curve(bell, -3.5, 3.5, color=MEAN, width=1.3)
        c.caption = f"{n} coins"
