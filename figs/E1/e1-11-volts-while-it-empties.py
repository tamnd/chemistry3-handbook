"""E1, Chapter 11, fig:led-volts-while-it-empties. One measured discharge, from data/E1/cell-ageing (zhu2022)."""

import csv
import os

from _e1 import page
from _e1_11 import OXIDE, frame, thousands, words

from chb.figlib import FULL, figure

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "../../data/E1/cell-ageing/extract/voltage.csv"), encoding="utf-8") as _f:
    CURVE = [(float(r["discharged_mAh"]), float(r["voltage_V"])) for r in csv.DictReader(_f)]


@figure("e1-11-volts-while-it-empties", size=(FULL, 2.6), kind="graph",
        alt="A measured curve. To the right the charge that has gone out, from 0 to 3209 milliampere hours, and upward the voltage. It starts near 4.0 volts, falls "
            "slowly through 3.7 volts at 800 and 3.2 volts at 2400, and then drops to 2.5 volts, where the cell is switched off.")
def volts(c):
    page(c, FULL, 2.6)
    at = frame(c, 1.5, 1.45, 11.3, 4.1, (0, 500, 1000, 1500, 2000, 2500, 3000, 3500), (2.5, 3.0, 3.5, 4.0), "charge that has gone out, in mAh", "voltage in V",
               form=lambda v: f"{v:.1f}" if isinstance(v, float) else thousands(v))
    c.path([at(*p) for p in CURVE], color=OXIDE, width=2.0)
    p = at(*CURVE[-1])
    c.circle(p, 0.1, fill=OXIDE, color="white", width=0.6)
    words(c, *at(3000, 2.68), "switched off", pos="left")
    words(c, *at(120, 3.72), "full", pos="right")
    words(c, *at(1150, 3.79), "a long, gentle slope", pos="right")
    words(c, *at(3090, 3.1), "a cliff", pos="right")
