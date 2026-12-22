"""P2, Chapter 11, fig:ele-concentration-cell. Copper on both sides, with thin and strong solution."""

from _p2_11 import BLUE, COPPER, electron
from _p2_11_cell import LEFT, RIGHT, TOP, WIDE_B, beakers, bridge, metals
from _p2_11_nernst import volts

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

assert round(-1000 * volts(2, 0)) == 59


@figure("p2-11-concentration-cell", size=(FULL, 3.0), kind="apparatus",
        alt="Two beakers with a salt bridge, both with a copper strip. The left solution is pale, with 0.010 mole per "
            "litre of copper ions, and its strip gets thinner. The right one is deep blue, with 1.0 mole per litre, and its strip gets "
            "thicker. A meter in the wire shows 59 millivolts, and the electrons go from left to right.")
def concentration_cell(c):
    beakers(c, (BLUE, BLUE), (0.92, 0.45))
    bridge(c)
    a, b = metals(c, (COPPER, COPPER), (0.3, 0.55))
    mid = (LEFT + RIGHT + WIDE_B) / 2
    pl.wire(c, [(a, 3.6), (a, TOP), (mid - 0.9, TOP)])
    pl.wire(c, [(mid + 0.9, TOP), (b, TOP), (b, 3.6)])
    c.rounded_rect(mid - 0.9, TOP - 0.38, mid + 0.9, TOP + 0.38, 0.12, width=0.9, fill="white")
    c.text((mid, TOP), "59 mV")
    for x in (1.5, 2.6, 6.6, 7.6):
        electron(c, (x, TOP), 0.15)
    for x in (1.75, 6.85):
        c.arrow((x, TOP + 0.35), (x + 0.75, TOP + 0.35), color="#0F6868", width=0.9)
    c.text((LEFT + WIDE_B / 2, -0.4), "Cu$^{2+}$ 0.010 mol/L")
    c.text((RIGHT + WIDE_B / 2, -0.4), "Cu$^{2+}$ 1.0 mol/L")
    c.text((LEFT - 0.35, 2.1), "atoms leave:", pos="left", gap=0)
    c.text((LEFT - 0.35, 1.6), "the strip gets", pos="left", gap=0)
    c.text((LEFT - 0.35, 1.17), "thinner", pos="left", gap=0)
    c.text((RIGHT + WIDE_B + 0.35, 2.1), "ions land:", pos="right", gap=0)
    c.text((RIGHT + WIDE_B + 0.35, 1.6), "the strip gets", pos="right", gap=0)
    c.text((RIGHT + WIDE_B + 0.35, 1.17), "thicker", pos="right", gap=0)
