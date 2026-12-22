"""F3, Chapter 3, fig:sca-eight-packages. The means of eight packages of coins, with the bar that the law gives."""

import math

from _f3_03 import COINS_M, COINS_S, MEAN, PACKAGES

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

BAR = COINS_S / math.sqrt(250)
assert abs(BAR - 0.0022) < 0.00005 and sum(abs(m - COINS_M) < BAR for m in PACKAGES) == 3


@figure("f3-03-eight-packages", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="Eight points with short bars, for the packages 1 to 8. Their heights are 7.5197, 7.5232, 7.5095, 7.5311, "
            "7.5314, 7.5152, 7.5230 and 7.5167 grams. The bars are 0.0022 grams long on each side. A dashed line is the "
            "mean of all coins, 7.5212 grams. Only the bars of packages 1, 2 and 7 touch it.")
def eight_packages(c):
    f = ph.Frame(c, (0.4, 8.6), (7.505, 7.537))
    yt = [7.51, 7.52, 7.53]
    f.axes("", "", xticks=range(1, 9), yticks=yt, yticklabels=[f"{t:.2f}" for t in yt], grid=False, over=(0.1, 0.0005),
           yat=0.4)
    c.path([f(0.4, COINS_M), f(8.6, COINS_M)], color="muted", width=0.8, dash="dashed")
    f.errorbars(range(1, 9), PACKAGES, yerr=BAR, color=MEAN, r=2.4, cap=5)
    c.text(f(0.4, 7.5393), "mean mass of the coins in g", pos="right", gap=0)
    c.text(f(8.6, 7.5005), "number of the package", pos="left", gap=0)
