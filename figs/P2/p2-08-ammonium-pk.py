"""P2, Chapter 8, fig:pro-ammonium-pk. The two constants of ammonia against the temperature: one moves far, one hardly."""

import numpy as np
from _p2_08 import ACID, BASE
from _p2_08_bates import CUT, DEG, LN10, PKA, PKB, SLOPE

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

assert round(10 ** (PKA[0] - PKA[-1])) == 35 and round(10 ** (PKB[0] - PKB[-1]), 1) == 1.4


@figure("p2-08-ammonium-pk", size=(WIDE, 2.9), kind="graph", aspect="auto",
        alt="A graph of two pK values against the temperature from 0 to 50 degrees Celsius, with eleven measured points on "
            "each curve. The pKa of the ammonium ion falls from 10.08 to 8.54 and bends a little. The pKb of ammonia "
            "stays between 4.86 and 4.72.")
def ammonium_pk(c):
    pl.plot_frame(c, 0, 54, 4, 11, x="\\theta", y="\\mathrm{p}K", xunit="^\\circ C",
                  xticks=range(0, 51, 10), yticks=range(4, 12))
    t = np.linspace(0, 50, 60)
    c.curve(list(zip(t, -(CUT + SLOPE / (t + 273.15)) / LN10, strict=True)), color=ACID, width=1.0)
    c.points(list(zip(DEG, PKA, strict=True)), color=ACID, r=2.4)
    c.points(list(zip(DEG, PKB, strict=True)), color=BASE, r=2.4)
    c.label((25, 9.55), "\\mathrm{p}K_\\mathrm{a}\\ \\mathrm{of}\\ \\mathrm{NH_4^+}", pos="right", color=ACID)
    c.label((25, 5.25), "\\mathrm{p}K_\\mathrm{b}\\ \\mathrm{of}\\ \\mathrm{NH_3}", pos="right", color=BASE)
