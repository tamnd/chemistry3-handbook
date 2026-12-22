"""P2, Chapter 11, fig:ele-ladder-to-voltage. Distances on the ladder are voltages, and they add."""

from _p2_11 import ELECTRON, electron
from _p2_11_table import E0

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

ROWS = (("Ag", "Ag+", "Ag"), ("Cu", "Cu^2+", "Cu"), ("H", "H+", "H2"), ("Zn", "Zn^2+", "Zn"))
assert (f"{E0['Cu'] - E0['Zn']:.2f}", f"{E0['Ag'] - E0['Cu']:.2f}", f"{E0['Ag'] - E0['Zn']:.2f}") == ("1.10", "0.46", "1.56")


@figure("p2-11-ladder-to-voltage", size=(WIDE, 2.9), kind="graph",
        alt="Four rungs, minus at the top: zinc at minus 0.76 volt, hydrogen at zero, copper at 0.34, silver at 0.80. "
            "Two electrons sit on the zinc rung and an arrow lets them fall to copper. "
            "Three double arrows give distances: from zinc to copper 1.10 volts, from copper to silver 0.46 volt, and "
            "from zinc to silver 1.56 volts, the sum of the two.")
def ladder_to_voltage(c):
    k = -3.0                                                                 # minus is up: an electron falls
    for key, a, b in ROWS:
        y = k * E0[key]
        c.segment((0, y), (6.4, y), width=1.6 if key == "H" else 1.0, color="muted" if key == "H" else "ink")
        c.label((-0.15, y), ch.tex(a) + r"\,/\," + ch.tex(b), pos="left", gap=0)
        c.text((-2.1, y), "0" if key == "H" else f"{E0[key]:.2f} V".replace("-", "−"), pos="left", gap=0)
    for x, lo, hi in ((1.2, "Zn", "Cu"), (3.0, "Cu", "Ag"), (5.0, "Zn", "Ag")):
        y0, y1 = k * E0[lo], k * E0[hi]
        c.segment((x, y0 - 0.02), (x, y1 + 0.02), arrow="<->", width=1.1)
        y = (y0 + y1) / 2 + (0.0 if hi != "Cu" else 0.45)
        if (lo, hi) == ("Zn", "Ag"):
            y += 0.45
        c.text((x + 0.12, y), f"{E0[hi] - E0[lo]:.2f} V", pos="right", gap=0)
    # electrons on the lowest rung, ready to fall
    for x in (0.35, 0.7):
        electron(c, (x, k * E0["Zn"] + 0.17), 0.14)
    c.arrow((0.52, k * E0["Zn"] - 0.1), (0.52, k * E0["Cu"] + 0.12), color=ELECTRON, width=1.0)
