"""F1, Chapter 11, fig:cha-one-curve. The ratio of two levels against their distance in units of kT, with four real pairs."""

import math

from _f1_11 import HEAVY, LIGHT, MARK, THIRD
from _f1_11d import IODINE, KB, NITROGEN, PROTON, R, ROOM

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


@figure("f1-11-one-curve", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="The number on the upper level divided by the number on the lower one, against the distance of the levels in units of kT on a logarithmic "
            "axis. The curve stays at 1 up to about 0.01, falls through 0.37 at 1, and is at zero from about 6 on. Points: a proton in a magnet at "
            "1.00, iodine at 0.36, nitrogen near 0, a barrier of 40 kJ/mol near 0.")
def one_curve(c):
    pl.plot_frame(c, -5, 1.6, 0, 1.12, x=r"E/(k_\mathrm{B}T)", y=r"\text{upper / lower}",
                  xticks=range(-5, 2), xticklabels=(r"10^{-5}", r"10^{-4}", r"10^{-3}", "0.01", "0.1", "1", "10"), yticks=(0, 0.5, 1))
    c.path([(-5 + 6.6 * i / 300, math.exp(-10 ** (-5 + 6.6 * i / 300))) for i in range(301)], color="ink", width=1.4)
    kt = KB * ROOM
    for u, color, words, pos in ((PROTON / kt, THIRD, "proton in a magnet", "below right"), (IODINE / kt, LIGHT, "iodine", "left"),
                                 (NITROGEN / kt, MARK, "nitrogen", "above"), (40000 / (R * ROOM), HEAVY, "40 kJ/mol", "above right")):
        c.point((math.log10(u), math.exp(-u)), color=color)
        c.text((math.log10(u), math.exp(-u)), words, pos=pos, color=color, gap=16 if words == "nitrogen" else 5)
