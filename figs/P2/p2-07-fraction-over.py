"""P2, Chapter 7, fig:cat-fraction-over. The part of the meetings above two barriers, on a log axis.

The still picture of interactive/fraction-over, with 25 °C and barriers of 80 and 50 kJ/mol.
"""

import math

from _p2_07 import MARK, PEROXIDE, ROOM, R, fraction

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

HIGH_EA, LOW_EA = 80, 50                               # kJ/mol, chosen
TIMES = fraction(LOW_EA) / fraction(HIGH_EA)
assert round(TIMES / 1e5, 1) == 1.8 and round(1e15 * fraction(HIGH_EA), 1) == 9.7 and round(1e9 * fraction(LOW_EA), 1) == 1.7


@figure("p2-07-fraction-over", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="A graph with a log axis. The part of the meetings that have at least a given energy falls along a straight "
            "line from 1 at zero energy to 10 to the minus 18 near 100 kJ/mol. At 50 kJ/mol the line is at 1.7 times 10 "
            "to the minus 9, at 80 kJ/mol at 9.6 times 10 to the minus 15.")
def fraction_over(c):
    ks = (0, -3, -6, -9, -12, -15, -18)
    ten = math.log(10)
    pl.plot_frame(c, 0, 105, -18.6, 0.8, x=r"E_\mathrm{a}", y="f", xunit="kJ/mol", xticks=(0, 20, 40, 60, 80, 100), yticks=ks,
                  yticklabels=["1" if k == 0 else f"10^{{{k}}}" for k in ks])
    end = 18.4 * ten * R * ROOM
    c.segment((0, 0), (end, -18.4), color="muted", width=1.2)
    for ea, colour, words in ((HIGH_EA, PEROXIDE, "without a catalyst"), (LOW_EA, MARK, "with a catalyst")):
        y = math.log10(fraction(ea))
        c.segment((ea, -18.6), (ea, y), color=colour, width=1.1, dash="dashed")
        c.point((ea, y), color=colour, r=2.8)
        c.text((ea, y), words, pos="above right", color=colour, gap=4)
    x = 42
    low, high = math.log10(fraction(HIGH_EA)), math.log10(fraction(LOW_EA))
    c.segment((x - 3, low), (HIGH_EA - 1, low), color="muted", width=0.6, dash="dotted")
    c.segment((x - 3, high), (LOW_EA - 1, high), color="muted", width=0.6, dash="dotted")
    c.arrow((x, low), (x, high), color="ink", width=0.9)
    c.label((x, (low + high) / 2), rf"\times\,{TIMES / 1e5:.1f} \times 10^5", pos="left", gap=4)
