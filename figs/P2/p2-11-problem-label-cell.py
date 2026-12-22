"""P2, Chapter 11, fig:ele-problem-label-cell. A running cell of silver and iron, with numbers where the words belong."""

from _p2_11 import ZINC
from _p2_11_cell import LEFT, RIGHT, TOP, WIDE_B, beakers, bridge, metals
from _p2_11_table import E0

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib import physics as pl

assert round(E0["Fe"] - E0["Ag"], 2) == -1.21


def number(c, p, n):
    c.circle(p, 0.27, width=0.9, fill="white")
    c.text(p, str(n))


@figure("p2-11-problem-label-cell", size=(FULL, 2.9), kind="apparatus",
        alt="Two beakers with a bridge. In the left beaker a silver strip stands in a solution of silver ions, in the right one "
            "an iron strip stands in a solution of iron ions with the charge two plus. The voltmeter between them shows minus 1.21 volts. The numbers "
            "1 to 4 mark the left strip, the right strip, the wire and the inside of the bridge.")
def label_cell(c):
    silver = el.colour("Ag")
    beakers(c, ("#8895A1", "#8FB08C"), (0.93, 0.75))
    bridge(c)
    a, b = metals(c, (silver, ZINC), (0.45, 0.45))
    mid = (LEFT + RIGHT + WIDE_B) / 2
    pl.wire(c, [(a, 3.6), (a, TOP), (mid - 1.0, TOP)])
    pl.wire(c, [(mid + 1.0, TOP), (b, TOP), (b, 3.6)])
    c.rounded_rect(mid - 1.0, TOP - 0.38, mid + 1.0, TOP + 0.38, 0.12, width=0.9, fill="white")
    c.text((mid, TOP), "−1.21 V")
    number(c, (LEFT - 0.55, 1.7), 1)
    c.segment((LEFT - 0.28, 1.7), (LEFT + 0.55, 1.7), color="muted", width=0.6)
    number(c, (RIGHT + WIDE_B + 0.55, 1.7), 2)
    c.segment((RIGHT + WIDE_B + 0.28, 1.7), (RIGHT + WIDE_B - 0.55, 1.7), color="muted", width=0.6)
    number(c, (1.9, TOP), 3)
    number(c, (mid, 3.65), 4)
    c.text((LEFT + WIDE_B / 2, -0.4), "Ag and Ag$^+$, 1 mol/L")
    c.text((RIGHT + WIDE_B / 2, -0.4), "Fe and Fe$^{2+}$, 1 mol/L")
