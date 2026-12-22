"""P2, Chapter 9, fig:buf-half-way. How to read the amount and the pKa of an unknown acid from its curve."""

from _p2_09 import LACTIC, titrate

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

CONC, END = 0.092, 18.4                           # mol/L, and the volume of base (mL) at the jump of 20.0 mL
assert abs(CONC * 20.0 / 0.1 - END) < 1e-9


def ph(v):
    """The pH after v mL of base."""
    return titrate(v, (LACTIC,), CONC, 20.0)


assert round(ph(END / 2), 2) == 3.83 and round(ph(END), 1) == 8.3, (ph(END / 2), ph(END))


@figure("p2-09-half-way", size=(WIDE, 3.0), kind="graph", aspect="auto",
        alt="The titration curve of 20.0 mL of an unknown acid with 0.100 mol/L sodium hydroxide. The curve jumps at 18.4 mL. "
            "A dashed line goes from half of this volume, 9.2 mL, up to the curve and then left to the pH axis at 3.83.")
def half_way(c):
    pl.plot_frame(c, 0, 28, 0, 14, x="\\mathrm{NaOH\\ added}", y="\\mathrm{pH}", xunit="mL", xticks=(0, 9.2, 18.4, 28),
                  xticklabels=("0", "9.2", "18.4", "28"), yticks=(0, 2, 3.83, 6, 8, 10, 12, 14),
                  yticklabels=("0", "2", "3.83", "6", "8", "10", "12", "14"))
    c.curve([(k / 20, ph(k / 20)) for k in range(360)] + [(18 + k / 200, ph(18 + k / 200)) for k in range(200)]
            + [(19 + k / 20, ph(19 + k / 20)) for k in range(181)], color="accent", width=1.8)
    c.segment((END, 0), (END, ph(END)), color="ink", width=0.9, dash="dashed")
    c.segment((END / 2, 0), (END / 2, ph(END / 2)), color="ink", width=0.9, dash="dashed")
    c.segment((END / 2, ph(END / 2)), (0, ph(END / 2)), color="ink", width=0.9, dash="dashed")
    c.point((END, ph(END)), color="ink", r=2.8)
    c.point((END / 2, ph(END / 2)), color="ink", r=2.8)
    c.label((END, 11.5), "\\mathrm{all}", pos="left", tick=True, gap=10)
    c.label((END / 2, ph(END / 2)), "\\mathrm{half}", pos="above", tick=True, gap=6)
