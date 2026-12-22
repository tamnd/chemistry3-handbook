"""P1, Chapter 4, fig:nuc-chlorine-two-peaks. The mass spectrum of single chlorine ions, drawn from the measured shares."""

from _p1_04 import CL, CL_MEAN, NEG, POS, under

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl


@figure("p1-04-chlorine-two-peaks", size=(WIDE, 2.2), aspect="auto", kind="spectrum",
        alt="A mass spectrum with two lines. The line at the mass 34.97 u has the height 75.8 percent, the line at 36.97 u "
            "has 24.2 percent. A dashed mark at 35.45 u, the mean, stands where no line is.")
def two_peaks(c):
    pl.plot_frame(c, 33.5, 38.5, 0, 95, x="", y="", xticks=(34, 35, 36, 37, 38), yticks=(0, 25, 50, 75))
    for m, x in CL.values():
        c.segment((m, 0), (m, 100 * x), color=NEG, width=2.6)
        c.text((m, 100 * x), f"{100 * x:.1f}\\%", pos="above", gap=3, color=NEG)
    c.segment((CL_MEAN, 0), (CL_MEAN, 48), color=POS, width=0.9, dash="dashed")
    c.text((CL_MEAN, 48), "35.45: no atom here", pos="above right", gap=2, color=POS)
    under(c, 36, 0, "mass of one ion, in u")
    c.text((33.5, 98), "share of the ions, percent", pos="above right", gap=0)
