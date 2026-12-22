"""F1, Chapter 11, fig:cha-hundred-coins. The chances for the heads of 100 coins."""

from _f1_11 import HEAVY, LIGHT
from _f1_11b import COINS100, bars

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl


@figure("f1-11-hundred-coins", size=(0.9 * FULL, 2.3), aspect="auto", kind="graph",
        alt="Bars for 34 to 66 heads of 100 coins, in percent. They rise to 8.0 at 50 heads and fall again in the same way. At 40 and at "
            "60 heads they are at 1.1. The bars from 45 to 55 are dark, and the bar at 50 is red.")
def hundred_coins(c):
    pl.plot_frame(c, 33, 67, 0, 9, x=r"\text{heads}", y=r"\text{chance}", yunit=r"\%", xticks=range(35, 66, 5), yticks=(0, 2, 4, 6, 8))
    bars(c, [100 * x for x in COINS100[34:67]], lambda k: HEAVY if k == 50 else LIGHT if 45 <= k <= 55 else tint(LIGHT, 0.6), first=34)
    assert f"{100 * COINS100[50]:.1f} {100 * COINS100[40]:.1f}" == "8.0 1.1"
    c.text((50, 8.0), r"8.0 \%", pos="above", gap=3, color=HEAVY)
