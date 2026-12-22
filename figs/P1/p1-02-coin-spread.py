"""P1, Chapter 2, fig:mol-coin-spread. How the masses of 2000 coins of one euro spread around their mean."""

from _p1_02 import BARS, COIN, EURO1, MARK, MEAN, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("p1-02-coin-spread", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="A bar chart of the masses of 2000 coins, in steps of 0.02 g from 7.36 to 7.68 g. The bars rise to 459 coins "
            "near 7.51 g and fall on both sides. A dashed line marks the mean at 7.521 g and a second one the official "
            "mass, 7.500 g, on its left.")
def coin_spread(c):
    f = ph.Frame(c, (7.36, 7.68), (0, 520))
    f.axes("m", "N", "g", "", xticks=[7.4, 7.45, 7.5, 7.55, 7.6, 7.65], yticks=range(0, 501, 100), grid=False,
           xticklabels=["7.40", "7.45", "7.50", "7.55", "7.60", "7.65"], over=(0.01, 40))
    for x, n in BARS.items():
        if 7.36 <= x < 7.68:
            c.polygon([(x, 0), (x + 0.02, 0), (x + 0.02, n), (x, n)], fill=tint(EURO1, 0.65), width=0.5, color=EURO1)
    for x, words, side in ((COIN, "official: 7.500 g", "left"), (MEAN, "mean: 7.521 g", "right")):
        c.segment((x, 0), (x, 500), color=MARK, width=1.1, dash="dashed")
        c.text((x, 492), words, pos=side, color=MARK)
