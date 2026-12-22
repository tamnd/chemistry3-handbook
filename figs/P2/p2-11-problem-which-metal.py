"""P2, Chapter 11, fig:ele-problem-which-metal. Simulated readings of a half with an unknown metal, for a line by eye."""

import random

from _p2_11_table import E0, RT, F

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

STEP = RT * 2.302585093 / F                                                  # V for a factor of ten and one electron
LOGS = [0.0, -0.5, -1.0, -1.5, -2.0, -2.5, -3.0]
rng = random.Random(11)
READ = [round(E0["Fe"] + STEP / 2 * x + rng.gauss(0, 0.002), 3) for x in LOGS]
FIT = pl.linear_fit(LOGS, READ)


@figure("p2-11-problem-which-metal", size=(FULL, 2.8), kind="graph",
        alt="A graph of the voltage against the logarithm of the concentration of the ions, from minus 3 to 0. Seven points lie near a "
            "line that rises from about minus 0.50 volt on the left to about minus 0.41 volt on the right.")
def which_metal(c):
    f = pl.Frame(c, (-3.25, 0.25), (-0.52, -0.38), box=(0, 0, 10.5, 4.0))
    f.axes(r"$\log\,c$", "E", None, "V", xticks=[-3, -2, -1, 0], yticks=[-0.50, -0.46, -0.42, -0.38],
           yticklabels=["−0.50", "−0.46", "−0.42", "−0.38"])
    f.errorbars(LOGS, READ, yerr=0.002)
