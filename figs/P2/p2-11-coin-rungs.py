"""P2, Chapter 11, fig:ele-coin-rungs. Three rungs of the ladder at 1 mol/L and in the wet card of the coins."""

from _p2_11 import ELECTRON
from _p2_11_nernst import H3, O3, ZN4
from _p2_11_table import E0

from chb.figlib import WIDE, figure

ROWS = (("Zn$^{2+}$ and Zn", E0["Zn"], ZN4), ("H$^+$ and H$_2$", 0.0, H3), ("O$_2$ and H$_2$O", E0["O2"], O3))


@figure("p2-11-coin-rungs", size=(WIDE, 3.0), kind="graph",
        alt="Three rungs, with minus at the top. At 1 mole per litre zinc is at minus 0.76, hydrogen at 0 and oxygen at plus "
            "1.23 volts. In the wet card all three move up: zinc to minus 0.88, hydrogen to minus 0.18 and oxygen to plus "
            "1.05 volts. An arrow from zinc to hydrogen is 0.70 volt long.")
def coin_rungs(c):
    k = -2.1
    for name, a, b in ROWS:
        c.segment((0, k * a), (2.6, k * a), width=1.6)
        c.segment((4.6, k * b), (7.6, k * b), width=1.6)
        c.segment((2.6, k * a), (4.6, k * b), color="muted", width=0.6, dash="dashed")
        c.text((-0.2, k * a), name, pos="left", gap=0)
        c.text((1.3, k * a + 0.28), f"{a:.2f} V".replace("-", "−") if a else "0")
        c.text((7.8, k * b), f"{b:.2f} V".replace("-", "−"), pos="right", gap=0)
    c.arrow((6.1, k * ZN4 - 0.08), (6.1, k * H3 + 0.08), color=ELECTRON, width=1.4)
    c.text((6.3, k * (ZN4 + H3) / 2), "0.70 V", pos="right", gap=0, color=ELECTRON)
    c.text((1.3, 2.7), "1 mol/L")
    c.text((6.1, 2.7), "in the wet card")
