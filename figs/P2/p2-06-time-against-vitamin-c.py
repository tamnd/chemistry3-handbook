"""P2, Chapter 6, fig:fas-time-against-vitamin-c. Part 1 of the table of 2019: the wait grows on a line."""

import numpy as np
from _p2_06 import KERR, MARK, VITC

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

_one = KERR["part"] == 1
C0 = 1000 * KERR["c0_mol_per_L"][_one]                 # mmol/L
T1, T2 = KERR["t1_s"][_one], KERR["t2_s"][_one]
FIT = pl.linear_fit(np.append(C0, C0), np.append(T1, T2))       # each of the ten times has the same weight
assert round(FIT.slope, 1) == 37.0 and round(FIT.slope_err, 1) == 2.1
assert abs(FIT.intercept) < FIT.intercept_err          # the line goes through zero within its error


@figure("p2-06-time-against-vitamin-c", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="A graph of the switch time against the vitamin C at the start. Two measured times stand above each of five "
            "concentrations, from about 46 seconds at 1.6 millimoles per litre to 227 seconds at 6.5. They lie near a "
            "straight line with a slope of 37.0 plus or minus 2.1 seconds for each millimole per litre. Extended, the "
            "line passes near zero.")
def time_against_vitamin_c(c):
    pl.plot_frame(c, 0, 7, 0, 250, x="c_0", y=r"t_\mathrm{s}", xunit="mmol/L", yunit="s", xticks=range(8),
                  yticks=range(0, 251, 50))
    a = -FIT.intercept / FIT.slope
    c.segment((a, 0), (C0[0], FIT(C0[0])), color=MARK, width=1.0, dash="dashed")
    c.segment((C0[0], FIT(C0[0])), (6.9, FIT(6.9)), color=MARK, width=1.4)
    for x, t, u in zip(C0, T1, T2, strict=True):
        c.segment((x, t), (x, u), color=VITC, width=0.7)
        c.points([(x, t), (x, u)], color=VITC, r=2.3)
    for y, words in ((84, "slope: 37.0 ± 2.1 s"), (66, "for each mmol/L")):
        c.text((4.1, y), words, pos="right", color=MARK, gap=0)
