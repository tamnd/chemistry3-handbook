"""F1, Chapter 11, fig:cha-bell-and-flashes. The bell against two counts: the flashes of 1910 with the mean 3.87, and the ions with the mean 29."""

import math

from _f1_11 import HEAVY, IONS, LIGHT
from _f1_11b import CELL, FLASHES, INTERVALS, bars
from _f1_11e import bell

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl


@figure("f1-11-bell-and-flashes", size=(FULL, 2.4), aspect="auto", panels=2, share=False, kind="graph",
        alt="Left: bars for the flashes in an interval, 0 to 14, with a bell curve that starts below zero, is too high at 0, too low from 1 to 3, and too low again from 9 on. "
            "Right: bars for the ions in the cell, 8 to 50, and a bell curve that fits them closely.")
def bell_and_flashes(a, b):
    a.caption = "flashes in 7.5 s"
    pl.plot_frame(a, -3, 14.7, 0, 590, x=r"\text{flashes}", y=r"\text{intervals}", xticks=(0, 5, 10), yticks=(0, 200, 400))
    bars(a, INTERVALS, tint(LIGHT, 0.4))
    a.path([(x / 10, 2608 * bell(x / 10 - FLASHES, math.sqrt(FLASHES))) for x in range(-30, 148)], color=HEAVY, width=1.6)
    b.caption = "free ions in the cell"
    pl.plot_frame(b, 8, 50.5, 0, 0.088, x=r"\text{ions}", y=r"\text{chance in \%}", xticks=(10, 20, 30, 40, 50), yticks=(0, 0.04, 0.08), yticklabels=("0", "4", "8"))
    bars(b, CELL[9:51], tint(LIGHT, 0.4), first=9)
    b.path([(8 + x / 5, bell(8 + x / 5 - IONS, math.sqrt(IONS))) for x in range(213)], color=HEAVY, width=1.6)
