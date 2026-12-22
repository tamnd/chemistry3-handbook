"""P2, Chapter 9, fig:buf-two-drops. The same two drops in the middle of the titration curve and at the equivalence point."""

import math

from _p2_09 import KA, titrate

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


def ph(v):
    """The pH of 25.0 mL of 0.10 mol/L ethanoic acid after v mL of sodium hydroxide."""
    return titrate(v, (KA,))


MID, END = (12.45, 12.55), (24.95, 25.05)
assert round(ph(MID[1]) - ph(MID[0]), 3) == 0.007 and [round(ph(v), 2) for v in END] == [7.46, 10.00]
assert (ph(END[1]) - ph(END[0])) / (ph(MID[1]) - ph(MID[0])) > 300
assert round(2 * math.log10(12.55 / 12.45), 3) == 0.007


@figure("p2-09-two-drops", size=(FULL, 2.7), kind="graph",
        alt="Two graphs with the same axis of the pH from 3 to 12, each 0.3 mL wide. Near 12.5 mL the curve is a level line at 4.76, and two drops "
            "change nothing that the eye can see. Near 25 mL the same two drops take the pH from 7.46 to 10.00.")
def two_drops(c):
    for k, (lo, hi) in enumerate((MID, END)):
        mid = (lo + hi) / 2
        f = pl.Frame(c, (mid - 0.15, mid + 0.15), (3, 12), box=(11.0 * k, 0, 11.0 * k + 8.0, 7.6))
        c.polygon([f(lo, 3), f(hi, 3), f(hi, 12), f(lo, 12)], fill="#ECEFF3", color=None)
        f.axes("", r"\mathrm{pH}", "", "", xticks=(mid - 0.1, mid, mid + 0.1),
               xticklabels=[f"{mid + d:.2f}" for d in (-0.1, 0, 0.1)], yticks=(4, 6, 8, 10, 12), over=0.25)
        c.curve([f(mid - 0.15 + 0.3 * i / 300, ph(mid - 0.15 + 0.3 * i / 300)) for i in range(301)], color="accent", width=1.8)
        c.points([f(lo, ph(lo)), f(hi, ph(hi))], color="ink", r=3.0)
        c.text(f(mid, 11.3), "2 drops", pos="center")
        c.text((11.0 * k + 4.0, -1.35), "NaOH added, in mL", pos="center")
        if k:
            c.text(f(lo, ph(lo)), "7.46", pos="above", gap=6)
            c.text(f(hi, ph(hi)), "10.00", pos="below right", gap=6)
        else:
            c.text(f(mid, 5.6), "0.007 higher", pos="center")
